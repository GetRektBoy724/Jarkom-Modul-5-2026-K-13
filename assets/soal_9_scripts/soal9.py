#!/usr/bin/env python3
"""
soal9.py - Soal 9 Modul 5 K-13: sabotase break_routing.sh di Shigeru.

Eksekutor sabotase soal 9 - soalnya meminta jalankan script rusak dari
asisten TANPA MEMBACA ISINYA, lalu temukan semua penyebab (bisa lebih dari
satu), perbaiki, dan jelaskan.

Fase:
  break <file>   dorong break script asisten ke Shigeru sebagai
                 /root/break_routing.sh dan jalankan (isi file TIDAK
                 dibaca/dicetak; hanya output eksekusinya)
  symptom        dokumentasi gejala sesuai narasi soal: Lilith tidak
                 mendapat jawaban dari Armisael, padahal Armisael masih
                 bisa ping gateway-nya sendiri (hasil -> hasil/symptom.txt)
  diagnose       laporan perbedaan Shigeru vs kondisi normal: tabel rute
                 vs 48-rute soal 3, ip_forward, iptables, state interface.
                 Tanpa membaca break script - diff terhadap state yang
                 diharapkan (hasil -> hasil/diagnose.txt)
  restore        langkah pemulihan baku: aktifkan ip_forward + jalankan
                 ulang /root/apply_routes_shigeru.sh (artefak soal 3) dan
                 laporkan sisa delta (mis. rule drop yang perlu dibuang
                 manual bila ada)

Validasi akhir ada di verify_soal9.py.

Usage:
  python3 soal9.py break /path/ke/break_routing.sh
  python3 soal9.py symptom
  python3 soal9.py diagnose
  python3 soal9.py restore
"""

import argparse
import os
import re
import sys
import time

from gns3api import Gns3Client, Gns3ApiError

BASE = os.environ.get("GNS3_BASE", "http://10.4.89.246")
USERNAME = os.environ.get("GNS3_USER", "K-13")
PASSWORD = os.environ.get("GNS3_PASS", "K-13@GNS3")
PROJECT_NAME = "K-13-MODUL-5"
DELAY_RANGE = (30.0, 60.0)
TIMEOUT = (10.0, 120.0)

RESULT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hasil")
TARGET = "Shigeru"

