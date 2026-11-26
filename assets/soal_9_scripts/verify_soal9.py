#!/usr/bin/env python3
"""
verify_soal9.py - VALIDASI Soal 9 Modul 5 K-13 (read-only terhadap konfigurasi).

Setelah break_routing.sh dijalankan di Shigeru dan perbaikan diterapkan:
  1. Lilith -> ping Armisael kembali BERHASIL (syarat eksplisit soal)
  2. rute normal Shigeru utuh (default via Gendo + LAN14 Radar via Makoto)
  3. ip_forward Shigeru = 1
  4. tidak ada rule DROP/REJECT liar di Shigeru
  5. regresi: jalur lain tetap sehat - Armisael ping 8.8.8.8 (internet)
Bukti -> hasil/verify.txt + ringkasan. Status GEJALA (sebelum perbaikan)
dipertahankan di hasil/symptom.txt sebagai bukti proses.

Usage:
  python3 verify_soal9.py
"""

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

ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[a-zA-Z]")


def say(msg):
    print(msg, flush=True)


def sh(client, pid, nid, cmd, timeout=60.0):
    # carriage-return dibuang: console docker memantulkan baris, tanpa ini
    # regex baris-awal salah menganggap baris valid sebagai anomali
    raw = ANSI_RE.sub("", client.console_exec(pid, nid, cmd, timeout=timeout,
                                              transport="websocket"))
    return raw.replace("\r", "")


def ping_ok(out):
    return (" 0% packet loss" in out) or ("2 received" in out) or ("3 received" in out)


def main():
    client = Gns3Client(BASE, USERNAME, PASSWORD, delay_range=DELAY_RANGE,
                        timeout=TIMEOUT, verbose=True)
    project = client.find_project(PROJECT_NAME)
    if project is None:
        sys.exit(f"project {PROJECT_NAME} tidak ada")
    client.open_project(project["project_id"])
    pid = project["project_id"]
    nodes = {n["name"]: n for n in client.list_nodes(pid)}
    os.makedirs(RESULT_DIR, exist_ok=True)
    failed = []
    report = []

    # 1. syarat utama soal: Lilith bisa ping Armisael kembali
    o = sh(client, pid, nodes["Lilith"]["node_id"],
           "ping -c 3 -W 2 10.70.4.83", timeout=90.0)
    ok = ping_ok(o)
    say(f"    [Lilith->Armisael] {'OK' if ok else 'GAGAL'} (syarat soal)")
    report.append(f"## Lilith ping Armisael (10.70.4.83)\n{o}")
    if not ok:
        failed.append("lilith->armisael")

    # 2+3+4. Shigeru kembali normal
    nid = nodes["Shigeru"]["node_id"]
    route = sh(client, pid, nid, "ip route show")
    fw = sh(client, pid, nid, "cat /proc/sys/net/ipv4/ip_forward").strip()
    ipt = sh(client, pid, nid, "iptables -S")
    wild = [l for l in ipt.splitlines()
            if l.startswith("-A") and ("DROP" in l or "REJECT" in l)]
    rules = sh(client, pid, nid, "ip rule show")
    extra_rules = [l for l in rules.splitlines()
                   if not re.match(r"^(0:|32766:|32767:)", l.strip())]
    has_default = re.search(r"^default via 10\.70\.4\.125", route, re.M)
    has_radar = re.search(r"10\.70\.4\.88/29 via 10\.70\.4\.170", route)
    blackhole = [l for l in route.splitlines()
                 if l.startswith(("blackhole", "unreachable", "prohibit"))]
    say(f"    [Shigeru default route] {'OK' if has_default else 'GAGAL'} | "
        f"[LAN14 via Makoto] {'OK' if has_radar else 'GAGAL'} | "
        f"[ip_forward={fw}] {'OK' if fw == '1' else 'GAGAL'} | "
        f"[DROP liar] {wild or '—'}")
    report.append(f"## ip route Shigeru\n{route}")
    report.append(f"## ip rule show\n{rules}")
    report.append(f"## ip_forward\n{fw}\n## iptables -S\n{ipt}")
    if extra_rules:
        say(f"    [ip rule liar] {extra_rules}")
    else:
        say("    [ip rule] hanya 3 aturan standar OK")
    if not has_default: failed.append("shigeru-default")
    if not has_radar: failed.append("shigeru-lan14")
    if fw != "1": failed.append("shigeru-ipforward")
    if wild: failed.append("shigeru-rule-liar")
    if blackhole: failed.append("shigeru-blackhole")
    if extra_rules: failed.append("shigeru-ip-rule-liar")

    # 5. regresi: internet dari Armisael (NAT + firewall tetap utuh)
    o = sh(client, pid, nodes["Armisael"]["node_id"],
           "ping -c 3 -W 2 8.8.8.8", timeout=90.0)
    ok = ping_ok(o)
    say(f"    [Armisael->8.8.8.8 regresi] {'OK' if ok else 'GAGAL'}")
    report.append(f"## Armisael ping 8.8.8.8 (regresi)\n{o}")
    if not ok:
        failed.append("regresi-internet")

    with open(os.path.join(RESULT_DIR, "verify.txt"), "w") as fh:
        fh.write(f"# verifikasi soal 9 - {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                 + "\n\n".join(report) + "\n")
    lines = ["# Ringkasan validasi soal 9",
             f"# waktu: {time.strftime('%Y-%m-%d %H:%M:%S')}", "",
             f"- Lilith -> Armisael: {'OK' if 'lilith->armisael' not in failed else 'GAGAL'}",
             f"- Shigeru normal (default, LAN14, ip_forward, tanpa rule liar): "
             f"{'OK' if not any(f.startswith('shigeru') for f in failed) else 'GAGAL'}",
             f"- Regresi internet Armisael: "
             f"{'OK' if 'regresi-internet' not in failed else 'GAGAL'}"]
    with open(os.path.join(RESULT_DIR, "ringkasan-verifikasi.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    say(f"[+] ringkasan -> {os.path.join(RESULT_DIR, 'ringkasan-verifikasi.md')}")

    if failed:
        say(f"\n[!] gagal: {', '.join(failed)}")
        sys.exit(1)
    say("[+] SOAL 9 LOLOS")


if __name__ == "__main__":
    main()
