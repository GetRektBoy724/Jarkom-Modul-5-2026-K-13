#!/usr/bin/env python3
"""
soal10.py - Soal 10 Modul 5 K-13: sabotase break_nat.sh di Misato dan Gendo.

Eksekutor sabotase soal 10 - script asisten yang SAMA dijalankan di DUA node
(Misato dan Gendo) sesuai soal. Gejala target: Unit-01/02/00 (Cage) tidak
bisa ping 8.8.8.8, padahal Spy (Intel) baik-baik saja dan ping dari Cage
ke Lilith normal. Soal juga minta penjelasan: kenapa Cage terdampak tapi
Intel tidak, dan sebutkan di router mana alamat sumber diterjemahkan
(jawaban konsep: Gendo - satu-satunya router dengan rule NAT MASQUERADE).

Fase:
  break <file>   dorong break script asisten ke Misato DAN Gendo sebagai
                 /root/break_nat.sh lalu jalankan di keduanya (isi tidak
                 dibaca/dicetak)
  symptom        dokumentasi gejala: Unit-01 (Cage) -> 8.8.8.8 GAGAL,
                 Spy (Intel) -> 8.8.8.8 OK, Unit-01 -> Lilith OK
                 (hasil -> hasil/symptom.txt)
  diagnose       laporan anomali di Misato + Gendo: tabel nat MASQUERADE,
                 iptables filter, ip_forward, rute default, conntrack.
                 (hasil -> hasil/diagnose.txt)
  restore        pemulihan: Misato = re-eksekusi /root/init.sh (pulihkan
                 seluruh konfigurasi berantai); Gendo = re-eksekusi
                 /root/init.sh (gendo.sh termasuk)

Usage:
  python3 soal10.py break /path/ke/break_nat.sh
  python3 soal10.py symptom | diagnose | restore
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
NODES = ["Misato", "Gendo"]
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
    if not os.path.isfile(path):
        sys.exit(f"file break script tidak ada: {path}")
    content = open(path, "rb").read()
    if b"\x00" in content:
        sys.exit("file bukan script teks")
    os.makedirs(RESULT_DIR, exist_ok=True)
    b64 = base64.b64encode(content).decode()
    for node in NODES:
        nid = client.find_node(pid, node)["node_id"]
        say(f"[+] mendorong break_nat.sh ({len(content)} bytes) ke {node} (isi tidak dibaca)")
        out = sh(client, pid, nid,
                 f"printf '%s' '{b64}' | base64 -d > /root/break_nat.sh && "
                 f"chmod 755 /root/break_nat.sh && echo PUSH_OK", timeout=120.0)
        if "PUSH_OK" not in out:
            say(out); sys.exit(f"push ke {node} gagal")
        out = sh(client, pid, nid, "sh /root/break_nat.sh 2>&1; echo RC=$?",
                 timeout=180.0)
        say(f"    [{node}] {out.strip()[-200:]}")
        with open(os.path.join(RESULT_DIR, f"break-output-{node}.txt"), "w") as fh:
            fh.write(f"# output break_nat.sh di {node}\n{out}\n")


def phase_symptom(client, pid):
    nodes = {n["name"]: n for n in client.list_nodes(pid)}
    os.makedirs(RESULT_DIR, exist_ok=True)
    lines = []
    say("[+] reproduksi gejala sesuai narasi soal")

    o1 = sh(client, pid, nodes["Unit-01"]["node_id"],
            "ping -c 3 -W 2 8.8.8.8", timeout=60.0)
    u1 = ping_ok(o1)
    say(f"    [Unit-01 (Cage) ping 8.8.8.8] {'OK (gejala belum muncul!)' if u1 else 'GAGAL (sesuai narasi)'}")
    lines.append(f"## Unit-01 (Cage) ping 8.8.8.8\n{o1}")

    o2 = sh(client, pid, nodes["Spy"]["node_id"],
            "ping -c 3 -W 2 8.8.8.8", timeout=60.0)
    sp = ping_ok(o2)
    say(f"    [Spy (Intel) ping 8.8.8.8] {'OK (sesuai narasi: baik-baik saja)' if sp else 'GAGAL (menyalahi narasi!)'}")
    lines.append(f"## Spy (Intel) ping 8.8.8.8\n{o2}")

    o3 = sh(client, pid, nodes["Unit-01"]["node_id"],
            "ping -c 3 -W 2 10.70.4.74", timeout=60.0)
    c2l = ping_ok(o3)
    say(f"    [Unit-01 ping Lilith 10.70.4.74] {'OK (sesuai narasi: antar-LAN normal)' if c2l else 'GAGAL (menyalahi narasi!)'}")
    lines.append(f"## Unit-01 ping Lilith (10.70.4.74)\n{o3}")

    with open(os.path.join(RESULT_DIR, "symptom.txt"), "w") as fh:
        fh.write(f"# Gejala soal 10 - {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                 + "\n\n".join(lines) + "\n")
    say(f"[+] gejala -> {os.path.join(RESULT_DIR, 'symptom.txt')}")
    if (not u1) and sp and c2l:
        say("[+] GEJALA SESUAI NARASI SOAL - lanjut 'diagnose'")


def phase_diagnose(client, pid):
    os.makedirs(RESULT_DIR, exist_ok=True)
    rep = []
    say(f"[+] diagnose {NODES}: nat, iptables, forwarding, rute")
    for node in NODES:
        nid = client.find_node(pid, node)["node_id"]
        nat = sh(client, pid, nid, "iptables -t nat -S 2>/dev/null")
        flt = sh(client, pid, nid, "iptables -S 2>/dev/null")
        fw = sh(client, pid, nid, "cat /proc/sys/net/ipv4/ip_forward")
        dfl = sh(client, pid, nid, "ip route show default")
        drops = [l for l in flt.splitlines()
                 if l.startswith("-A") and ("DROP" in l or "REJECT" in l)]
        masq = [l for l in nat.splitlines() if "MASQUERADE" in l]
        say(f"    [{node}] ip_forward={fw.strip()} | MASQUERADE: {masq or '—'} | "
            f"DROP/REJECT: {drops or '—'}")
        say(f"        default: {dfl.strip()}")
        rep.append(f"### {node}\n"
                   f"## iptables -t nat -S\n{nat}\n"
                   f"## iptables -S\n{flt}\n"
                   f"## ip_forward\n{fw}\n"
                   f"## default route\n{dfl}")
        # Gendo: counter nft kalau ada rule
        if node == "Gendo":
            nft = sh(client, pid, nid, "nft list table ip nat 2>/dev/null")
            rep.append(f"## nft list table ip nat\n{nft}")
            say(f"        nft: {[l.strip() for l in nft.splitlines() if 'masq' in l] or '(kosong!)'}")
    with open(os.path.join(RESULT_DIR, "diagnose.txt"), "w") as fh:
        fh.write(f"# diagnose soal 10 ({', '.join(NODES)}) - "
                 f"{time.strftime('%Y-%m-%d %H:%M:%S')}\n\n" + "\n\n".join(rep) + "\n")
    say(f"[+] laporan -> {os.path.join(RESULT_DIR, 'diagnose.txt')}")


def phase_restore(client, pid):
    say("[+] pemulihan tuntas (sesuai temuan diagnose soal 10):")
    say("    rule liar dihapus -> conntrack diflush -> init di-eksekusi ulang")
    for node in NODES:
        nid = client.find_node(pid, node)["node_id"]
        # buang seluruh rule NAT non-MASQUERADE-scope milik kita dan rule
        # RETURN liar; Misato seharusnya TIDAK punya rule NAT sama sekali
        out = sh(client, pid, nid,
                 "iptables -t nat -S POSTROUTING | grep -vE "
                 "'(-P POSTROUTING|-s 10.70.0.0/16 .*MASQUERADE)' | "
                 "sed 's/^-A/-D/' | while read -r R; do "
                 '[ -n "$R" ] && iptables -t nat $R 2>/dev/null; done; '
                 "echo CLEANED", timeout=90.0)
        say(f"    [{node}] nat liar dibuang: {out.strip()[-40:]}")
        # flush conntrack agar entry tuple sabotase tidak mencekik koneksi baru
        ct = sh(client, pid, nid,
                "command -v conntrack >/dev/null 2>&1 || "
                "(apt-get update -qq >/dev/null 2>&1; "
                "DEBIAN_FRONTEND=noninteractive apt-get install -y -qq "
                "conntrack >/dev/null 2>&1) ; conntrack -F 2>&1 | tail -1",
                timeout=180.0)
        say(f"    [{node}] conntrack: {ct.strip()[-50:]}")
        out = sh(client, pid, nid, "sh /root/init.sh 2>&1 | grep INIT_FAIL",
                 timeout=300.0)
        say(f"    [{node}] init: {out.strip() or '(tanpa INIT_FAIL)'}")
        if node == "Gendo":
            nft = sh(client, pid, nid, "nft list table ip nat 2>/dev/null")
            masq = [l.strip() for l in nft.splitlines() if "masquerade" in l]
            say(f"        nft: {masq or '(KOSONG - GAGAL)'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("phase", choices=("break", "symptom", "diagnose", "restore"))
    ap.add_argument("file", nargs="?")
    args = ap.parse_args()
    client, pid = get_client()
    if args.phase == "break":
        if not args.file:
            sys.exit("fase break butuh path file: soal10.py break <file>")
        phase_break(client, pid, args.file)
    elif args.phase == "symptom":
        phase_symptom(client, pid)
    elif args.phase == "diagnose":
        phase_diagnose(client, pid)
    elif args.phase == "restore":
        phase_restore(client, pid)


if __name__ == "__main__":
    main()