# tabel rute normal Shigeru (soal 3) - pembanding diagnose,
# tidak dibaca dari break script mana pun
SHIGERU_ROUTES = [
    ("default", "10.70.4.125"),
    ("10.70.4.88/29", "10.70.4.170"),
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
    say(f"[+] mendorong {os.path.basename(path)} ({len(content)} bytes) ke "
        f"{TARGET}:/root/break_routing.sh (isi tidak dibaca)")
    # transport base64: diterima apapun encoding file aslinya
    import base64
    b64 = base64.b64encode(content).decode()
    sh(client, pid, nid, f"rm -f /root/break_routing.sh")
    cmd = f"printf '%s' '{b64}' | base64 -d > /root/break_routing.sh && chmod 755 /root/break_routing_sh 2>/dev/null; chmod 755 /root/break_routing.sh && echo PUSH_OK"
    out = sh(client, pid, nid, cmd, timeout=120.0)
    if "PUSH_OK" not in out:
        say(out); sys.exit("push gagal")
    say(f"[+] menjalankan break_routing.sh di {TARGET}")
    out = sh(client, pid, nid, "sh /root/break_routing.sh 2>&1; echo RC=$?",
             timeout=180.0)
    say(out.strip()[-800:])
    os.makedirs(RESULT_DIR, exist_ok=True)
    with open(os.path.join(RESULT_DIR, "break-output.txt"), "w") as fh:
        fh.write(f"# output eksekusi break_routing.sh di {TARGET}\n{out}\n")
    say(f"[+] output -> {os.path.join(RESULT_DIR, 'break-output.txt')}")


def phase_symptom(client, pid):
    nodes = {n["name"]: n for n in client.list_nodes(pid)}
    os.makedirs(RESULT_DIR, exist_ok=True)
    lines = []
    say("[+] reproduksi gejala sesuai narasi soal")
    o1 = sh(client, pid, nodes["Armisael"]["node_id"],
            "ping -c 3 -W 2 10.70.4.81", timeout=60.0)
    gw_ok = ping_ok(o1)
    say(f"    [Armisael ping gateway 10.70.4.81] {'OK (sesuai narasi: masih hidup)' if gw_ok else 'GAGAL (menyalahi narasi!)'}")
    lines.append(f"## Armisael ping gateway (10.70.4.81)\n{o1}")
    o2 = sh(client, pid, nodes["Lilith"]["node_id"],
            "ping -c 3 -W 2 10.70.4.83", timeout=60.0)
    arm = ping_ok(o2)
    say(f"    [Lilith ping Armisael 10.70.4.83] {'OK (gejala belum muncul!)' if arm else 'GAGAL (sesuai narasi: tidak mendapat jawaban)'}")
    lines.append(f"## Lilith ping Armisael (10.70.4.83)\n{o2}")
    with open(os.path.join(RESULT_DIR, "symptom.txt"), "w") as fh:
        fh.write(f"# Gejala soal 9 - {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                 + "\n\n".join(lines) + "\n")
    say(f"[+] gejala -> {os.path.join(RESULT_DIR, 'symptom.txt')}")
    if gw_ok and not arm:
        say("[+] GEJALA SESUAI NARASI SOAL - lanjut 'diagnose'")
    else:
        say("[!] gejala belum sesuai - cek apakah break sudah dijalankan")


def phase_diagnose(client, pid):
    nid = client.find_node(pid, TARGET)["node_id"]
    os.makedirs(RESULT_DIR, exist_ok=True)
    rep = []
    say(f"[+] diagnose {TARGET}: diff terhadap kondisi normal (tanpa membaca break script)")

    route = sh(client, pid, nid, "ip route show")
    rep.append(f"## ip route show\n{route}")
    miss = [f"{d} via {v}" for d, v in SHIGERU_ROUTES
            if not (re.search(r"^default via " + re.escape(v), route, re.M)
                    if d == "default" else re.search(re.escape(f"{d} via {v}"), route))]
    extra = [l for l in route.splitlines()
             if l.startswith(("blackhole", "unreachable", "prohibit"))]
    say(f"    rute hilang: {miss or '—'} | rute anomali: {extra or '—'}")
    rep.append(f"## rute hilang\n{chr(10).join(miss) or '(tidak ada)'}")
    rep.append(f"## rute anomali (blackhole/unreachable)\n{chr(10).join(extra) or '(tidak ada)'}")

    fw = sh(client, pid, nid, "cat /proc/sys/net/ipv4/ip_forward")
    say(f"    ip_forward: {fw.strip()}")
    rep.append(f"## ip_forward\n{fw}")
    link = sh(client, pid, nid,
              "ip -br link | grep -v lo; ip -br addr | grep -v lo")
    rep.append(f"## interface\n{link}")
    say(f"    interface: {link.strip().splitlines()[0][:60]} ...")

    ipt = sh(client, pid, nid, "iptables -S; iptables -t nat -S 2>/dev/null")
    drops = [l for l in ipt.splitlines()
             if l.startswith("-A") and ("DROP" in l or "REJECT" in l)]
    say(f"    rule DROP/REJECT aktif: {drops or '—'}")
    rep.append(f"## iptables\n{ipt}")
    rp = sh(client, pid, nid, "sysctl -n net.ipv4.conf.all.rp_filter 2>/dev/null")
    rep.append(f"## rp_filter\n{rp}")

    # policy routing: aturan di luar tiga standar (0/32766/32767) = anomali;
    # table non-main yang berisi unreachable juga anomali
    rules = sh(client, pid, nid, "ip rule show")
    extra_rules = [l for l in rules.splitlines()
                   if not re.match(r"^(0:|32766:|32767:)", l.strip())]
    say(f"    ip rule liar: {extra_rules or '—'}")
    rep.append(f"## ip rule show\n{rules}")
    for tbl in (100,):
        t = sh(client, pid, nid, f"ip route show table {tbl} 2>/dev/null")
        if t.strip():
            say(f"    table {tbl}: {t.strip()[:80]}")
            rep.append(f"## ip route show table {tbl}\n{t}")

    with open(os.path.join(RESULT_DIR, "diagnose.txt"), "w") as fh:
        fh.write(f"# diagnose soal 9 ({TARGET}) - {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                 + "\n\n".join(rep) + "\n")
    say(f"[+] laporan -> {os.path.join(RESULT_DIR, 'diagnose.txt')}")
    say("[i] temuan di atas = kandidat penyebab (bisa lebih dari satu); "
        "perbaiki (mis. 'restore'), lalu jalankan verify_soal9.py")


def phase_restore(client, pid):
    nid = client.find_node(pid, TARGET)["node_id"]
    say(f"[+] pemulihan {TARGET}: kembalikan SEMUA anomali yang ditemukan diagnose")
    # urutan: ip_forward -> rute normal (apply soal 3) -> buang rute
    # blackhole/unreachable -> buang ip rule liar + flush tabelnya -> iptables
    out = sh(client, pid, nid,
             "sysctl -w net.ipv4.ip_forward=1 >/dev/null; "
             "sh /root/apply_routes_shigeru.sh >/dev/null 2>&1; "
             "ip route show | grep -E '^(blackhole|unreachable|prohibit)' | "
             "awk '{print $1, $2}' | while read T P; do "
             "ip route del $T $P 2>/dev/null; done; "
             "for PR in $(ip rule show | awk -F: "
             "'$1 != 0 && $1 != 32766 && $1 != 32767 {print $1}'); do "
             "ip rule del pref $PR 2>/dev/null; done; "
             "ip route flush table 100 2>/dev/null; "
             "echo '--- ip route ---'; ip route show; "
             "echo '--- ip rule ---'; ip rule show; "
             "echo -n '--- ip_forward: '; cat /proc/sys/net/ipv4/ip_forward",
             timeout=120.0)
    say(out.strip()[:900])
    ipt = sh(client, pid, nid, "iptables -S | grep -E 'DROP|REJECT' || true")
    if ipt.strip():
        say(f"[!] masih ada rule DROP/REJECT yang BUKAN bagian konfigurasi kita - "
            f"perlu dibuang manual bila break menambahkannya:\n{ipt}")
    else:
        say("[+] tidak ada rule DROP/REJECT tersisa")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("phase", choices=("break", "symptom", "diagnose", "restore"))
    ap.add_argument("file", nargs="?", help="path break script asisten (fase break)")
    args = ap.parse_args()
    client, pid = get_client()
    if args.phase == "break":
        if not args.file:
            sys.exit("fase break butuh path file: soal9.py break <file>")
        phase_break(client, pid, args.file)
    elif args.phase == "symptom":
        phase_symptom(client, pid)
    elif args.phase == "diagnose":
        phase_diagnose(client, pid)
    elif args.phase == "restore":
        phase_restore(client, pid)


if __name__ == "__main__":
    main()
