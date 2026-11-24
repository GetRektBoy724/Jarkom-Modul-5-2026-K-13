#!/bin/sh
# init_armisael.sh - modul 5 K-13: init host uji (debinet)
# scope soal 3-5: hostname + IP sementara + DNS; IP permanen
# (persistence soal 6) menyusul lewat regenerate di gen yang sama

set -u

log() { echo "[init:armisael] $*"; }

# 1. hostname
echo "Armisael" > /etc/hostname && chmod 644 /etc/hostname && hostname "Armisael"
[ "$(hostname)" = "Armisael" ] || echo "INIT_FAIL:hostname"

# 2. IP sementara + gateway (soal 3-5; alamat = IP final tabel soal 1)
ip link set eth0 up
ip addr replace 10.70.4.83/29 dev eth0
ip route replace default via 10.70.4.81
ip -4 addr show dev eth0 | grep -q "10.70.4.83/29" || echo "INIT_FAIL:eth0"
ip route show | grep -q "^default via 10.70.4.81" || echo "INIT_FAIL:route-default"

# 3. DNS (soal 4: node yang memasang paket harus bisa resolve domain)
printf 'nameserver 8.8.8.8\n' > /etc/resolv.conf
grep -q "^nameserver 8.8.8.8" /etc/resolv.conf || echo "INIT_FAIL:resolv"

log "ip -br addr:"
ip -br addr show
log "done."
