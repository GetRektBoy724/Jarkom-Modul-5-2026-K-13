#!/bin/sh
# init_magi-casper.sh - modul 5 K-13: init host (debinet)
# soal 3-5: IP host uji (nilai sama dengan final); soal 6: IP statis
# + gateway permanen seluruh host non-router + persist via interfaces

set -u

log() { echo "[init:magi-casper] $*"; }

# 1. hostname
echo "Magi-Casper" > /etc/hostname && chmod 644 /etc/hostname && hostname "Magi-Casper"
[ "$(hostname)" = "Magi-Casper" ] || echo "INIT_FAIL:hostname"

# 2. IP sementara + gateway (soal 3-5; alamat = IP final tabel soal 1)
ip link set eth0 up
ip addr replace 10.70.4.58/29 dev eth0
ip route replace default via 10.70.4.57
ip -4 addr show dev eth0 | grep -q "10.70.4.58/29" || echo "INIT_FAIL:eth0"
ip route show | grep -q "^default via 10.70.4.57" || echo "INIT_FAIL:route-default"

# 3. persist: /etc/network/interfaces (idempoten dengan blok 2,
# dibaca ulang setiap boot sebelum init.sh)
cat > /etc/network/interfaces <<'EOF'
auto lo
iface lo inet loopback

auto eth0
iface eth0 inet static
    address 10.70.4.58
    netmask 255.255.255.248
    gateway 10.70.4.57
EOF

# 4. DNS (soal 4: node yang memasang paket harus bisa resolve domain)
printf 'nameserver 8.8.8.8\n' > /etc/resolv.conf
grep -q "^nameserver 8.8.8.8" /etc/resolv.conf || echo "INIT_FAIL:resolv"

# 5. listener nc (soal 7; glosarium: port 5000)
if ! dpkg -s netcat-traditional >/dev/null 2>&1 || ! dpkg -s iptables >/dev/null 2>&1; then
    apt-get update -qq >/dev/null 2>&1 || true
    DEBIAN_FRONTEND=noninteractive apt-get install -y -qq netcat-traditional iptables >/dev/null 2>&1 || true
fi
if ! ss -ltn | grep -q ':5000 '; then
    (setsid sh -c 'while true; do nc -l -p 5000 >> /root/recv-5000.txt 2>&1; done' </dev/null >/dev/null 2>&1 &)
    sleep 1
fi
ss -ltn | grep -q ':5000 ' || echo INIT_FAIL:listen-5000

# 6. soal 11: Casper jadi hantu - tidak ada yang boleh
# mem-ping Casper (termasuk tetangga satu switch), tapi
# Casper boleh mem-ping keluar dan layanan TCP 5000 tetap
# hidup. Policy INPUT DROP; echo-request masuk tidak match
# allow mana pun -> dibuang; balasan ping KELUAR Casper
# kembali sebagai ESTABLISHED -> diterima.
iptf() { iptables -C $@ 2>/dev/null || iptables -A $@; }
iptables -P INPUT DROP
iptf INPUT -i lo -j ACCEPT
iptf INPUT -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT
iptf INPUT -p tcp --dport 5000 -j ACCEPT
iptables -S INPUT | grep -q -- "-P INPUT DROP" || echo "INIT_FAIL:ghost-policy"
iptables -S INPUT | grep -q "dport 5000" || echo "INIT_FAIL:ghost-5000"

log "ip -br addr:"
ip -br addr show
log "done."
