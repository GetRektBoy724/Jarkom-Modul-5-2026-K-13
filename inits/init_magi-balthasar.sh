#!/bin/sh
# init_magi-balthasar.sh - modul 5 K-13: init host (debinet)
# soal 3-5: IP host uji (nilai sama dengan final); soal 6: IP statis
# + gateway permanen seluruh host non-router + persist via interfaces

set -u

log() { echo "[init:magi-balthasar] $*"; }

# 1. hostname
echo "Magi-Balthasar" > /etc/hostname && chmod 644 /etc/hostname && hostname "Magi-Balthasar"
[ "$(hostname)" = "Magi-Balthasar" ] || echo "INIT_FAIL:hostname"

# 2. IP sementara + gateway (soal 3-5; alamat = IP final tabel soal 1)
ip link set eth0 up
ip addr replace 10.70.4.59/29 dev eth0
ip route replace default via 10.70.4.57
ip -4 addr show dev eth0 | grep -q "10.70.4.59/29" || echo "INIT_FAIL:eth0"
ip route show | grep -q "^default via 10.70.4.57" || echo "INIT_FAIL:route-default"

# 3. persist: /etc/network/interfaces (idempoten dengan blok 2,
# dibaca ulang setiap boot sebelum init.sh)
cat > /etc/network/interfaces <<'EOF'
auto lo
iface lo inet loopback

auto eth0
iface eth0 inet static
    address 10.70.4.59
    netmask 255.255.255.248
    gateway 10.70.4.57
EOF

# 4. DNS (soal 4: node yang memasang paket harus bisa resolve domain)
printf 'nameserver 8.8.8.8\n' > /etc/resolv.conf
grep -q "^nameserver 8.8.8.8" /etc/resolv.conf || echo "INIT_FAIL:resolv"

# 5. listener nc (soal 7; glosarium: port 5000, port 5001)
if ! dpkg -s netcat-traditional >/dev/null 2>&1 || ! dpkg -s iptables >/dev/null 2>&1; then
    apt-get update -qq >/dev/null 2>&1 || true
    DEBIAN_FRONTEND=noninteractive apt-get install -y -qq netcat-traditional iptables >/dev/null 2>&1 || true
fi
if ! ss -ltn | grep -q ':5000 '; then
    (setsid sh -c 'while true; do nc -l -p 5000 >> /root/recv-5000.txt 2>&1; done' </dev/null >/dev/null 2>&1 &)
    sleep 1
fi
ss -ltn | grep -q ':5000 ' || echo INIT_FAIL:listen-5000
if ! ss -ltn | grep -q ':5001 '; then
    (setsid sh -c 'while true; do nc -l -p 5001 >> /root/recv-5001.txt 2>&1; done' </dev/null >/dev/null 2>&1 &)
    sleep 1
fi
ss -ltn | grep -q ':5001 ' || echo INIT_FAIL:listen-5001

# 6. soal 13: brankas Balthasar - TCP 5000/5001 hanya
# Casper + Pilot; sumber lain REJECT seketika (reset).
# Lalu lintas lain tidak tersentuh (policy default).
iptv() { iptables -C $@ 2>/dev/null || iptables -A $@; }
iptv INPUT -i lo -j ACCEPT
iptv INPUT -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT
iptv INPUT -s 10.70.4.58/32 -p tcp -m multiport --dports 5000,5001 -j ACCEPT
iptv INPUT -s 10.70.4.66/32 -p tcp -m multiport --dports 5000,5001 -j ACCEPT
iptv INPUT -s 10.70.4.67/32 -p tcp -m multiport --dports 5000,5001 -j ACCEPT
iptv INPUT -s 10.70.4.68/32 -p tcp -m multiport --dports 5000,5001 -j ACCEPT
iptv INPUT -s 10.70.3.130/32 -p tcp -m multiport --dports 5000,5001 -j ACCEPT
iptv INPUT -p tcp -m multiport --dports 5000,5001 -j REJECT --reject-with tcp-reset
iptables -S INPUT | grep -q "reject-with tcp-reset" || echo "INIT_FAIL:vault-reject"
[ "$(iptables -S INPUT | grep -c "multiport --dports 5000,5001.*ACCEPT")" -ge 5 ] || echo "INIT_FAIL:vault-allow"

log "ip -br addr:"
ip -br addr show
log "done."
