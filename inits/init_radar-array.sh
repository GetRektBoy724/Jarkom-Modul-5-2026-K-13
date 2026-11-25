#!/bin/sh
# init_radar-array.sh - modul 5 K-13: init host (debinet)
# soal 3-5: IP host uji (nilai sama dengan final); soal 6: IP statis
# + gateway permanen seluruh host non-router + persist via interfaces

set -u

log() { echo "[init:radar-array] $*"; }

# 1. hostname
echo "Radar-Array" > /etc/hostname && chmod 644 /etc/hostname && hostname "Radar-Array"
[ "$(hostname)" = "Radar-Array" ] || echo "INIT_FAIL:hostname"

# 2. IP sementara + gateway (soal 3-5; alamat = IP final tabel soal 1)
ip link set eth0 up
ip addr replace 10.70.4.90/29 dev eth0
ip route replace default via 10.70.4.89
ip -4 addr show dev eth0 | grep -q "10.70.4.90/29" || echo "INIT_FAIL:eth0"
ip route show | grep -q "^default via 10.70.4.89" || echo "INIT_FAIL:route-default"

# 3. persist: /etc/network/interfaces (idempoten dengan blok 2,
# dibaca ulang setiap boot sebelum init.sh)
cat > /etc/network/interfaces <<'EOF'
auto lo
iface lo inet loopback

auto eth0
iface eth0 inet static
    address 10.70.4.90
    netmask 255.255.255.248
    gateway 10.70.4.89
EOF

# 4. DNS (soal 4: node yang memasang paket harus bisa resolve domain)
printf 'nameserver 8.8.8.8\n' > /etc/resolv.conf
grep -q "^nameserver 8.8.8.8" /etc/resolv.conf || echo "INIT_FAIL:resolv"

log "ip -br addr:"
ip -br addr show
log "done."
