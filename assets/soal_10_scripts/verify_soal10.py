#!/usr/bin/env python3
"""
verify_soal10.py - VALIDASI Soal 10 Modul 5 K-13 (read-only terhadap konfigurasi).

Setelah break_nat.sh dijalankan di Misato dan Gendo lalu perbaikan diterapkan:
  1. Unit-01 (Cage) -> ping 8.8.8.8 BERHASIL (syarat eksplisit soal)
  2. Spy (Intel) -> ping 8.8.8.8 tetap OK (tidak ikut terdampak)
  3. Unit-01 -> ping Lilith tetap OK (antar-LAN normal, tidak ikut rusak)
  4. Gendo: rule MASQUERADE utuh (iptable -t nat -S) + counter nft
     bertambah setelah Unit-01 ping internet - bukti alamat sumber
     diterjemahkan DI GENDO (jawaban konsep soal: satu-satunya router
     yang menerjemahkan; Misato router biasa tanpa rule NAT)
  5. Misato: tidak ada rule NAT (confirm konsep: NAT bukan di cabang)
Bukti -> hasil/verify.txt + ringkasan.

Usage:
  python3 verify_soal10.py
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
    raw = ANSI_RE.sub("", client.console_exec(pid, nid, cmd, timeout=timeout,
                                              transport="websocket"))
    return raw.replace("\r", "")


def ping_ok(out):
    return (" 0% packet loss" in out) or ("2 received" in out) or ("3 received" in out)


def masq_counter(client, pid, nid):
    out = sh(client, pid, nid, "nft list table ip nat 2>/dev/null")
    for line in out.splitlines():
        if ("saddr 10.70.0.0/16" in line and 'oifname "eth0"' in line
                and "masquerade" in line):
            m = re.search(r"counter packets (\d+) bytes (\d+)", line)
            if m:
                return int(m.group(1))
    return None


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

    # 1-3. ping tests
    pings = [
        ("Unit-01", "8.8.8.8",     "unit01-internet",  "syarat soal"),
        ("Spy",     "8.8.8.8",     "spy-internet",     "tidak terdampak"),
        ("Unit-01", "10.70.4.74",  "unit01-lilith",    "antar-LAN normal"),
    ]
    for host, target, label, ket in pings:
        o = sh(client, pid, nodes[host]["node_id"],
               f"ping -c 3 -W 2 {target}", timeout=90.0)
        ok = ping_ok(o)
        say(f"    [{label}] {'OK' if ok else 'GAGAL'} ({ket})")
        report.append(f"## {label} ({host} -> {target})\n{o}")
        if not ok:
            failed.append(label)

    # 4. Gendo: MASQUERADE utuh + counter naik (bukti NAT di Gendo)
    gendo = nodes["Gendo"]["node_id"]
    nat = sh(client, pid, gendo, "iptables -t nat -S 2>/dev/null")
    masq_rules = [l for l in nat.splitlines() if "MASQUERADE" in l]
    scoped = [l for l in masq_rules if "-s 10.70.0.0/16" in l and "-o eth0" in l]
    say(f"    [Gendo MASQUERADE] {scoped or 'TIDAK ADA'}")
    report.append(f"## Gendo iptables -t nat -S\n{nat}")
    if not scoped:
        failed.append("gendo-masquerade")

    before = masq_counter(client, pid, gendo)
    sh(client, pid, nodes["Unit-01"]["node_id"],
       "ping -c 2 -W 2 8.8.8.8 >/dev/null 2>&1; echo done", timeout=60.0)
    after = masq_counter(client, pid, gendo)
    delta = (after - before) if (before is not None and after is not None) else -1
    say(f"    [counter NAT Gendo] {before} -> {after} (delta {delta})")
    report.append(f"## counter MASQUERADE Gendo\nsebelum={before} sesudah={after} delta={delta}")
    if delta < 1:
        failed.append("gendo-counter-nat")

    # 5. Misato: TIDAK punya rule NAT (bukti NAT bukan di cabang)
    misato = nodes["Misato"]["node_id"]
    m_nat = sh(client, pid, misato, "iptables -t nat -S 2>/dev/null")
    m_masq = [l for l in m_nat.splitlines() if "MASQUERADE" in l or "SNAT" in l or "DNAT" in l]
    say(f"    [Misato tanpa NAT] {m_masq or 'BERSIH (konfirmasi: NAT hanya di Gendo)'}")
    report.append(f"## Misato iptables -t nat -S\n{m_nat}")
    if m_masq:
        failed.append("misato-ada-nat")

    with open(os.path.join(RESULT_DIR, "verify.txt"), "w") as fh:
        fh.write(f"# verifikasi soal 10 - {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                 + "\n\n".join(report) + "\n")
    lines = ["# Ringkasan validasi soal 10",
             f"# waktu: {time.strftime('%Y-%m-%d %H:%M:%S')}", "",
             f"- Unit-01 -> 8.8.8.8 (syarat soal): "
             f"{'OK' if 'unit01-internet' not in failed else 'GAGAL'}",
             f"- Spy -> 8.8.8.8 (tidak terdampak): "
             f"{'OK' if 'spy-internet' not in failed else 'GAGAL'}",
             f"- Unit-01 -> Lilith (antar-LAN): "
             f"{'OK' if 'unit01-lilith' not in failed else 'GAGAL'}",
             f"- Gendo MASQUERADE + counter naik (NAT di sini): "
             f"{'OK' if 'gendo-masquerade' not in failed and 'gendo-counter-nat' not in failed else 'GAGAL'}",
             f"- Misato tanpa rule NAT (bukan lokasi NAT): "
             f"{'OK' if 'misato-ada-nat' not in failed else 'GAGAL'}",
             "",
             "## Jawaban konsep soal",
             "- Di router mana alamat sumber diterjemahkan: **Gendo**",
             "  (satu-satunya router dengan rule MASQUERADE; counter nft naik",
             "  setiap kali node internal mengirim ke internet).",
             "- Kenapa Cage terdampak tapi Intel tidak: lihat diagnose.txt —",
             "  break_nat.sh mengganggu jalur/forwarding/NAT pada sisi yang",
             "  menaungi Cage (Misato-Gendo chain), sedangkan jalur Spy",
             "  (Kaji->Gendo) tidak tersentuh sabotase."]
    with open(os.path.join(RESULT_DIR, "ringkasan-verifikasi.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    say(f"[+] ringkasan -> {os.path.join(RESULT_DIR, 'ringkasan-verifikasi.md')}")

    if failed:
        say(f"\n[!] gagal: {', '.join(failed)}")
        sys.exit(1)
    say("[+] SOAL 10 LOLOS")


if __name__ == "__main__":
    main()
