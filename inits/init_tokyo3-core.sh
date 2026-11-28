#!/bin/sh
# init_tokyo3-core.sh - modul 5 K-13: init host (debinet)
# soal 3-5: IP host uji (nilai sama dengan final); soal 6: IP statis
# + gateway permanen seluruh host non-router + persist via interfaces

set -u

log() { echo "[init:tokyo3-core] $*"; }

# 1. hostname
echo "Tokyo3-Core" > /etc/hostname && chmod 644 /etc/hostname && hostname "Tokyo3-Core"
[ "$(hostname)" = "Tokyo3-Core" ] || echo "INIT_FAIL:hostname"

# 2. IP sementara + gateway (soal 3-5; alamat = IP final tabel soal 1)
ip link set eth0 up
ip addr replace 10.70.4.106/30 dev eth0
ip route replace default via 10.70.4.105
ip -4 addr show dev eth0 | grep -q "10.70.4.106/30" || echo "INIT_FAIL:eth0"
ip route show | grep -q "^default via 10.70.4.105" || echo "INIT_FAIL:route-default"

# 3. persist: /etc/network/interfaces (idempoten dengan blok 2,
# dibaca ulang setiap boot sebelum init.sh)
cat > /etc/network/interfaces <<'EOF'
auto lo
iface lo inet loopback

auto eth0
iface eth0 inet static
    address 10.70.4.106
    netmask 255.255.255.252
    gateway 10.70.4.105
EOF

# 4. DNS (soal 4: node yang memasang paket harus bisa resolve domain)
printf 'nameserver 8.8.8.8\n' > /etc/resolv.conf
grep -q "^nameserver 8.8.8.8" /etc/resolv.conf || echo "INIT_FAIL:resolv"

# 5. layanan soal 8: xinetd per koneksi (jawab lalu tutup,
# supervisor daemon - bukan loop shell yang mati bersama
# sesi console). file jawaban = teks polos
if ! command -v xinetd >/dev/null 2>&1; then
    apt-get update -qq >/dev/null 2>&1 || true
    DEBIAN_FRONTEND=noninteractive apt-get install -y -qq xinetd >/dev/null 2>&1 || true
fi
pkill -f 'while true; do nc -l' 2>/dev/null || true
pkill -f 'while true; do echo' 2>/dev/null || true
pkill xinetd 2>/dev/null || true
sleep 1
printf '%s\n' 'Welcome to Tokyo3-Core' > /root/greet-80.txt
cat > /etc/xinetd.d/greet-80 <<'XEOF'
service greet-80
{
    type        = UNLISTED
    port        = 80
    protocol    = tcp
    socket_type = stream
    wait        = no
    user        = root
    server      = /bin/cat
    server_args = /root/greet-80.txt
    disable     = no
}
XEOF
printf '%s\n' 'syifa imutz' > /root/greet-8080.txt
cat > /etc/xinetd.d/greet-8080 <<'XEOF'
service greet-8080
{
    type        = UNLISTED
    port        = 8080
    protocol    = tcp
    socket_type = stream
    wait        = no
    user        = root
    server      = /bin/cat
    server_args = /root/greet-8080.txt
    disable     = no
}
XEOF
xinetd -stayalive 2>/dev/null || true
sleep 1
ss -ltn | grep -q ':80 ' || echo INIT_FAIL:serve-80
ss -ltn | grep -q ':8080 ' || echo INIT_FAIL:serve-8080

# 6. soal 15: banjir ping - Tokyo3-Core hanya menjawab
# maksimal 5 ping per detik; kelebihan dibuang.
# Rule hanya menyentuh INPUT echo-request (ping MASUK);
# ping keluar dari Tokyo3-Core tak terbatas (OUTPUT bebas).
iptl() { iptables -C $@ 2>/dev/null || iptables -A $@; }
iptl INPUT -p icmp --icmp-type echo-request -m hashlimit --hashlimit-name t3cping --hashlimit-above 5/second --hashlimit-burst 5 --hashlimit-mode srcip -j DROP
# counter rule naik saat banjir ping - bukti pembuangan
iptables -S INPUT | grep -q "hashlimit" || echo "INIT_FAIL:ratelimit"

log "ip -br addr:"
ip -br addr show
log "done."
