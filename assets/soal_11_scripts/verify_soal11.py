#!/usr/bin/env python3
"""
verify_soal11.py - VALIDASI Soal 11 Modul 5 K-13 (read-only).

Casper jadi hantu:
  1. ping ke Casper GAGAL dari Balthasar (tetangga satu switch)
  2. ping ke Casper GAGAL dari Lilith (lintas cabang)
  3. ping dari Casper ke Balthasar BERHASIL (Casper boleh ping keluar)
  4. ping dari Casper ke Lilith BERHASIL
  5. layanan TCP 5000 tetap hidup: nc dari Balthasar ke Casper:5000
     mengirim pesan dan pesan diterima di /root/recv-5000.txt Casper
  6. iptables Casper: policy INPUT DROP + rule lo/established/dport-5000
Bukti -> hasil/. Config via init Magi-Casper (blok soal 11).

Usage:
  python3 verify_soal11.py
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
DELAY_RANGE = (0.0, 0.0)
TIMEOUT = (10.0, 120.0)

RESULT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hasil")

CASPER = "10.70.4.58"
BALTHASAR = "10.70.4.59"
LILITH = "10.70.4.74"

ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[a-zA-Z]")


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
    os.makedirs(os.path.join(RESULT_DIR, "ping"), exist_ok=True)
    failed = []
    report = []

    def ping_and_save(src, dst_ip, label, expect_ok, ket):
        out = sh(client, pid, nodes[src]["node_id"],
                 f"ping -c 3 -W 2 {dst_ip}", timeout=90.0)
        ok = ping_ok(out)
        status = "OK" if ok == expect_ok else "GAGAL"
        say(f"    [{label}] {'OK' if ok == expect_ok else 'GAGAL'} ({ket})")
        with open(os.path.join(RESULT_DIR, "ping", f"{label}.txt"), "w") as fh:
            fh.write(f"# {label}: {src} -> {dst_ip} (harapan: "
                     f"{'OK' if expect_ok else 'GAGAL'})\n{out}\n")
        report.append(f"## {label}\n{out}")
        if ok != expect_ok:
            failed.append(label)

    say("[+] hantu: ping ke Casper harus gagal, ping dari Casper harus jalan")
    ping_and_save("Magi-Balthasar", CASPER, "balthasar-casper", False,
                  "tetangga satu switch ditolak")
    ping_and_save("Lilith", CASPER, "lilith-casper", False,
                  "lintas cabang ditolak")
    ping_and_save("Magi-Casper", BALTHASAR, "casper-balthasar", True,
                  "Casper boleh ping keluar")
    ping_and_save("Magi-Casper", LILITH, "casper-lilith", True,
                  "Casper boleh ping keluar")

    # layanan TCP 5000 tetap hidup
    stamp = time.strftime("%H%M%S")
    msg = f"ghost-alive-{stamp}"
    out = sh(client, pid, nodes["Magi-Balthasar"]["node_id"],
             f"printf '{msg}\\n' | nc -w 2 {CASPER} 5000 2>&1; echo RC=$?",
             timeout=45.0)
    time.sleep(3)
    recv = sh(client, pid, nodes["Magi-Casper"]["node_id"],
              f"cat /root/recv-5000.txt 2>/dev/null | tail -3")
    svc_ok = msg in recv and "RC=0" in out
    say(f"    [tcp-5000-hidup] {'OK' if svc_ok else 'GAGAL'} "
        f"(pesan {msg!r} diterima Casper)")
    report.append(f"## TCP 5000 dari Balthasar\nkirim: {out}\nrecv-5000.txt:\n{recv}")
    with open(os.path.join(RESULT_DIR, "tcp-5000.txt"), "w") as fh:
        fh.write(f"# pesan: {msg}\n# kirim:\n{out}\n# recv:\n{recv}\n")
    if not svc_ok:
        failed.append("tcp-5000-hidup")

    # iptables Casper
    ipt = sh(client, pid, nodes["Magi-Casper"]["node_id"], "iptables -S INPUT")
    need = ["-P INPUT DROP", "-i lo -j ACCEPT",
            "RELATED,ESTABLISHED -j ACCEPT", "dport 5000 -j ACCEPT"]
    missing = [n for n in need if n not in ipt]
    say(f"    [iptables Casper] {'OK (policy DROP + 3 allow)' if not missing else 'GAGAL'}")
    report.append(f"## iptables -S INPUT Casper\n{ipt}")
    with open(os.path.join(RESULT_DIR, "iptables-casper.txt"), "w") as fh:
        fh.write(ipt)
    if missing:
        failed.append("iptables-casper")

    lines = ["# Ringkasan validasi soal 11",
             f"# waktu: {time.strftime('%Y-%m-%d %H:%M:%S')}", "",
             "| Uji | Hasil |", "|---|---|"]
    rows = [("Balthasar ping Casper (ditolak)", "balthasar-casper"),
            ("Lilith ping Casper (ditolak)", "lilith-casper"),
            ("Casper ping Balthasar (jalan)", "casper-balthasar"),
            ("Casper ping Lilith (jalan)", "casper-lilith"),
            ("TCP 5000 tetap hidup", "tcp-5000-hidup"),
            ("iptables policy DROP + allow", "iptables-casper")]
    for label, key in rows:
        lines.append(f"| {label} | {'OK' if key not in failed else 'GAGAL'} |")
    with open(os.path.join(RESULT_DIR, "ringkasan-verifikasi.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    say(f"[+] ringkasan -> {os.path.join(RESULT_DIR, 'ringkasan-verifikasi.md')}")

    if failed:
        say(f"\n[!] gagal: {', '.join(failed)}")
        sys.exit(1)
    say("[+] SOAL 11 LOLOS")


if __name__ == "__main__":
    main()
