#!/bin/sh
# init_sachiel.sh - modul 5 K-13: init host uji (debinet)
# scope soal 3-5: hostname + IP sementara + DNS; IP permanen
# (persistence soal 6) menyusul lewat regenerate di gen yang sama

set -u

log() { echo "[init:sachiel] $*"; }

# 1. hostname
echo "Sachiel" > /etc/hostname && chmod 644 /etc/hostname && hostname "Sachiel"
[ "$(hostname)" = "Sachiel" ] || echo "INIT_FAIL:hostname"

# 2. IP sementara + gateway (soal 3-5; alamat = IP final tabel soal 1)
ip link set eth0 up
ip addr replace 10.70.3.130/26 dev eth0
ip route replace default via 10.70.3.129
ip -4 addr show dev eth0 | grep -q "10.70.3.130/26" || echo "INIT_FAIL:eth0"
ip route show | grep -q "^default via 10.70.3.129" || echo "INIT_FAIL:route-default"

# 3. DNS (soal 4: node yang memasang paket harus bisa resolve domain)
printf 'nameserver 8.8.8.8\n' > /etc/resolv.conf
grep -q "^nameserver 8.8.8.8" /etc/resolv.conf || echo "INIT_FAIL:resolv"

log "ip -br addr:"
ip -br addr show
log "done."
