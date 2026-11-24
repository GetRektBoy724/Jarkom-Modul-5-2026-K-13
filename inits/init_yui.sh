#!/bin/sh
# init_yui.sh - modul 5 K-13: init per-node (debinet)
# scope soal 2-3: IP semua interface + forwarding + rute statis;
# blok berikutnya (NAT/firewall soal 4-5) ditambah lalu regenerate

set -u

log() { echo "[init:yui] $*"; }

# 1. hostname
echo "Yui" > /etc/hostname && chmod 644 /etc/hostname && hostname "Yui"
[ "$(hostname)" = "Yui" ] || echo "INIT_FAIL:hostname"

# 2. /etc/network/interfaces (dokumentasi; apply live di blok 3)
cat > /etc/network/interfaces <<'EOF'
auto lo
iface lo inet loopback

# eth0 (soal 1: L1 ke Gendo)
auto eth0
iface eth0 inet static
    address 10.70.4.110
    netmask 255.255.255.252

# eth1 (soal 1: LAN3 Switch-Hangar)
auto eth1
iface eth1 inet static
    address 10.70.3.1
    netmask 255.255.255.128

# eth2 (soal 1: L8 ke Rei)
auto eth2
iface eth2 inet static
    address 10.70.4.137
    netmask 255.255.255.252

# eth3 (soal 1: L9 ke Shinji)
auto eth3
iface eth3 inet static
    address 10.70.4.141
    netmask 255.255.255.252

# eth4 (soal 1: L10 ke Mari)
auto eth4
iface eth4 inet static
    address 10.70.4.145
    netmask 255.255.255.252

EOF
log "wrote /etc/network/interfaces"

# 3. apply live (idempoten)
ip link set lo up
ip link set eth0 up
ip link set eth1 up
ip link set eth2 up
ip link set eth3 up
ip link set eth4 up
ip addr replace 10.70.4.110/30 dev eth0
ip addr replace 10.70.3.1/25 dev eth1
ip addr replace 10.70.4.137/30 dev eth2
ip addr replace 10.70.4.141/30 dev eth3
ip addr replace 10.70.4.145/30 dev eth4

ip -4 addr show dev eth0 | grep -q "10.70.4.110/30" || echo "INIT_FAIL:eth0"
ip -4 addr show dev eth1 | grep -q "10.70.3.1/25" || echo "INIT_FAIL:eth1"
ip -4 addr show dev eth2 | grep -q "10.70.4.137/30" || echo "INIT_FAIL:eth2"
ip -4 addr show dev eth3 | grep -q "10.70.4.141/30" || echo "INIT_FAIL:eth3"
ip -4 addr show dev eth4 | grep -q "10.70.4.145/30" || echo "INIT_FAIL:eth4"

# 4. IP forwarding (soal 2: semua router)
sysctl -w net.ipv4.ip_forward=1 >/dev/null
[ "$(cat /proc/sys/net/ipv4/ip_forward)" = "1" ] || echo "INIT_FAIL:ip-forward"

# 5. rute statis (soal 3, idempoten)
ip route replace default via 10.70.4.109
ip route replace 10.70.0.0/23 via 10.70.4.138
ip route replace 10.70.4.0/27 via 10.70.4.142
ip route replace 10.70.4.32/28 via 10.70.4.146

ip route show | grep -q "^default via 10.70.4.109" || echo "INIT_FAIL:route-default"
ip route show | grep -q "10.70.0.0/23 via 10.70.4.138" || echo "INIT_FAIL:route-10.70.0.0/23"
ip route show | grep -q "10.70.4.0/27 via 10.70.4.142" || echo "INIT_FAIL:route-10.70.4.0/27"
ip route show | grep -q "10.70.4.32/28 via 10.70.4.146" || echo "INIT_FAIL:route-10.70.4.32/28"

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
