#!/bin/sh
# init_kensuke.sh - modul 5 K-13: init per-node (debinet)
# scope soal 2-3: IP semua interface + forwarding + rute statis;
# blok berikutnya (NAT/firewall soal 4-5) ditambah lalu regenerate

set -u

log() { echo "[init:kensuke] $*"; }

# 1. hostname
echo "Kensuke" > /etc/hostname && chmod 644 /etc/hostname && hostname "Kensuke"
[ "$(hostname)" = "Kensuke" ] || echo "INIT_FAIL:hostname"

# 2. /etc/network/interfaces (dokumentasi; apply live di blok 3)
cat > /etc/network/interfaces <<'EOF'
auto lo
iface lo inet loopback

# eth0 (soal 1: L14 ke Asuka)
auto eth0
iface eth0 inet static
    address 10.70.4.162
    netmask 255.255.255.252

# eth1 (soal 1: LAN4 Switch-Bunker)
auto eth1
iface eth1 inet static
    address 10.70.3.129
    netmask 255.255.255.192

EOF
log "wrote /etc/network/interfaces"

# 3. apply live (idempoten)
ip link set lo up
ip link set eth0 up
ip link set eth1 up
ip addr replace 10.70.4.162/30 dev eth0
ip addr replace 10.70.3.129/26 dev eth1

ip -4 addr show dev eth0 | grep -q "10.70.4.162/30" || echo "INIT_FAIL:eth0"
ip -4 addr show dev eth1 | grep -q "10.70.3.129/26" || echo "INIT_FAIL:eth1"

# 4. IP forwarding (soal 2: semua router)
sysctl -w net.ipv4.ip_forward=1 >/dev/null
[ "$(cat /proc/sys/net/ipv4/ip_forward)" = "1" ] || echo "INIT_FAIL:ip-forward"

# 5. rute statis (soal 3, idempoten)
ip route replace default via 10.70.4.161

ip route show | grep -q "^default via 10.70.4.161" || echo "INIT_FAIL:route-default"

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
