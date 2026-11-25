#!/bin/sh
# init_gendo.sh - modul 5 K-13: init per-node (debinet)
# scope soal 2-3: IP semua interface + forwarding + rute statis;
# blok berikutnya (NAT/firewall soal 4-5) ditambah lalu regenerate

set -u

log() { echo "[init:gendo] $*"; }

# 1. hostname
echo "Gendo" > /etc/hostname && chmod 644 /etc/hostname && hostname "Gendo"
[ "$(hostname)" = "Gendo" ] || echo "INIT_FAIL:hostname"

# 2. /etc/network/interfaces (dokumentasi; apply live di blok 3)
cat > /etc/network/interfaces <<'EOF'
auto lo
iface lo inet loopback

# eth0 (NAT1, DHCP)
auto eth0
iface eth0 inet dhcp

# eth1 (soal 1: LAN17 Switch-Cmd)
auto eth1
iface eth1 inet static
    address 10.70.4.105
    netmask 255.255.255.252

# eth2 (soal 1: L1 ke Yui)
auto eth2
iface eth2 inet static
    address 10.70.4.109
    netmask 255.255.255.252

# eth3 (soal 1: L2 ke Fuyutsuki)
auto eth3
iface eth3 inet static
    address 10.70.4.113
    netmask 255.255.255.252

# eth4 (soal 1: L3 ke Hikari)
auto eth4
iface eth4 inet static
    address 10.70.4.117
    netmask 255.255.255.252

# eth5 (soal 1: L4 ke Asuka)
auto eth5
iface eth5 inet static
    address 10.70.4.121
    netmask 255.255.255.252

# eth6 (soal 1: L5 ke Shigeru)
auto eth6
iface eth6 inet static
    address 10.70.4.125
    netmask 255.255.255.252

# eth7 (soal 1: L6 ke Misato)
auto eth7
iface eth7 inet static
    address 10.70.4.129
    netmask 255.255.255.252

# eth8 (soal 1: L7 ke Kaji)
auto eth8
iface eth8 inet static
    address 10.70.4.133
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
ip link set eth5 up
ip link set eth6 up
ip link set eth7 up
ip link set eth8 up
ip addr replace 10.70.4.105/30 dev eth1
ip addr replace 10.70.4.109/30 dev eth2
ip addr replace 10.70.4.113/30 dev eth3
ip addr replace 10.70.4.117/30 dev eth4
ip addr replace 10.70.4.121/30 dev eth5
ip addr replace 10.70.4.125/30 dev eth6
ip addr replace 10.70.4.129/30 dev eth7
ip addr replace 10.70.4.133/30 dev eth8

ip -4 addr show dev eth1 | grep -q "10.70.4.105/30" || echo "INIT_FAIL:eth1"
ip -4 addr show dev eth2 | grep -q "10.70.4.109/30" || echo "INIT_FAIL:eth2"
ip -4 addr show dev eth3 | grep -q "10.70.4.113/30" || echo "INIT_FAIL:eth3"
ip -4 addr show dev eth4 | grep -q "10.70.4.117/30" || echo "INIT_FAIL:eth4"
ip -4 addr show dev eth5 | grep -q "10.70.4.121/30" || echo "INIT_FAIL:eth5"
ip -4 addr show dev eth6 | grep -q "10.70.4.125/30" || echo "INIT_FAIL:eth6"
ip -4 addr show dev eth7 | grep -q "10.70.4.129/30" || echo "INIT_FAIL:eth7"
ip -4 addr show dev eth8 | grep -q "10.70.4.133/30" || echo "INIT_FAIL:eth8"

# 4. eth0 minta lease DHCP ke NAT1 (hanya Gendo, soal 2)
if ip -4 addr show dev eth0 | grep -q '192.168.122.50/24' && command -v dhclient >/dev/null 2>&1; then
    log "alamat fallback statis terdeteksi - coba migrasi ke DHCP"
    ip addr del 192.168.122.50/24 dev eth0 2>/dev/null || true
    ip route del default 2>/dev/null || true
