#!/usr/bin/env python3
"""
verify_soal12.py - VALIDASI Soal 12 Modul 5 K-13 (read-only).

Setelah break_fw.sh dijalankan di Magi-Casper dan perbaikan diterapkan,
Casper tetap menolak semua lalu lintas masuk yang tidak diizinkan
(policy INPUT tetap DROP = hardening tidak dibatalkan), namun:

  1. Unit-00 -> nc ke TCP 5000 Casper BERHASIL (pesan diterima)
  2. apt-get update di Casper BERHASIL
  3. ping 8.8.8.8 dari Casper BERHASIL
  4. hardening tetap: Balthasar ping Casper GAGAL (hantu tetap hantu)
  5. iptables sesuai desain: policy DROP + tepat 3 allow (lo,
     established, dport 5000) - tidak kurang, tidak lebih
Bukti -> hasil/verify.txt + ringkasan.

Usage:
  python3 verify_soal12.py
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

CASPER = "10.70.4.58"
ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[a-zA-Z]")

GHOST_ALLOW = [
    "-i lo -j ACCEPT",
    "-m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT",
    "-p tcp -m tcp --dport 5000 -j ACCEPT",
]


def say(msg):
    print(msg, flush=True)


def sh(client, pid, nid, cmd, timeout=60.0):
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

    # 1. Unit-00 -> nc Casper:5000
    stamp = time.strftime("%H%M%S")
    msg = f"soal12-ok-{stamp}"
    out = sh(client, pid, nodes["Unit-00"]["node_id"],
             f"printf '{msg}\\n' | nc -w 2 {CASPER} 5000 2>&1; echo RC=$?",
             timeout=45.0)
    time.sleep(3)
    recv = sh(client, pid, nodes["Magi-Casper"]["node_id"],
              "cat /root/recv-5000.txt 2>/dev/null | tail -3")
    nc_ok = msg in recv and "RC=0" in out
    say(f"    [Unit-00 nc 5000] {'OK' if nc_ok else 'GAGAL'} "
        f"(pesan {msg!r} diterima)")
    report.append(f"## Unit-00 nc Casper:5000\nkirim: {out}\nrecv:\n{recv}")
    with open(os.path.join(RESULT_DIR, "unit00-nc5000.txt"), "w") as fh:
        fh.write(f"# pesan: {msg}\n# kirim:\n{out}\n# recv:\n{recv}\n")
    if not nc_ok:
        failed.append("unit00-nc5000")

    # 2. apt-get update di Casper
    out = sh(client, pid, nodes["Magi-Casper"]["node_id"],
             "apt-get update 2>&1 | tail -2", timeout=180.0)
    apt_ok = "Err" not in out and "Could not" not in out
    say(f"    [apt-get update Casper] {'OK' if apt_ok else 'GAGAL'}")
    report.append(f"## apt-get update\n{out}")
    with open(os.path.join(RESULT_DIR, "apt-update.txt"), "w") as fh:
        fh.write(out)
    if not apt_ok:
        failed.append("apt-update")

    # 3. ping 8.8.8.8 dari Casper
    out = sh(client, pid, nodes["Magi-Casper"]["node_id"],
             "ping -c 3 -W 2 8.8.8.8", timeout=90.0)
    ok = ping_ok(out)
    say(f"    [Casper ping 8.8.8.8] {'OK' if ok else 'GAGAL'}")
    report.append(f"## Casper ping 8.8.8.8\n{out}")
    with open(os.path.join(RESULT_DIR, "ping-8.txt"), "w") as fh:
        fh.write(out)
    if not ok:
        failed.append("casper-ping-8")

    # 4. hardening tetap: Balthasar ping Casper harus GAGAL
    out = sh(client, pid, nodes["Magi-Balthasar"]["node_id"],
             f"ping -c 3 -W 2 {CASPER}", timeout=90.0)
    still_ghost = not ping_ok(out)
    say(f"    [Balthasar ping Casper] {'GAGAL (hardening utuh)' if still_ghost else 'OK (hardening HILANG!)'}")
    report.append(f"## Balthasar ping Casper\n{out}")
    with open(os.path.join(RESULT_DIR, "ghost-intact.txt"), "w") as fh:
        fh.write(out)
    if not still_ghost:
        failed.append("hardening-hilang")

    # 5. iptables = desain persis: DROP + 3 allow, tidak ada lainnya
    ipt = sh(client, pid, nodes["Magi-Casper"]["node_id"], "iptables -S INPUT")
    rules = [l for l in ipt.splitlines() if l.startswith("-A INPUT")]
    missing = [a for a in GHOST_ALLOW if not any(a in l for l in rules)]
    wild = [l for l in rules if not any(a in l for a in GHOST_ALLOW)]
    design_ok = ("-P INPUT DROP" in ipt and not missing and not wild
                 and len(rules) == 3)
    say(f"    [iptables desain] {'OK (DROP + 3 allow, persis)' if design_ok else 'GAGAL'}"
        f"{f' hilang={missing} liar={wild}' if not design_ok else ''}")
    report.append(f"## iptables -S INPUT\n{ipt}")
    with open(os.path.join(RESULT_DIR, "iptables.txt"), "w") as fh:
        fh.write(ipt)
    if not design_ok:
        failed.append("iptables-desain")

    with open(os.path.join(RESULT_DIR, "verify.txt"), "w") as fh:
        fh.write(f"# verifikasi soal 12 - {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                 + "\n\n".join(report) + "\n")
    lines = ["# Ringkasan validasi soal 12",
             f"# waktu: {time.strftime('%Y-%m-%d %H:%M:%S')}", "",
             "| Uji | Hasil |", "|---|---|",
             f"| Unit-00 nc Casper:5000 (pesan diterima) | {'OK' if 'unit00-nc5000' not in failed else 'GAGAL'} |",
             f"| apt-get update di Casper | {'OK' if 'apt-update' not in failed else 'GAGAL'} |",
             f"| Casper ping 8.8.8.8 | {'OK' if 'casper-ping-8' not in failed else 'GAGAL'} |",
             f"| Balthasar ping Casper tetap ditolak (hardening utuh) | {'OK' if 'hardening-hilang' not in failed else 'GAGAL'} |",
             f"| iptables persis desain (DROP + 3 allow) | {'OK' if 'iptables-desain' not in failed else 'GAGAL'} |"]
    with open(os.path.join(RESULT_DIR, "ringkasan-verifikasi.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    say(f"[+] ringkasan -> {os.path.join(RESULT_DIR, 'ringkasan-verifikasi.md')}")

    if failed:
        say(f"\n[!] gagal: {', '.join(failed)}")
        sys.exit(1)
    say("[+] SOAL 12 LOLOS")


if __name__ == "__main__":
    main()
