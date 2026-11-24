#!/bin/sh
# init_shigeru.sh - modul 5 K-13: init per-node (debinet)
# scope soal 2-3: IP semua interface + forwarding + rute statis;
# blok berikutnya (NAT/firewall soal 4-5) ditambah lalu regenerate

set -u

log() { echo "[init:shigeru] $*"; }

# 1. hostname
echo "Shigeru" > /etc/hostname && chmod 644 /etc/hostname && hostname "Shigeru"
[ "$(hostname)" = "Shigeru" ] || echo "INIT_FAIL:hostname"

# 2. /etc/network/interfaces (dokumentasi; apply live di blok 3)
cat > /etc/network/interfaces <<'EOF'
auto lo
iface lo inet loopback

# eth0 (soal 1: L5 ke Gendo)
auto eth0
iface eth0 inet static
    address 10.70.4.126
    netmask 255.255.255.252

# eth1 (soal 1: LAN13 Switch-Monolith)
auto eth1
iface eth1 inet static
    address 10.70.4.81
    netmask 255.255.255.248

# eth2 (soal 1: L16 ke Makoto)
auto eth2
iface eth2 inet static
    address 10.70.4.169
    netmask 255.255.255.252

EOF
log "wrote /etc/network/interfaces"

# 3. apply live (idempoten)
ip link set lo up
ip link set eth0 up
ip link set eth1 up
ip link set eth2 up
ip addr replace 10.70.4.126/30 dev eth0
ip addr replace 10.70.4.81/29 dev eth1
ip addr replace 10.70.4.169/30 dev eth2

ip -4 addr show dev eth0 | grep -q "10.70.4.126/30" || echo "INIT_FAIL:eth0"
ip -4 addr show dev eth1 | grep -q "10.70.4.81/29" || echo "INIT_FAIL:eth1"
ip -4 addr show dev eth2 | grep -q "10.70.4.169/30" || echo "INIT_FAIL:eth2"

# 4. IP forwarding (soal 2: semua router)
sysctl -w net.ipv4.ip_forward=1 >/dev/null
[ "$(cat /proc/sys/net/ipv4/ip_forward)" = "1" ] || echo "INIT_FAIL:ip-forward"

# 5. rute statis (soal 3, idempoten)
ip route replace default via 10.70.4.125
ip route replace 10.70.4.88/29 via 10.70.4.170

ip route show | grep -q "^default via 10.70.4.125" || echo "INIT_FAIL:route-default"
ip route show | grep -q "10.70.4.88/29 via 10.70.4.170" || echo "INIT_FAIL:route-10.70.4.88/29"

# 6. DNS (soal 4: node yang memasang paket harus bisa resolve domain)
printf 'nameserver 8.8.8.8\n' > /etc/resolv.conf
grep -q "^nameserver 8.8.8.8" /etc/resolv.conf || echo "INIT_FAIL:resolv"

# 7. status ringkasan
log "ip -br addr:"
ip -br addr show
log "ip_forward: $(cat /proc/sys/net/ipv4/ip_forward)"
log "rute:"
ip route show
log "done."