fi
if ! ip -4 addr show dev eth0 | grep -q inet; then
    log "eth0 belum punya IPv4 - minta lease ke NAT1"
    if ! command -v dhclient >/dev/null 2>&1; then
        log "dhclient belum ada (debinet tanpa klien DHCP) - bootstrap via apt"
        ip addr replace 192.168.122.50/24 dev eth0
        ip route replace default via 192.168.122.1
        printf 'nameserver 8.8.8.8\n' > /etc/resolv.conf
        apt-get update -qq >/dev/null 2>&1 || true
        DEBIAN_FRONTEND=noninteractive apt-get install -y -qq isc-dhcp-client >/dev/null 2>&1 || true
        ip addr del 192.168.122.50/24 dev eth0 2>/dev/null || true
        ip route del default 2>/dev/null || true
    fi
    if command -v dhclient >/dev/null 2>&1; then
        timeout 40 dhclient -v -1 eth0 >/tmp/dhclient.log 2>&1 || true
    fi
    if ! ip -4 addr show dev eth0 | grep -q inet; then
        log "PERINGATAN: DHCP host (virbr0) tidak merespons - fallback statis 192.168.122.50 (sementara)"
        ip addr replace 192.168.122.50/24 dev eth0
        ip route replace default via 192.168.122.1
        printf 'nameserver 8.8.8.8\n' > /etc/resolv.conf
        ip -4 addr show dev eth0 | grep -q inet || echo "INIT_FAIL:dhcp-eth0"
    fi
fi

# 5. IP forwarding (soal 2: semua router)
sysctl -w net.ipv4.ip_forward=1 >/dev/null
[ "$(cat /proc/sys/net/ipv4/ip_forward)" = "1" ] || echo "INIT_FAIL:ip-forward"

# 6. rute statis (soal 3, idempoten)
ip route replace 10.70.0.0/23 via 10.70.4.110
ip route replace 10.70.2.0/24 via 10.70.4.118
ip route replace 10.70.3.0/25 via 10.70.4.110
ip route replace 10.70.3.128/26 via 10.70.4.122
ip route replace 10.70.3.192/27 via 10.70.4.114
ip route replace 10.70.3.224/27 via 10.70.4.118
ip route replace 10.70.4.0/27 via 10.70.4.110
ip route replace 10.70.4.32/28 via 10.70.4.110
ip route replace 10.70.4.48/29 via 10.70.4.122
ip route replace 10.70.4.56/29 via 10.70.4.114
ip route replace 10.70.4.64/29 via 10.70.4.130
ip route replace 10.70.4.72/29 via 10.70.4.114
ip route replace 10.70.4.80/28 via 10.70.4.126
ip route replace 10.70.4.96/30 via 10.70.4.122
ip route replace 10.70.4.100/30 via 10.70.4.134
ip route replace 10.70.4.136/30 via 10.70.4.110
ip route replace 10.70.4.140/30 via 10.70.4.110
ip route replace 10.70.4.144/30 via 10.70.4.110
ip route replace 10.70.4.148/30 via 10.70.4.114
ip route replace 10.70.4.152/30 via 10.70.4.114
ip route replace 10.70.4.156/30 via 10.70.4.118
ip route replace 10.70.4.160/29 via 10.70.4.122
ip route replace 10.70.4.168/30 via 10.70.4.126

ip route show | grep -q "10.70.0.0/23 via 10.70.4.110" || echo "INIT_FAIL:route-10.70.0.0/23"
ip route show | grep -q "10.70.2.0/24 via 10.70.4.118" || echo "INIT_FAIL:route-10.70.2.0/24"
ip route show | grep -q "10.70.3.0/25 via 10.70.4.110" || echo "INIT_FAIL:route-10.70.3.0/25"
ip route show | grep -q "10.70.3.128/26 via 10.70.4.122" || echo "INIT_FAIL:route-10.70.3.128/26"
ip route show | grep -q "10.70.3.192/27 via 10.70.4.114" || echo "INIT_FAIL:route-10.70.3.192/27"
ip route show | grep -q "10.70.3.224/27 via 10.70.4.118" || echo "INIT_FAIL:route-10.70.3.224/27"
ip route show | grep -q "10.70.4.0/27 via 10.70.4.110" || echo "INIT_FAIL:route-10.70.4.0/27"
ip route show | grep -q "10.70.4.32/28 via 10.70.4.110" || echo "INIT_FAIL:route-10.70.4.32/28"
ip route show | grep -q "10.70.4.48/29 via 10.70.4.122" || echo "INIT_FAIL:route-10.70.4.48/29"
ip route show | grep -q "10.70.4.56/29 via 10.70.4.114" || echo "INIT_FAIL:route-10.70.4.56/29"
ip route show | grep -q "10.70.4.64/29 via 10.70.4.130" || echo "INIT_FAIL:route-10.70.4.64/29"
ip route show | grep -q "10.70.4.72/29 via 10.70.4.114" || echo "INIT_FAIL:route-10.70.4.72/29"
ip route show | grep -q "10.70.4.80/28 via 10.70.4.126" || echo "INIT_FAIL:route-10.70.4.80/28"
ip route show | grep -q "10.70.4.96/30 via 10.70.4.122" || echo "INIT_FAIL:route-10.70.4.96/30"
ip route show | grep -q "10.70.4.100/30 via 10.70.4.134" || echo "INIT_FAIL:route-10.70.4.100/30"
ip route show | grep -q "10.70.4.136/30 via 10.70.4.110" || echo "INIT_FAIL:route-10.70.4.136/30"
ip route show | grep -q "10.70.4.140/30 via 10.70.4.110" || echo "INIT_FAIL:route-10.70.4.140/30"
ip route show | grep -q "10.70.4.144/30 via 10.70.4.110" || echo "INIT_FAIL:route-10.70.4.144/30"
ip route show | grep -q "10.70.4.148/30 via 10.70.4.114" || echo "INIT_FAIL:route-10.70.4.148/30"
ip route show | grep -q "10.70.4.152/30 via 10.70.4.114" || echo "INIT_FAIL:route-10.70.4.152/30"
ip route show | grep -q "10.70.4.156/30 via 10.70.4.118" || echo "INIT_FAIL:route-10.70.4.156/30"
ip route show | grep -q "10.70.4.160/29 via 10.70.4.122" || echo "INIT_FAIL:route-10.70.4.160/29"
ip route show | grep -q "10.70.4.168/30 via 10.70.4.126" || echo "INIT_FAIL:route-10.70.4.168/30"

