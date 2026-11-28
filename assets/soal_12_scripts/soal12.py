#!/usr/bin/env python3
"""
soal12.py - Soal 12 Modul 5 K-13: sabotase break_fw.sh di Magi-Casper.

Eksekutor sabotase soal 12 - script asisten dijalankan TANPA MEMBACA.
Gejala narasi soal: Casper tidak bisa ping 8.8.8.8, tidak bisa
apt-get update, Unit-00 tidak bisa menyambung TCP 5000 Casper; ping ke
Casper tetap ditolak (itu memang benar - hardening soal 11 tetap ada).

Perbaikan WAJIB tanpa membatalkan tujuan hardening: policy INPUT tetap
DROP dan Casper tetap menolak semua lalu lintas masuk yang tidak
diizinkan.

Fase:
  break <file>   dorong break script ke Casper + jalankan (blind)
  symptom        reproduksi gejala: ping 8.8.8.8 gagal, apt gagal,
                 Unit-00 nc 5000 gagal, ping ke Casper tetap ditolak
  diagnose       iptables -S INPUT + counters -L -v + conntrack:
                 rule apa yang berubah vs desain soal 11
  restore        BANGUN ULANG chain INPUT sesuai desain (deterministik):
                 flush semua -A INPUT -> policy DROP -> lo/established/5000
                 (hardening utuh, sabotage apa pun yang menempel ikut
                 terbuang) -> conntrack flush agar koneksi beralamat
                 sabotase tidak mencekik

Validasi: verify_soal12.py.

Usage:
  python3 soal12.py break <file> | symptom | diagnose | restore
"""

import argparse
import base64
import os
import re
import sys
import time

from gns3api import Gns3Client

BASE = os.environ.get("GNS3_BASE", "http://10.4.89.246")
USERNAME = os.environ.get("GNS3_USER", "K-13")
PASSWORD = os.environ.get("GNS3_PASS", "K-13@GNS3")
PROJECT_NAME = "K-13-MODUL-5"
DELAY_RANGE = (30.0, 60.0)
TIMEOUT = (10.0, 120.0)

RESULT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hasil")
TARGET = "Magi-Casper"

# desain chain INPUT soal 11 (pembanding diagnose; rebuild restore)
GHOST_ALLOW = [
    "-i lo -j ACCEPT",
    "-m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT",
    "-p tcp -m tcp --dport 5000 -j ACCEPT",  # bentuk kanonik iptables -S
]

ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[a-zA-Z]")


def say(msg):
    print(msg, flush=True)


def sh(client, pid, nid, cmd, timeout=60.0):
    raw = ANSI_RE.sub("", client.console_exec(pid, nid, cmd, timeout=timeout,
                                              transport="websocket"))
    return raw.replace("\r", "")


def ping_ok(out):
    return (" 0% packet loss" in out) or ("2 received" in out) or ("3 received" in out)


def get_client():
    client = Gns3Client(BASE, USERNAME, PASSWORD, delay_range=DELAY_RANGE,
                        timeout=TIMEOUT, verbose=True)
    project = client.find_project(PROJECT_NAME)
    if project is None:
        sys.exit(f"project {PROJECT_NAME} tidak ada")
    client.open_project(project["project_id"])
    return client, project["project_id"]


def phase_break(client, pid, path):
    nid = client.find_node(pid, TARGET)["node_id"]
    if not os.path.isfile(path):
        sys.exit(f"file break script tidak ada: {path}")
    content = open(path, "rb").read()
    if b"\x00" in content:
        sys.exit("file bukan script teks")
    b64 = base64.b64encode(content).decode()
    say(f"[+] mendorong {os.path.basename(path)} ({len(content)} bytes) ke "
        f"{TARGET} (isi tidak dibaca)")
    out = sh(client, pid, nid,
             f"printf '%s' '{b64}' | base64 -d > /root/break_fw.sh && "
             f"chmod 755 /root/break_fw.sh && echo PUSH_OK", timeout=120.0)
    if "PUSH_OK" not in out:
        say(out); sys.exit("push gagal")
    out = sh(client, pid, nid, "sh /root/break_fw.sh 2>&1; echo RC=$?",
             timeout=180.0)
    say(out.strip()[-500:])
    os.makedirs(RESULT_DIR, exist_ok=True)
    with open(os.path.join(RESULT_DIR, "break-output.txt"), "w") as fh:
        fh.write(f"# output break_fw.sh di {TARGET}\n{out}\n")
    say(f"[+] output -> {os.path.join(RESULT_DIR, 'break-output.txt')}")