# 7. DNS (soal 4: node yang memasang paket harus bisa resolve domain)
printf 'nameserver 8.8.8.8\n' > /etc/resolv.conf
grep -q "^nameserver 8.8.8.8" /etc/resolv.conf || echo "INIT_FAIL:resolv"

# 8. gendo.sh: firewall + NAT pintu keluar (soal 4-5)
cat > /root/gendo.sh <<'GEOF'
#!/bin/sh
# gendo.sh - modul 5 K-13: pintu keluar tunggal Geofront
# soal 4: NAT MASQUERADE (hanya prefix internal, tahan ganti IP NAT1)
# soal 5: policy INPUT/FORWARD DROP + empat izin + loopback + DHCP
set -u

log() { echo "[gendo.sh] $*"; }

if ! command -v iptables >/dev/null 2>&1; then
    log "iptables belum ada - pasang via apt"
    apt-get update -qq >/dev/null 2>&1 || true
    DEBIAN_FRONTEND=noninteractive apt-get install -y -qq iptables >/dev/null 2>&1 || true
fi

ipt()  { iptables -C "$@" 2>/dev/null        || iptables -A "$@"; }
iptn() { iptables -t nat -C "$@" 2>/dev/null || iptables -t nat -A "$@"; }

# 1. kunci pintu depan (soal 5): boleh keluar, tidak boleh dimasuki
iptables -P INPUT DROP
iptables -P FORWARD DROP

# 2. (a) balasan koneksi yang sudah ada
ipt INPUT   -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT
ipt FORWARD -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT

# 3. loopback tetap jalan
ipt INPUT -i lo -j ACCEPT

# 4. DHCP dari NAT1 tetap jalan (renewal: bootps -> bootpc di eth0)
ipt INPUT -i eth0 -p udp --sport 67 --dport 68 -j ACCEPT

# 5. (d) traffic dari jaringan internal ke Gendo sendiri
ipt INPUT -s 10.70.0.0/16 -j ACCEPT

# 6. (b) traffic dari jaringan internal ke internet (eth0)
ipt FORWARD -s 10.70.0.0/16 -o eth0 -j ACCEPT

# 7. (c) traffic antar-LAN
ipt FORWARD -s 10.70.0.0/16 -d 10.70.0.0/16 -j ACCEPT

# 8. soal 4: hanya prefix internal yang diterjemahkan alamatnya
iptn POSTROUTING -o eth0 -s 10.70.0.0/16 -j MASQUERADE

log "iptables -S:"
iptables -S
iptables -t nat -S
log "done."
GEOF
chmod 755 /root/gendo.sh && sh /root/gendo.sh
test -x /root/gendo.sh || echo "INIT_FAIL:gendo-sh"
iptables -S INPUT | grep -q -- "-P INPUT DROP" || echo "INIT_FAIL:policy-input"
iptables -S FORWARD | grep -q -- "-P FORWARD DROP" || echo "INIT_FAIL:policy-forward"

# 9. status ringkasan
log "ip -br addr:"
ip -br addr show
log "ip_forward: $(cat /proc/sys/net/ipv4/ip_forward)"
log "rute:"
ip route show
log "done."