def phase_symptom(client, pid):
    nodes = {n["name"]: n for n in client.list_nodes(pid)}
    nid = nodes[TARGET]["node_id"]
    os.makedirs(RESULT_DIR, exist_ok=True)
    lines = []
    say("[+] reproduksi gejala sesuai narasi soal")

    o = sh(client, pid, nid, "ping -c 3 -W 2 8.8.8.8", timeout=60.0)
    ok = ping_ok(o)
    say(f"    [Casper ping 8.8.8.8] {'OK (gejala belum muncul!)' if ok else 'GAGAL (sesuai narasi)'}")
    lines.append(f"## Casper ping 8.8.8.8\n{o}")

    o = sh(client, pid, nid, "apt-get update 2>&1 | tail -2", timeout=120.0)
    ok = "err" not in o.lower()
    say(f"    [apt-get update] {'OK (gejala belum muncul!)' if ok else 'GAGAL (sesuai narasi)'}")
    lines.append(f"## apt-get update\n{o}")

    o = sh(client, pid, nodes["Unit-00"]["node_id"],
           f"printf 'tes-soal12\\n' | nc -w 2 10.70.4.58 5000 2>&1; echo RC=$?",
           timeout=45.0)
    ok = "RC=0" in o
    say(f"    [Unit-00 nc ke Casper:5000] {'OK (gejala belum muncul!)' if ok else 'GAGAL (sesuai narasi)'}")
    lines.append(f"## Unit-00 nc Casper:5000\n{o}")

    o = sh(client, pid, nodes["Magi-Balthasar"]["node_id"],
           "ping -c 3 -W 2 10.70.4.58", timeout=60.0)
    ok = ping_ok(o)
    say(f"    [Balthasar ping Casper] {'OK (hardening hilang!)' if ok else 'GAGAL (sesuai narasi: memang benar)'}")
    lines.append(f"## Balthasar ping Casper\n{o}")

    with open(os.path.join(RESULT_DIR, "symptom.txt"), "w") as fh:
        fh.write(f"# Gejala soal 12 - {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                 + "\n\n".join(lines) + "\n")
    say(f"[+] gejala -> {os.path.join(RESULT_DIR, 'symptom.txt')}")


def phase_diagnose(client, pid):
    nid = client.find_node(pid, TARGET)["node_id"]
    os.makedirs(RESULT_DIR, exist_ok=True)
    rep = []
    say(f"[+] diagnose {TARGET}: chain INPUT vs desain soal 11")

    ipt = sh(client, pid, nid, "iptables -S INPUT")
    verbose = sh(client, pid, nid, "iptables -L INPUT -v -n --line-numbers")
    rules = [l for l in ipt.splitlines() if l.startswith("-A INPUT")]
    missing = [a for a in GHOST_ALLOW
               if not any(a in l for l in rules)]
    wild = [l for l in rules if not any(a in l for a in GHOST_ALLOW)]
    say(f"    allow desain yang hilang: {missing or '—'}")
    say(f"    rule di luar desain: {wild or '—'}")
    say(f"    urutan rule (line numbers): ")
    for l in verbose.splitlines():
        if l.strip() and ("num" in l or "ACCEPT" in l or "DROP" in l or "REJECT" in l):
            say(f"        {l.strip()[:90]}")
    rep.append(f"## iptables -S INPUT\n{ipt}")
    rep.append(f"## iptables -L INPUT -v -n --line-numbers\n{verbose}")
    ct = sh(client, pid, nid, "conntrack -C 2>/dev/null || echo '(conntrack tools tidak ada)'")
    rep.append(f"## conntrack count\n{ct}")

    with open(os.path.join(RESULT_DIR, "diagnose.txt"), "w") as fh:
        fh.write(f"# diagnose soal 12 ({TARGET}) - "
                 f"{time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                 + "\n\n".join(rep) + "\n")
    say(f"[+] laporan -> {os.path.join(RESULT_DIR, 'diagnose.txt')}")
    say("[i] perbaiki via 'restore' (rebuild chain sesuai desain), lalu verify_soal12.py")


def phase_restore(client, pid):
    nid = client.find_node(pid, TARGET)["node_id"]
    say(f"[+] rebuild chain INPUT {TARGET} sesuai desain soal 11")
    say("    (flush semua -A INPUT -> policy DROP -> lo/established/5000;")
    say("     hardening utuh; rule sabotase ikut terbuang)")
    out = sh(client, pid, nid,
             "while iptables -D INPUT 1 2>/dev/null; do :; done; "
             "iptables -P INPUT DROP; "
             "iptables -A INPUT -i lo -j ACCEPT; "
             "iptables -A INPUT -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT; "
             "iptables -A INPUT -p tcp --dport 5000 -j ACCEPT; "
             "command -v conntrack >/dev/null 2>&1 || "
             "(apt-get update -qq >/dev/null 2>&1; "
             "DEBIAN_FRONTEND=noninteractive apt-get install -y -qq "
             "conntrack >/dev/null 2>&1) ; conntrack -F 2>&1 | tail -1; "
             "echo '--- iptables -S INPUT ---'; iptables -S INPUT",
             timeout=180.0)
    say(out.strip()[:700])
    say("[+] chain INPUT dibangun ulang; koneksi baru bersih dari entry sabotase")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("phase", choices=("break", "symptom", "diagnose", "restore"))
    ap.add_argument("file", nargs="?")
    args = ap.parse_args()
    client, pid = get_client()
    if args.phase == "break":
        if not args.file:
            sys.exit("fase break butuh path file: soal12.py break <file>")
        phase_break(client, pid, args.file)
    elif args.phase == "symptom":
        phase_symptom(client, pid)
    elif args.phase == "diagnose":
        phase_diagnose(client, pid)
    elif args.phase == "restore":
        phase_restore(client, pid)


if __name__ == "__main__":
    main()
