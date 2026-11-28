# Laporan Resmi Praktikum Modul 5 Jarkom

| No | Nama Anggota | NRP |
|---|---|---|
| 1. | Atik Putri Matulina | 5027251128 |
| 2. | Muhammad Syihan Zhafiri | 5027251052 |

> Prefix IP Kelompok: `10.70.0.0/16` (K-13) · Controller GNS3: `http://10.4.89.246` (Group A, GNS3 3.0.6) · Image: `ardhptr21/debinet:latest` · Tema soal: Operation Geofront

## Pembagian Tugas

| Soal | Pengerja |
|---|---|
| 1-8 | Muhammad Syihan Zhafiri |
| 9-20 | Atik Putri Matulina |

---

## Soal 1

> Markas sebesar ini dibangun tanpa peta alamat. Bagi prefix IP kelompok dengan VLSM untuk 17 LAN dan 16 link antar-router, urut dari kebutuhan terbesar, tiap subnet memakai prefix terkecil yang muat. Tunjukkan tabel berisi network, prefix, gateway, broadcast, IP terpakai, dan sisa. Tunjukkan pohon IP dengan subnet jalur Dummy-Plug ke Armisael dilingkari, dan jelaskan hitungan satu subnet di laporan.

### Konfigurasi

Kebutuhan tiap subnet = jumlah host container + 1 interface gateway router (gateway adalah IP usable pertama). Karena **semua node pada satu switch berada di satu subnet** (glosarium), container-container pada switch yang sama digabung dalam satu subnet LAN. Subnet diurutkan menurun dari kebutuhan terbesar (tie-break: ukuran sama → LAN dulu daripada link → urutan tabel), lalu dialokasikan berurutan dari awal blok `10.70.0.0/16`:

| No | Subnet | Network | Prefix | Gateway | Broadcast | IP Terpakai | Sisa |
|---|---|---|---|---|---|---|---|
| LAN1 | Quarters | 10.70.0.0 | /23 | 10.70.0.1 | 10.70.1.255 | 501 | 9 |
| LAN2 | Comm | 10.70.2.0 | /24 | 10.70.2.1 | 10.70.2.255 | 201 | 53 |
| LAN3 | Hangar | 10.70.3.0 | /25 | 10.70.3.1 | 10.70.3.127 | 101 | 25 |
| LAN4 | Bunker | 10.70.3.128 | /26 | 10.70.3.129 | 10.70.3.191 | 56 | 6 |
| LAN5 | Medic | 10.70.3.192 | /27 | 10.70.3.193 | 10.70.3.223 | 27 | 3 |
| LAN6 | Relay | 10.70.3.224 | /27 | 10.70.3.225 | 10.70.3.255 | 26 | 4 |
| LAN7 | Garden | 10.70.4.0 | /27 | 10.70.4.1 | 10.70.4.31 | 15 | 15 |
| LAN8 | Dock | 10.70.4.32 | /28 | 10.70.4.33 | 10.70.4.47 | 13 | 1 |
| LAN9 | Lab | 10.70.4.48 | /29 | 10.70.4.49 | 10.70.4.55 | 6 | 0 |
| LAN10 | Terminal | 10.70.4.56 | /29 | 10.70.4.57 | 10.70.4.63 | 4 | 2 |
| LAN11 | Cage | 10.70.4.64 | /29 | 10.70.4.65 | 10.70.4.71 | 4 | 2 |
| LAN12 | Dogma | 10.70.4.72 | /29 | 10.70.4.73 | 10.70.4.79 | 3 | 3 |
| LAN13 | Monolith | 10.70.4.80 | /29 | 10.70.4.81 | 10.70.4.87 | 3 | 3 |
| LAN14 | Radar | 10.70.4.88 | /29 | 10.70.4.89 | 10.70.4.95 | 5 | 1 |
| LAN15 | Archive | 10.70.4.96 | /30 | 10.70.4.97 | 10.70.4.99 | 2 | 0 |
| LAN16 | Intel | 10.70.4.100 | /30 | 10.70.4.101 | 10.70.4.103 | 2 | 0 |
| LAN17 | Cmd | 10.70.4.104 | /30 | 10.70.4.105 | 10.70.4.107 | 2 | 0 |
| L1 | Gendo-Yui | 10.70.4.108 | /30 | 10.70.4.109 | 10.70.4.111 | 2 | 0 |
| L2 | Gendo-Fuyutsuki | 10.70.4.112 | /30 | 10.70.4.113 | 10.70.4.115 | 2 | 0 |
| L3 | Gendo-Hikari | 10.70.4.116 | /30 | 10.70.4.117 | 10.70.4.119 | 2 | 0 |
| L4 | Gendo-Asuka | 10.70.4.120 | /30 | 10.70.4.121 | 10.70.4.123 | 2 | 0 |
| L5 | Gendo-Shigeru | 10.70.4.124 | /30 | 10.70.4.125 | 10.70.4.127 | 2 | 0 |
| L6 | Gendo-Misato | 10.70.4.128 | /30 | 10.70.4.129 | 10.70.4.131 | 2 | 0 |
| L7 | Gendo-Kaji | 10.70.4.132 | /30 | 10.70.4.133 | 10.70.4.135 | 2 | 0 |
| L8 | Yui-Rei | 10.70.4.136 | /30 | 10.70.4.137 | 10.70.4.139 | 2 | 0 |
| L9 | Yui-Shinji | 10.70.4.140 | /30 | 10.70.4.141 | 10.70.4.143 | 2 | 0 |
| L10 | Yui-Mari | 10.70.4.144 | /30 | 10.70.4.145 | 10.70.4.147 | 2 | 0 |
| L11 | Fuyutsuki-Toji | 10.70.4.148 | /30 | 10.70.4.149 | 10.70.4.151 | 2 | 0 |
| L12 | Fuyutsuki-Maya | 10.70.4.152 | /30 | 10.70.4.153 | 10.70.4.155 | 2 | 0 |
| L13 | Hikari-Kaworu | 10.70.4.156 | /30 | 10.70.4.157 | 10.70.4.159 | 2 | 0 |
| L14 | Asuka-Kensuke | 10.70.4.160 | /30 | 10.70.4.161 | 10.70.4.163 | 2 | 0 |
| L15 | Asuka-Ritsuko | 10.70.4.164 | /30 | 10.70.4.165 | 10.70.4.167 | 2 | 0 |
| L16 | Shigeru-Makoto | 10.70.4.168 | /30 | 10.70.4.169 | 10.70.4.171 | 2 | 0 |

Total: **33 subnet** (17 LAN + 16 link antar-router) dengan total pemakaian **1003 IP**; seluruh alokasi berada di dalam `10.70.0.0/21`.

Contoh perhitungan satu subnet (Garden): kebutuhan = 14 host Garden-Staff + 1 gateway router = 15 IP. Prefix `/28` hanya menyediakan 14 IP usable (15 > 14), sehingga dipilih `/27` (30 IP usable), dengan gateway `10.70.4.1` dan broadcast `10.70.4.31`.

### Verifikasi

Pohon pembagian IP dihasilkan dari binary splitting blok `10.70.0.0/16` hingga diperoleh blok terkecil yang menampung kebutuhan tiap subnet. Lingkaran merah menandai subnet jalur **Dummy-Plug → Armisael** (Dummy-Plug di Lab → Ritsuko → Asuka → Gendo → Shigeru → Armisael di Monolith), yaitu `LAN9 (10.70.4.48/29)`, `L15 (10.70.4.164/30)`, `L4 (10.70.4.120/30)`, `L5 (10.70.4.124/30)`, dan `LAN13 (10.70.4.80/29)`:

![pohon-vlsm](assets/pohon-vlsm-modul5.png)

Alokasi diverifikasi programatik: 33 leaf pohon identik dengan tabel, 0 tumpang-tindih antar subnet, minimality tiap prefix diperiksa dua arah (prefix muat dan `/p+1` tidak muat). Tabel lengkap beserta IP per node ada di [spreadsheet Modul 5 - Operation Geofront - K-13](https://docs.google.com/spreadsheets/d/1MhwS-NdOhFuMhcFcdckIFui4IpnK9L1RyFxM_VXH_7U).

## Soal 2

> Geofront gelap gulita: pasang semua node di GNS3 sesuai topologi. Beri IP ke tiap interface router sesuai soal 1, lalu aktifkan IP forwarding di semua router. Hanya Gendo yang terhubung ke NAT1 dan mendapat alamat lewat DHCP. Tunjukkan ip -br di tiap router dan ping dua ujung tiap link router ke router.

### Konfigurasi

Topologi dibangun sesuai `topo_5.png`: **17 router** docker (`ardhptr21/debinet:latest`), **17 Ethernet switch**, **25 container host**, dan **NAT1** yang hanya terhubung ke Gendo. Posisi seluruh 60 node dipetakan blob-per-blob dari gambar soal sehingga tata letak kanvas identik dengan foto; total **59 link** (16 antar-router, 17 router-switch, 25 host-switch, 1 Gendo-NAT):

```
NAT1 -> Gendo eth0 (WAN, DHCP)
Gendo eth1 -> Switch-Cmd -> Tokyo3-Core
Gendo eth2..eth8 -> Yui, Fuyutsuki, Hikari, Asuka, Shigeru, Misato, Kaji
Yui   eth1 -> Switch-Hangar (Hangar-Crew)   | Yui   eth2-4 -> Rei, Shinji, Mari
Rei   eth1 -> Switch-Quarters (Quarters)    | Shinji eth1 -> Switch-Garden (Garden-Staff)
Mari  eth1 -> Switch-Dock (Dock-Crew)       | Fuyutsuki eth1 -> Switch-Terminal (3 MAGI)
Fuyutsuki eth2 -> Toji   | Fuyutsuki eth3 -> Maya
Toji  eth1 -> Switch-Dogma (Lilith, Adam)   | Maya  eth1 -> Switch-Medic (Medic-Bay, Pen-Pen)
Hikari eth1 -> Switch-Comm (Comm-Net)       | Hikari eth2 -> Kaworu
Kaworu eth1 -> Switch-Relay (Relay-Node)    | Asuka eth1 -> Switch-Archive (Archive-Vault)
Asuka eth2 -> Kensuke | Asuka eth3 -> Ritsuko
Kensuke eth1 -> Switch-Bunker (Sachiel)     | Ritsuko eth1 -> Switch-Lab (Entry-Plug, Dummy-Plug)
Shigeru eth1 -> Switch-Monolith (Zeruel, Armisael) | Shigeru eth2 -> Makoto
Makoto eth1 -> Switch-Radar (Radar-Array)   | Misato eth1 -> Switch-Cage (Unit-01/02/00)
Kaji  eth1 -> Switch-Intel (Spy)
```

![topologi](assets/soal2-topologi.png)

Setiap router dikonfigurasi melalui `/root/init.sh` masing-masing (lihat [`inits/`](inits)): hostname, seluruh alamat interface sesuai tabel Soal 1, penerapan live yang idempoten (`ip link set up` + `ip addr replace`), dan **ip_forward = 1 di semua router**. Image debinet menjalankan ulang `/root/init.sh` pada setiap boot sehingga konfigurasi persisten. Contoh blok interface pada Yui (eth0 ke Gendo, eth1 LAN Hangar, eth2-eth4 ke Rei/Shinji/Mari):

```sh
ip link set eth0 up
ip addr replace 10.70.4.110/30 dev eth0
ip addr replace 10.70.3.1/25    dev eth1
ip addr replace 10.70.4.137/30  dev eth2
ip addr replace 10.70.4.141/30  dev eth3
ip addr replace 10.70.4.145/30  dev eth4
sysctl -w net.ipv4.ip_forward=1
```

Gendo mendapat alamat eth0 dari **DHCP NAT1**. Ada dua rintangan yang diatasi di blok dhcp init:

1. debinet tidak membawa klien DHCP apa pun (`udhcpc`/`dhclient` tidak ada) → `isc-dhcp-client` di-bootstrap lewat `apt-get` terlebih dahulu.
2. Saat pengerjaan, dnsmasq pada jaringan `virbr0` di host GNS3 sempat mati untuk seluruh kelas (153 DHCPDISCOVER dari 6 MAC berbeda, 0 OFFER) → script memakai fallback statis `192.168.122.50/24` (di luar pool DHCP `.100`–`.254`, tidak mungkin bentrok) dan **otomatis berpindah ke lease DHCP asli begitu host diperbaiki** — setelah dnsmasq hidup kembali, Gendo kembali menerima lease murni dari NAT1.

### Verifikasi

`ip -br addr` + status `ip_forward` tiap router tersimpan di [`bukti/soal2/ipbr/`](bukti/soal2/ipbr) (17 file); contoh tampilan `ip -br` Gendo (9 interface, eth0 lease DHCP `192.168.122.59`):

![gendo ip](assets/soal2-gendo-ip.png)

Contoh `ip -br` pada Yui dan Makoto (ujung rantai cabang):

![yui ip](assets/soal2-yui-ip.png)

![makoto ip](assets/soal2-makoto-ip.png)

Ping **dua ujung tiap link router-ke-router** berhasil **16/16 link, 32/32 ping dua arah** (`bukti/soal2/ping/`, ringkasan di [`bukti/soal2/ringkasan-verifikasi.md`](bukti/soal2/ringkasan-verifikasi.md)). Contoh bukti ping pada L1 (Gendo-Yui) dan L16 (Shigeru-Makoto, ujung cabang):

![ping L1](assets/soal2-ping-L1.png)

![ping L16](assets/soal2-ping-L16.png)

Status `ip_forward` = 1 pada seluruh router terbaca dari output init tiap node (tanpa `INIT_FAIL`):

![ip forward](assets/soal2-ipforward.png)

## Soal 3

> Hubungkan semua subnet dengan routing statis dan jumlah rute sesedikit mungkin. Router selain Gendo cukup punya satu default route ke atas dan rute untuk subnet di bawahnya. Gendo memakai default route ke NAT1. Subnet satu cabang yang bisa digabung tepat menjadi satu CIDR harus diringkas. Untuk soal 3-5, beri IP dan gateway sementara pada node uji. Buktikan Armisael bisa ping ke Lilith, Sachiel, dan Comm-Net.

### Konfigurasi

Routing statis minimal: router selain Gendo cukup **satu default route ke atas + rute untuk subnet di bawahnya**; Gendo memakai default ke NAT1 (dari DHCP, tidak ditambah static). Total **48 entri**: 23 static di Gendo, 8 rute subnet di router cabang (Yui 3, Fuyutsuki 2, Asuka 2, Shigeru 1), dan 17 default route.

Ringkasan CIDR yang wajib (subnet satu cabang yang tepat menjadi satu CIDR):

| Cabang | Subnet yang digabung | Hasil ringkasan |
|---|---|---|
| Shigeru | LAN13 Monolith `10.70.4.80/29` + LAN14 Radar `10.70.4.88/29` | `10.70.4.80/28` → Shigeru |
| Asuka | L14 `10.70.4.160/30` + L15 `10.70.4.164/30` | `10.70.4.160/29` → Asuka |

Subnet lain tidak dapat digabung tepat menjadi satu CIDR per cabang (alokasi VLSM menurut tie-break soal membuat subnet antar-cabang berinterspersi), sehingga tetap rute spesifik. Blok rute pada init Gendo (23 rute; next-hop = IP router tingkat-1 di link Gendo, mis. Medic/Dogma/L11/L12 via Fuyutsuki `10.70.4.114`):

```sh
ip route replace 10.70.0.0/23   via 10.70.4.110   # LAN1  via Yui
ip route replace 10.70.2.0/24   via 10.70.4.118   # LAN2  via Hikari
ip route replace 10.70.3.192/27 via 10.70.4.114   # LAN5  via Fuyutsuki
ip route replace 10.70.4.72/29  via 10.70.4.114   # LAN12 via Fuyutsuki
ip route replace 10.70.4.80/28  via 10.70.4.126   # ringkasan LAN13+LAN14 via Shigeru
ip route replace 10.70.4.160/29 via 10.70.4.122   # ringkasan L14+L15 via Asuka
...
```

Untuk soal 3-5 dipakai **IP sementara** pada node uji (IP permanen di soal 6): Armisael `10.70.4.83/29`, Lilith `10.70.4.74/29`, Sachiel `10.70.3.130/26`, Comm-Net `10.70.2.2/24` — masing-masing terverifikasi ping ke gateway-nya.

### Verifikasi

`ip route show` seluruh 17 router terverifikasi cocok dengan tabel rute (48/48 entri, termasuk kedua ringkasan CIDR) — [`bukti/soal3/rute/`](bukti/soal3/rute). Contoh tabel Gendo (23 static + default DHCP) dan Rei (leaf: hanya default):

![gendo route](assets/soal3-gendo-route.png)

![rei route](assets/soal3-rei-route.png)

Armisael berhasil ping ke **Lilith, Sachiel, dan Comm-Net** (3/3 wajib) plus arah balik (3/3) — total 6/6 ping lintas cabang ([`bukti/soal3/ping/`](bukti/soal3/ping)):

![armisael lilith](assets/soal3-armisael-lilith.png)

![armisael sachiel](assets/soal3-armisael-sachiel.png)

![armisael commnet](assets/soal3-armisael-commnet.png)

## Soal 4

> Beri seluruh jaringan akses internet lewat Gendo. Konfigurasi tidak boleh perlu diubah saat IP NAT1 berganti. Hanya traffic dari prefix internal yang diterjemahkan, traffic antar-LAN tetap membawa alamat asli. Node yang memasang paket harus bisa resolve nama domain. Buktikan ping 8.8.8.8 dan ping deb.debian.org dari Armisael dan Lilith, dan tunjukkan counter rule NAT.

### Konfigurasi

Pintu keluar tunggal adalah Gendo: rule NAT pada `/root/init.sh` Gendo:

```sh
iptables -t nat -C POSTROUTING -o eth0 -s 10.70.0.0/16 -j MASQUERADE 2>/dev/null \
  || iptables -t nat -A POSTROUTING -o eth0 -s 10.70.0.0/16 -j MASQUERADE
```

Dua ketentuan soal terpenuhi oleh bentuk rule ini:

1. **Tahan pergantian IP NAT1** — memakai `MASQUERADE` (bukan SNAT dengan IP eksplisit) sehingga alamat sumber dibaca dari interface `eth0` pada setiap koneksi; default route ke NAT1 sendiri dirawat otomatis oleh `dhclient`. Konfigurasi tidak perlu disentuh saat lease berubah.
2. **Hanya prefix internal yang diterjemahkan** — rule ter-scope `-s 10.70.0.0/16 -o eth0`; traffic antar-LAN keluar lewat interface lain sehingga tidak pernah menyentuh rule ini dan tetap membawa alamat asli pengirim.

Resolusi nama domain: semua router (blok init `# DNS (soal 4)`) dan keempat host uji (init host: Armisael, Lilith, Sachiel, Comm-Net) menulis `/etc/resolv.conf` berisi `nameserver 8.8.8.8` — query DNS keluar lewat NAT sama seperti traffic lain, tanpa resolver tambahan.

### Verifikasi

Rule terverifikasi tepat satu dan ter-scope (`bukti/soal4/nat-rule.txt`):

```
-A POSTROUTING -s 10.70.0.0/16 -o eth0 -j MASQUERADE
```

![nat rule](assets/soal4-nat-rule.png)

`ping 8.8.8.8` dan `ping deb.debian.org` dari **Armisael dan Lilith** berhasil 4/4 — bukti ping + isi `resolv.conf` tiap host tersimpan di [`bukti/soal4/ping/`](bukti/soal4/ping):

![armisael ping 8](assets/soal4-armisael-ping-8.png)

![armisael ping deb](assets/soal4-armisael-ping-deb.png)

![lilith ping 8](assets/soal4-lilith-ping-8.png)

![lilith ping deb](assets/soal4-lilith-ping-deb.png)

Counter rule NAT dibaca dari sisi nft (`bukti/soal4/counter-before-after.txt`): setelah lima koneksi terpisah (ping satu paket ke 5 target DNS publik berbeda) counter MASQUERADE naik **+5** dan stabil pada baca ulang:

![nat counter](assets/soal4-nat-counter.png)

Counter rule NAT (`bukti/soal4/counter-before-after.txt`): setelah lima koneksi terpisah (ping satu paket ke 5 target DNS publik berbeda) counter MASQUERADE naik **+5** dan stabil pada baca ulang.

Catatan semantik yang diverifikasi forensik (tcpdump pada eth0 Gendo): masquerade bekerja **per paket** (seluruh echo request keluar dengan sumber `192.168.122.59` dan terbalas), namun **counter rule bertambah per koneksi** — NAT di netfilter diputuskan sekali pada paket pertama tiap koneksi; paket lanjutan diterjemahkan langsung dari entri conntrack tanpa melewati rule lagi. Karena itu pengujian counter memakai flow terpisah, bukan `ping -c N` tunggal (satu proses ping = satu ICMP id = satu flow).

## Soal 5

> Di Gendo, ubah policy INPUT dan FORWARD menjadi DROP. Izinkan: balasan koneksi yang sudah ada, traffic internal ke internet, traffic antar-LAN, dan traffic internal ke Gendo sendiri. Loopback dan DHCP dari NAT1 tetap jalan. Koneksi baru dari sisi NAT1 tidak boleh masuk. Semuanya ditulis di gendo.sh.

### Konfigurasi

Sesuai ketentuan soal, seluruh konfigurasi pintu keluar ditulis dalam **`/root/gendo.sh`** (ditulis & dijalankan oleh init Gendo setiap boot; NAT soal 4 ikut dipindah ke file ini agar satu file mengelola satu pintu keluar). Rule dibuat idempoten lewat helper `ipt` (`iptables -C ... || iptables -A ...`) sehingga eksekusi berulang tidak menduplikasi rule:

```sh
# kunci pintu depan: boleh keluar, tidak boleh dimasuki
iptables -P INPUT DROP
iptables -P FORWARD DROP

# (a) balasan koneksi yang sudah ada
ipt INPUT   -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT
ipt FORWARD -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT

# loopback tetap jalan
ipt INPUT -i lo -j ACCEPT

# DHCP dari NAT1 tetap jalan (renewal: bootps -> bootpc di eth0)
ipt INPUT -i eth0 -p udp --sport 67 --dport 68 -j ACCEPT

# (d) traffic dari jaringan internal ke Gendo sendiri
ipt INPUT -s 10.70.0.0/16 -j ACCEPT

# (b) traffic dari jaringan internal ke internet (eth0)
ipt FORWARD -s 10.70.0.0/16 -o eth0 -j ACCEPT

# (c) traffic antar-LAN
ipt FORWARD -s 10.70.0.0/16 -d 10.70.0.0/16 -j ACCEPT

# soal 4: hanya prefix internal yang diterjemahkan alamatnya
iptn POSTROUTING -o eth0 -s 10.70.0.0/16 -j MASQUERADE
```

Koneksi baru dari sisi NAT1 tidak memiliki rule ACCEPT mana pun di `INPUT eth0` selain DHCP (port 67→68), sehingga jatuh ke policy DROP — pintu depan benar-benar dikunci rapat.

Catatan bentuk kanonik: `iptables -S` pada iptables-nft (v1.8.11) menampilkan state Normalisasi alfabetis `RELATED,ESTABLISHED` dan menyisipkan nama modul eksplisit (`-m conntrack`, `-m udp`); verifikasi string rule mengikuti bentuk kanonik tersebut.

### Verifikasi

`iptables -S` Gendo diverifikasi cocok pada seluruh 10 aturan (policy INPUT/FORWARD DROP, established×2, loopback, DHCP, internal→Gendo, internal→internet, antar-LAN, MASQUERADE — [`bukti/soal5/iptables-s.txt`](bukti/soal5/iptables-s.txt)):

![gendo.sh](assets/soal5-gendo-sh.png)

![iptables -S](assets/soal5-iptables-S.png)

Kunci pintu depan terverifikasi programatik: satu-satunya `ACCEPT` pada `INPUT -i eth0` adalah UDP 67→68 (DHCP), sehingga koneksi baru dari NAT1 ditolak policy; loopback dan lease DHCP eth0 tetap hidup.

**Regresi soal 2-4 tetap jalan setelah firewall dipasang** ([`bukti/soal5/ping/`](bukti/soal5/ping)): antar-LAN Armisael→Lilith OK, internet dari Armisael dan Lilith OK, dan counter MASQUERADE naik (14 → 16, dua koneksi baru):

![armisael ping 8](assets/soal5-armisael-ping-8.png)

## Soal 6

> Beri IP statis dan gateway ke semua node non-router sesuai aturan alamat di glosarium, persisten setelah restart. Tunjukkan ip -br dan ping ke gateway di Unit-01.

### Konfigurasi

Seluruh node memiliki `/root/init.sh` masing-masing (**17 router + 25 host**, 42 file di [`inits/`](inits)). Setiap host non-router menerima IP statis dan gateway final sesuai tabel Soal 1 (glosarium: gateway = usable pertama, node diurut kiri→kanan pada gambar). Contoh pada Unit-01 (Switch-Cage, `10.70.4.66/29`, gateway `10.70.4.65`):

```sh
ip link set eth0 up
ip addr replace 10.70.4.66/29 dev eth0
ip route replace default via 10.70.4.65

cat > /etc/network/interfaces <<'EOF'
auto lo
iface lo inet loopback

auto eth0
iface eth0 inet static
    address 10.70.4.66
    netmask 255.255.255.248
    gateway 10.70.4.65
EOF
```

Persistensi dua lapis: (1) `/etc/network/interfaces` statis dibaca ulang pada setiap boot, dan (2) `/root/init.sh` host (aplikasi live idempoten `ip addr replace`/`ip route replace`) juga dijalankan ulang oleh debinet pada setiap boot — konfigurasi kembali ke keadaan benar bagaimanapun node dinyalakan ulang.

### Verifikasi

Seluruh **25/25 host** terverifikasi: `ip -br addr` menunjukkan IP/prefix final, default route via gateway yang benar, blok statis hadir di `/etc/network/interfaces`, dan ping ke gateway masing-masing berhasil ([`bukti/soal6/`](bukti/soal6): `ipbr/` + `ping-gw/` per host, ringkasan di `ringkasan-verifikasi.md`).

Syarat eksplisit soal — Unit-01 mengetahui alamat dan gatewaynya:

![unit-01 ip -br](assets/soal6-unit-01-ipbr.png)

![unit-01 ping gateway](assets/soal6-unit-01-ping-gw.png)

Persistensi terdokumentasi di config host (bagian statis `/etc/network/interfaces`):

![unit-01 interfaces](assets/soal6-unit-01-interfaces.png)

Contoh host lain (Lilith, Switch-Dogma):

![host lain](assets/soal6-host-lain.png)

## Soal 7

> Pasang iptables dan netcat-traditional lewat /root/<nama>.sh, lalu nyalakan listener sesuai port di glosarium (Casper 5000, Balthasar 5000+5001, Melchior 5000). Dari Lilith, kirim pesan ke ketiganya dan ke port 5001 Balthasar.

### Konfigurasi

Ritsuko ingin ketiganya melayani dulu — urusan keamanan menyusul, jadi belum ada rule firewall di MAGI. Konfigurasi masuk sebagai blok `# 5. listener nc (soal 7)` pada `/root/init.sh` ketiga MAGI:

```sh
# pasang paket (guard via dpkg: nc bawaan debinet ada, tapi soal minta
# netcat-traditional + iptables yang terpasang eksplisit)
if ! dpkg -s netcat-traditional >/dev/null 2>&1 || ! dpkg -s iptables >/dev/null 2>&1; then
    apt-get update -qq >/dev/null 2>&1 || true
    DEBIAN_FRONTEND=noninteractive apt-get install -y -qq netcat-traditional iptables >/dev/null 2>&1 || true
fi

# listener idempoten: hanya spawn bila port belum listening;
# loop melayani koneksi berikutnya, pesan tercatat ke /root/recv-<port>.txt
if ! ss -ltn | grep -q ':5000 '; then
    nohup sh -c 'while true; do nc -l -p 5000 >> /root/recv-5000.txt 2>&1; done' >/dev/null 2>&1 &
    sleep 1
fi
ss -ltn | grep -q ':5000 ' || echo INIT_FAIL:listen-5000
```

Balthasar menjalankan blok yang sama untuk **dua** port (5000 + 5001). Lilith sebagai pengirim resmi juga memasang `netcat-traditional` lewat init-nya.

### Verifikasi

Paket dan listener terverifikasi di ketiga MAGI: `dpkg -l` menunjukkan `netcat-traditional` + `iptables` terpasang, `ss -ltn` menunjukkan 5000 di ketiganya serta 5001 tambahan di Balthasar ([`bukti/soal7/listener/`](bukti/soal7/listener)):

![paket magi](assets/soal7-paket-magi.png)

![listener magi](assets/soal7-listener-magi.png)

Dari Lilith, pesan terkirim ke Casper:5000, Balthasar:5000 dan **:5001**, serta Melchior:5000 — **4/4 pesan diterima** dan tercatat di `/root/recv-<port>.txt` tiap MAGI ([`bukti/soal7/pesan/`](bukti/soal7/pesan), ringkasan di [`ringkasan-verifikasi.md`](bukti/soal7/ringkasan-verifikasi.md)):

![kirim dari lilith](assets/soal7-kirim-dari-lilith.png)

![terima casper](assets/soal7-terima-casper.png)

![terima balthasar](assets/soal7-terima-balthasar.png)

![terima melchior](assets/soal7-terima-melchior.png)

## Soal 8

> Koneksi ke port 80 dijawab Welcome to {hostname}; port 8080 Tokyo3-Core dijawab syifa imutz. Port yang tidak dilayani (mis. 22) langsung gagal, bukan menggantung.

### Konfigurasi

Sebelum dilindungi, Pen-Pen dan Tokyo3-Core harus melayani dulu agar kondisi normalnya diketahui. Kedua node memasang **xinetd** lewat `/root/init.sh` (blok `# 5. layanan soal 8`): jawaban disimpan sebagai file teks polos, dan xinetd sebagai supervisor melayani setiap koneksi dengan `/bin/cat` isi file tersebut — **menjawab lalu menutup**, dan otomatis menerima koneksi berikutnya tanpa perlu loop.

```sh
printf '%s\n' 'Welcome to Pen-Pen' > /root/greet-80.txt   # Tokyo3-Core: namanya sendiri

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

xinetd -stayalive        # port 8080 Tokyo3-Core: file jawaban 'syifa imutz'
```

Dua pembelajaran implementasi yang didokumentasikan di init: (1) jawaban `Welcome to {hostname}` dievaluasi statis per node saat init dijalankan — `${hostname}` literal soal, bukan substitusi runtime; (2) xinetd dipilih setelah dua alternatif lain terbukti rapuh di container debinet: `nc -e` tidak tersedia pada nc OpenBSD bawaan (netcat-traditional tidak menggantikan biner nc), dan loop `sh -c 'while ... nc -l'` mati bersama penutupan sesi console PTY meski telah diberi `setsid nohup` — daemon xinetd dengan `-stayalive` bertahan lintas sesi dan melayani koneksi berikutnya tanpa pernah wedge.

### Verifikasi

Dari Lilith (`nc -w`, tiga ronde berulang untuk membuktikan layanan tidak wedge): ketiga layanan menjawab tepat setiap rondenya, dan port 22 langsung ditolak dalam 0.4 detik — bukan menggantung ([bukti/soal8/nc/](bukti/soal8/nc), ringkasan di [ringkasan-verifikasi.md](bukti/soal8/ringkasan-verifikasi.md)):

| Uji | Harapan | Hasil |
|---|---|---|
| Pen-Pen:80 | `Welcome to Pen-Pen` | OK |
| Tokyo3-Core:80 | `Welcome to Tokyo3-Core` | OK |
| Tokyo3-Core:8080 | `syifa imutz` | OK |
| Pen-Pen:22 (tidak dilayani) | langsung gagal, tidak menggantung | GAGAL dalam 0.4s (RC=1) |

![pen-pen 80](assets/soal8-penpen-80.png)

![tokyo3-core 80](assets/soal8-tokyo3core-80.png)

![tokyo3-core 8080](assets/soal8-tokyo3core-8080.png)

![port 22 gagal](assets/soal8-port22-gagal.png)

## Soal 9

> Jalankan break_routing.sh di Shigeru. Lilith tidak mendapat jawaban dari Armisael, padahal Armisael masih bisa ping gateway-nya sendiri. Temukan semua penyebab, perbaiki, dan jelaskan.

### Konfigurasi

Script sabotase asisten dijalankan **tanpa dibaca isinya** (`soal9.py break` — file didorong sebagai `/root/break_routing.sh` Shigeru lalu dieksekusi; output: "Script sudah dirusak"). Gejala direproduksi (`soal9.py symptom`): Armisael masih bisa ping gateway-nya (10.70.4.81) — koneksi direct tanpa forwarding — tetapi Lilith tidak mendapat jawaban dari Armisael.

Diagnosis dikerjakan dengan **membandingkan Shigeru terhadap kondisi normal** (`soal9.py diagnose` — tabel rute soal 3, ip_forward, policy routing, iptables), bukan membaca break script. Ditemukan **empat sabotase sekaligus**:

| # | Temuan (diagnose) | Efek |
|---|---|---|
| 1 | `ip_forward = 0` | Shigeru berhenti meneruskan paket sama sekali |
| 2 | default route dihapus (normal: `via 10.70.4.125` ke Gendo) | Tidak ada jalur keluar cabang ke jaringan lain |
| 3 | `blackhole 10.70.4.72/29` ditambahkan | Paket ke subnet Dogma langsung dibuang hening |
| 4 | `ip rule add iif eth1 lookup 100 priority 90` + `unreachable default` di tabel 100 | Seluruh trafik **masuk dari LAN Monolith** dialihkan ke tabel unreachable — paket dari Armisael dijamin drop dengan pesan ICMP unreachable |

Kombinasi #2 dan #4 menjelaskan gejala ganda: ping Lilith→Armisael menemui jalur yang diarahkan ke tabel unreachable, sementara balasan dari sisi Monolith juga tidak punya jalur balik.

Pemulihan (`soal9.py restore`) mengembalikan seluruh temuan secara berurutan: `ip_forward=1`, re-eksekusi `/root/apply_routes_shigeru.sh` (artefak soal 3), penghapusan rute blackhole/unreachable, penghapusan `ip rule` non-standar (pref 90), dan flush tabel 100 — lalu memastikan tidak ada rule DROP/REJECT liar.

**Alat per-soal** (`soal9.py` + `verify_soal9.py`, kode lengkap di [`assets/soal_9_scripts/`](assets/soal_9_scripts)):

| Fase | Node | Command yang dijalankan | Cek |
|---|---|---|---|
| `break <file>` | Shigeru | push file asisten → `sh /root/break_routing.sh` | isi tidak dibaca/dicetak; output eksekusi disimpan |
| `symptom` | Armisael + Lilith | `ping -c 3 -W 2 10.70.4.81` (Armisael→gw) dan `ping -c 3 -W 2 10.70.4.83` (Lilith→Armisael) | gw harus OK, Lilith harus GAGAL (sesuai narasi) |
| `diagnose` | Shigeru | `ip route show` + `ip rule show` + `ip route show table 100` + `cat /proc/sys/net/ipv4/ip_forward` + `iptables -S` + `ip -br link` + `sysctl net.ipv4.conf.all.rp_filter` | diff terhadap kondisi normal soal-3: rute hilang, blackhole/unreachable, rule liar, ip rule di luar 3 standar |
| `restore` | Shigeru | `sysctl -w net.ipv4.ip_forward=1` → `sh /root/apply_routes_shigeru.sh` → `ip route del <tipe> <prefix>` tiap blackhole/unreachable → `ip rule del pref <N>` tiap non-standar → `ip route flush table 100` → verifikasi `iptables -S` tanpa DROP | mencocokkan seluruh temuan diagnose satu per satu |
| `verify` | Lilith + Armisael + Shigeru | `ping 10.70.4.83` (Lilith), `ip route show` + `ip rule show` + `ip_forward` (Shigeru), `ping 8.8.8.8` (Armisael, regresi) | 5 pemeriksaan: syarat soal, Shigeru normal, tanpa rule liar, ip rule standar, regresi internet |

### Verifikasi

Setelah pemulihan ([`bukti/soal9/`](bukti/soal9) — `break-output.txt`, `symptom.txt`, `diagnose.txt`, `verify.txt`, ringkasan):

| Pemeriksaan | Hasil |
|---|---|
| Lilith → ping Armisael (syarat soal) | OK |
| Shigeru: default via Gendo + LAN14 via Makoto + ip_forward=1 | OK |
| Shigeru: tanpa rule DROP liar, ip rule hanya 3 standar | OK |
| Regresi: Armisael → 8.8.8.8 (NAT & firewall utuh) | OK |

![gejala](assets/soal9-symptom.png)

![diagnose](assets/soal9-diagnose.png)

![restore](assets/soal9-restore.png)

![verify](assets/soal9-verify.png)

## Soal 10

> Jalankan break_nat.sh di Misato dan di Gendo. Cage tidak bisa ping 8.8.8.8 padahal Spy baik-baik saja dan ping Cage ke Lilith normal. Jelaskan kenapa Cage terdampak tapi Intel tidak, dan sebutkan di router mana alamat sumber diterjemahkan.

### Konfigurasi

Script sabotase asisten yang sama dijalankan di dua node (fase `break` soal10.py — isi tidak dibaca saat eksekusi). Gejala direproduksi (`symptom`): Unit-01 (Cage) tidak bisa ping 8.8.8.8, Spy (Intel) tetap bisa, dan ping Cage→Lilith normal — persis narasi soal.

Diagnosis (`diagnose`) + tracing tcpdump pada tiga titik (Misato eth0, Gendo eth7, Gendo eth0) menemukan **dua sabotase NAT yang saling mengunci**:

| # | Node | Temuan | Efek |
|---|---|---|---|
| 1 | Misato | `SNAT --to-source 172.31.99.1` untuk `10.70.4.64/29` (Cage) keluar eth0, kecuali tujuan `10.70.0.0/16` | Paket dari Cage ke internet berangkat dengan alamat ilegal `172.31.99.1` — tak bisa dibalas |
| 2 | Gendo | `RETURN` di posisi 1 POSTROUTING, khusus `-s 10.70.4.64/29 -o eth0` | Paket dari Cage **bypass MASQUERADE** — keluar internet dengan alamat internal `10.70.4.66` yang tak dirutekan balik |
| 3 | Gendo + Misato | Conntrack kotor (entry `172.31.99.1`) | Koneksi baru tetap diblokir oleh entry lama sampai conntrack diflush |

Tcpdump membuktikan: paket tiba di eth0 Gendo dengan sumber masih `10.70.4.66` — RETURN menjaringnya sebelum MASQUERADE sempat bekerja.

**Jawaban konsep soal**:
- **Kenapa Cage terdampak tapi Intel tidak**: sabotase mengincar *jalur* Cage secara spesifik (subnet `10.70.4.64/29`). Kedua rule men-scope subnet Cage pada dua hop berbeda (Misato SNAT + Gendo RETURN). Spy di Intel (`10.70.4.100/30`) melalui jalur Kaji→Gendo yang tidak melintasi Misato dan tidak match scope rule sabotase.
- **Di router mana alamat sumber diterjemahkan**: di **Gendo** — satu-satunya router dengan rule MASQUERADE. Misato hanya router biasa tanpa NAT; verifikasi konfirmasi tabel nat Misato bersih dan counter MASQUERADE Gendo bertambah setiap kali node internal mengirim ke internet.

Pemulihan (`restore`): buang seluruh rule NAT non-MASQUERADE-scope di kedua node, flush conntrack, re-eksekusi `/root/init.sh`.

**Alat per-soal** (`soal10.py` + `verify_soal10.py`, kode lengkap di [`assets/soal_10_scripts/`](assets/soal_10_scripts)):

| Fase | Node | Command yang dijalankan | Cek |
|---|---|---|---|
| `break <file>` | Misato + Gendo | push file asisten → `sh /root/break_nat.sh` di **kedua node** | isi tidak dibaca; output per node disimpan |
| `symptom` | Unit-01 + Spy | `ping -c 3 -W 2 8.8.8.8` dari Unit-01 dan Spy; `ping -c 3 -W 2 10.70.4.74` dari Unit-01 | Unit-01 harus GAGAL, Spy harus OK, antar-LAN harus OK (narasi soal) |
| `diagnose` | Misato + Gendo | `iptables -t nat -S` + `iptables -S` + `ip route show default` + `ip_forward` + `nft list table ip nat` (khusus Gendo) | rule NAT non-MASQUERADE, DROP/REJECT liar, forwarding, counter nft |
| `restore` | Misato + Gendo | `iptables -t nat -S POSTROUTING` difilter → rule non-scope dihapus → `conntrack -F` → `sh /root/init.sh` | nat liar bersih, conntrack flush, init tanpa INIT_FAIL |
| `verify` | Unit-01 + Spy + Gendo + Misato | `ping 8.8.8.8` (Unit-01, Spy), `ping 10.70.4.74` (Unit-01), `iptables -t nat -S` + counter nft sebelum/sesudah ping (Gendo), `iptables -t nat -S` (Misato) | 6 pemeriksaan: syarat soal, tidak terdampak, antar-LAN, MASQUERADE + counter, Misato bersih |

### Verifikasi

Setelah pemulihan ([`bukti/soal10/`](bukti/soal10) — `symptom.txt`, `diagnose.txt`, `verify.txt`, ringkasan):

| Pemeriksaan | Hasil |
|---|---|
| Unit-01 → 8.8.8.8 (syarat soal) | OK |
| Spy → 8.8.8.8 (tidak terdampak) | OK |
| Unit-01 → Lilith (antar-LAN) | OK |
| Gendo: MASQUERADE utuh + counter naik (delta +1 flow) | OK |
| Misato: tabel nat BERSIH (NAT hanya di Gendo) | OK |

![symptom](assets/soal10-symptom.png)

![diagnose](assets/soal10-diagnose.png)

![restore](assets/soal10-restore.png)

![verify](assets/soal10-verify.png)

## Soal 11

> Casper harus jadi hantu: tidak ada perangkat lain yang boleh mem-ping Casper, termasuk yang satu switch. Casper sendiri tetap boleh mem-ping siapa saja. Layanan TCP 5000 Casper tetap hidup.

### Konfigurasi

Firewall di Magi-Casper dipasang lewat init-nya (blok `# 6. soal 11`). Prinsip: **policy INPUT DROP** dengan hanya tiga pintu masuk — loopback, balasan koneksi yang sudah ada, dan TCP 5000:

```sh
iptf() { iptables -C $@ 2>/dev/null || iptables -A $@; }   # idempoten
iptables -P INPUT DROP
iptf INPUT -i lo -j ACCEPT
iptf INPUT -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT
iptf INPUT -p tcp --dport 5000 -j ACCEPT
```

Semantik "hantu" tercapai lewat dua sisi rule yang sama:

- **Ping ke Casper gagal**: echo-request yang masuk tidak cocok dengan satu pun allow — jatuh ke policy DROP. Berlaku untuk semua sumber, termasuk Magi-Balthasar/Melchior yang satu switch.
- **Ping dari Casper berhasil**: echo-request keluar tidak tersentuh (chain OUTPUT), dan balasannya kembali sebagai koneksi ESTABLISHED — diterima rule conntrack.
- **TCP 5000 tetap hidup**: rule `--dport 5000` menjaga listener soal 7 tetap dapat diakses — Casper hantu, bukan mati.

### Verifikasi

Verifikasi dikerjakan manual dari console node (bukti teks tiap uji di [`bukti/soal11/`](bukti/soal11) — `ping/`, `tcp-5000.txt`, `iptables-casper.txt`). 6/6 uji lolos:

| Uji | Harapan | Hasil |
|---|---|---|
| Balthasar ping Casper (satu switch) | ditolak | OK |
| Lilith ping Casper (lintas cabang) | ditolak | OK |
| Casper ping Balthasar | jalan | OK |
| Casper ping Lilith | jalan | OK |
| TCP 5000 dari Balthasar (pesan `ghost-alive-*` diterima) | layanan hidup | OK |
| iptables: policy DROP + lo/established/dport-5000 | sesuai desain | OK |

![balthasar casper](assets/soal11-balthasar-casper.png)

![casper lilith](assets/soal11-casper-lilith.png)

![tcp 5000](assets/soal11-tcp-5000.png)

![iptables casper](assets/soal11-iptables-casper.png)

## Soal 12

> Jalankan break_fw.sh di Magi-Casper. Casper tidak bisa ping 8.8.8.8 dan tidak bisa apt-get update. Unit-00 juga tidak bisa menyambung ke TCP 5000 Casper. Ping ke Casper tetap ditolak, dan itu memang benar. Perbaiki tanpa membatalkan tujuan hardening: Casper tetap menolak semua lalu lintas masuk yang tidak diizinkan, dan policy INPUT tetap DROP.

### Konfigurasi

Script sabotase asisten dijalankan tanpa dibaca (`soal12.py break`). Gejala direproduksi (`symptom`): Casper gagal ping 8.8.8.8, gagal apt-get update, Unit-00 gagal menyambung TCP 5000 — sementara ping ke Casper tetap ditolak.

Diagnosis (`diagnose` — chain INPUT dibandingkan terhadap desain soal 11) menemukan **tiga perubahan**:

| # | Temuan | Efek |
|---|---|---|
| 1 | Rule `ESTABLISHED,RELATED` dihapus | Balasan ping/apt Casper tidak diterima — ping 8.8.8.8 dan apt-get update gagal |
| 2 | Rule `--dport 5000` dihapus | Unit-00 (dan siapa pun) tidak bisa menyambung ke layanan MAGI |
| 3 | `DROP icmp` disisipkan di posisi 2 | Ping ditolak eksplisit — narasi "ping tetap ditolak, dan itu memang benar" terpenuhi, tapi lewat rule DROP sabotase, bukan policy DROP hardening |

Pemulihan (`restore`) membangun ulang chain INPUT **secara deterministik sesuai desain**: flush seluruh rule `-A INPUT` → `iptables -P INPUT DROP` → pasang ulang lo / established / dport-5000 → `conntrack -F`. Pendekatan rebuild ini menjamin dua hal sekaligus: rule sabotase apa pun yang menempel ikut terbuang, dan **hardening tidak pernah diangkat** — policy DROP utuh dari awal sampai akhir, jadi "perbaiki tanpa membatalkan tujuan hardening" terpenuhi secara konstruksi.

**Alat per-soal** (`soal12.py` + `verify_soal12.py`):

| Fase | Node | Command yang dijalankan | Cek |
|---|---|---|---|
| `break <file>` | Magi-Casper | push file asisten → `sh /root/break_fw.sh` | isi tidak dibaca |
| `symptom` | Casper + Unit-00 | `ping -c 3 8.8.8.8`, `apt-get update`, `nc 10.70.4.58 5000` dari Unit-00, `ping` dari Balthasar | tiga gejala gagal + hardening tetap menolak |
| `diagnose` | Magi-Casper | `iptables -S INPUT` + `iptables -L INPUT -v -n --line-numbers` + `conntrack -C` | diff vs desain soal-11: allow hilang, rule liar, urutan |
| `restore` | Magi-Casper | `iptables -D INPUT 1` hingga habis → `-P INPUT DROP` → 3 allow → `conntrack -F` | rebuild deterministik, policy DROP utuh |
| `verify` | Casper + Unit-00 + Balthasar | `nc` 5000 (pesan diterima), `apt-get update`, `ping 8.8.8.8`, `ping` dari Balthasar, `iptables -S INPUT` | 5 pemeriksaan: layanan pulih, keluar jalan, hantu utuh, iptables persis desain |

### Verifikasi

5/5 lolos ([`bukti/soal12/`](bukti/soal12) — `symptom.txt`, `diagnose.txt`, `unit00-nc5000.txt`, `apt-update.txt`, `ping-8.txt`, `ghost-intact.txt`, `iptables.txt`, ringkasan):

| Uji | Hasil |
|---|---|
| Unit-00 → nc Casper:5000 (pesan `soal12-ok-*` diterima) | OK |
| apt-get update di Casper | OK |
| Casper → ping 8.8.8.8 | OK |
| Balthasar ping Casper (hardening utuh — tetap hantu) | GAGAL (benar) |
| iptables persis desain: policy DROP + tepat 3 allow | OK |

![symptom](assets/soal12-symptom.png)

![diagnose](assets/soal12-diagnose.png)

![diagnose](assets/soal12-restore.png)

![verify](assets/soal12-verify.png)

## Soal 13

> Brankas Balthasar: hanya Casper dan semua Pilot yang boleh menyambung ke TCP 5000 dan 5001. Node lain, termasuk yang satu switch, harus langsung ditolak di kedua port itu, bukan dibiarkan menggantung sampai timeout. Lalu lintas lain tidak boleh terganggu. Balthasar tetap harus bisa ping 8.8.8.8 dan menerima balasannya.

### Konfigurasi

Firewall vault dipasang di init Magi-Balthasar (blok `# 6. soal 13`). Prinsip: **rule TCP ter-scope hanya untuk port 5000/5001** — lalu lintas lain (ICMP, port lain, koneksi keluar) tidak pernah tersentuh, dan policy chain tetap default ACCEPT:

```sh
iptv INPUT -i lo -j ACCEPT
iptv INPUT -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT   # balasan ping 8.8.8.8
iptv INPUT -s 10.70.4.58/32  -p tcp -m multiport --dports 5000,5001 -j ACCEPT  # Casper
iptv INPUT -s 10.70.4.66/32  -p tcp -m multiport --dports 5000,5001 -j ACCEPT  # Unit-01
iptv INPUT -s 10.70.4.67/32  -p tcp -m multiport --dports 5000,5001 -j ACCEPT  # Unit-02
iptv INPUT -s 10.70.4.68/32  -p tcp -m multiport --dports 5000,5001 -j ACCEPT  # Unit-00
iptv INPUT -s 10.70.3.130/32 -p tcp -m multiport --dports 5000,5001 -j ACCEPT # Sachiel
iptv INPUT -p tcp -m multiport --dports 5000,5001 -j REJECT --reject-with tcp-reset
```

Tiga keputusan desain: (1) **urutan** — lima allow spesifik dulu, REJECT umum terakhir, sehingga packet traversal mengizinkan Casper+Pilot sebelum menolak dunia; (2) **REJECT `--reject-with tcp-reset`** memenuhi "ditolak seketika" — penolak terasa sebagaimana koneksi refused, bukan diam sampai timeout; (3) **multiport** `5000,5001` dalam satu rule per sumber menjaga tabel ringkas.

Verifikasi dikerjakan manual dari console node (bukti teks tiap uji disimpan di [`bukti/soal13/nc/`](bukti/soal13/nc)):

| Uji | Node | Command | Hasil yang diharapkan |
|---|---|---|---|
| Pilot & Casper masuk | Unit-01 (:5000, :5001), Sachiel (:5000), Casper (:5000) | `printf 'pesan\n' \| nc -w 3 10.70.4.59 <port>` | terkirim, dan pesan tercatat di `recv-<port>.txt` Balthasar |
| Lainnya ditolak seketika | Lilith (:5000, :5001), Melchior (:5000) | idem | koneksi ditolak seketika (reset, bukan menggantung) |
| Lalu lintas lain utuh | Lilith → Balthasar; Balthasar → 8.8.8.8 | `ping -c 3` | ICMP lolos; internet + balasan jalan |

### Verifikasi

9/9 uji lolos ([`bukti/soal13/`](bukti/soal13) — `nc/` per uji lengkap dengan durasi, `iptables-balthasar.txt`, ringkasan):

| Uji | Hasil |
|---|---|
| Unit-01 → :5000 dan :5001 (Pilot) | OK (pesan diterima) |
| Sachiel → :5000 (Pilot) | OK |
| Casper → :5000 (satu-satunya non-Pilot) | OK |
| Lilith → :5000 dan :5001 | DITOLAK dalam 0.5s (seketika) |
| Melchior → :5000 (satu switch) | DITOLAK dalam 0.5s (seketika) |
| ping Lilith → Balthasar (ICMP tak tersentuh) | OK |
| ping Balthasar → 8.8.8.8 + balasan | OK |

![pilot masuk](assets/soal13-pilot-masuk.png)

![ditolak seketika](assets/soal13-ditolak-seketika.png)

![tak terganggu](assets/soal13-tak-terganggu.png)

## Soal 14

> Pen-Pen hanya boleh dihubungi sesuai jadwal: Pilot 08.00-16.00 Senin-Jumat, Staf Geofront 17.00-23.00 setiap hari, Terduga Dummy System tidak pernah, Lainnya bebas. Jadwal disimpan sebagai variabel PILOT_START, PILOT_STOP, PILOT_DAYS, STAF_START, STAF_STOP di awal script. iptables membaca jam UTC, 7 jam lebih lambat dari WIB.

### Konfigurasi

Jadwal dipasang di init Pen-Pen (blok `# 6. soal 14`). Rule hidup di chain khusus **`PP_SCHED`** yang di-flush setiap eksekusi — sehingga mengubah variabel lalu re-run menerapkan jadwal baru bersih tanpa rule lama menumpuk. Variabel di awal blok sesuai ketentuan soal, dapat dioverride lewat env untuk pengujian:

```sh
PILOT_START=${PILOT_START:-01:00}            # 08.00 WIB = 01.00 UTC
PILOT_STOP=${PILOT_STOP:-09:00}              # 16.00 WIB = 09.00 UTC
PILOT_DAYS=${PILOT_DAYS:-Mon,Tue,Wed,Thu,Fri}
STAF_START=${STAF_START:-10:00}             # 17.00 WIB = 10.00 UTC
STAF_STOP=${STAF_STOP:-16:00}               # 23.00 WIB = 16.00 UTC

iptables -N PP_SCHED 2>/dev/null || true
iptables -F PP_SCHED
iptables -C INPUT -j PP_SCHED 2>/dev/null || iptables -A INPUT -j PP_SCHED
```

Isi chain sesuai urutan kategori (hanya `icmp` dan `tcp --dport 80` — dua lalu lintas yang dibatasi soal):

| Kategori | Anggota | Rule |
|---|---|---|
| Terduga Dummy System | Dummy-Plug, Entry-Plug, Spy | `DROP` icmp + tcp:80 — tidak pernah |
| Pilot | Unit-01, Unit-02, Unit-00, Sachiel | `-m time --timestart $PILOT_START --timestop $PILOT_STOP --weekdays "$PILOT_DAYS" -j ACCEPT` untuk icmp & tcp:80, lalu `DROP` untuk sisanya |
| Staf Geofront | Lilith, Adam | `-m time --timestart $STAF_START --timestop $STAF_STOP -j ACCEPT` (tiap hari), lalu `DROP` |
| Lainnya | semua node di luar kategori | tidak match PP_SCHED → RETURN → tidak dibatasi |

Konversi WIB→UTC diperhitungkan langsung pada nilai default: 08.00 WIB = 01.00 UTC, 16.00 WIB = 09.00 UTC, 17.00 WIB = 10.00 UTC, 23.00 WIB = 16.00 UTC.

### Verifikasi

Verifikasi dikerjakan manual dari console node (bukti teks tiap uji di [`bukti/soal14/nc/`](bukti/soal14/nc)). Dua kondisi diuji sesuai perintah soal — variabel diubah agar jadwal cocok dengan jam pengujian, lalu agar tidak cocok:

**Kondisi A — jadwal COCOK** (window mencakup jam uji, hari uji ikut diaktifkan; jam UTC Pen-Pen saat uji: `14:25 Sat`):

| Pengirim | Command | Hasil |
|---|---|---|
| Unit-01 (Pilot) | `ping 10.70.3.195` + `nc 10.70.3.195 80` | diizinkan — ping 0% loss, `nc` dijawab `Welcome to Pen-Pen` |
| Lilith (Staf) | idem | diizinkan |
| Spy (Dummy System) | idem | **DITOLAK** — tidak pernah, di jadwal apa pun |
| Quarters (Lainnya) | idem | **bebas** — tak terpengaruh jadwal |

**Kondisi B — jadwal TIDAK COCOK** (window dipindah ke jam lain):

| Pengirim | Hasil |
|---|---|
| Unit-01 (Pilot) | **DITOLAK** — di luar jam pilot |
| Lilith (Staf) | **DITOLAK** — di luar jam staf |
| Spy (Dummy System) | **DITOLAK** |
| Quarters (Lainnya) | **tetap bebas** |

Setelah pengujian, jadwal default dipulihkan (re-run init tanpa env override; chain ter-flush lalu diisi default). Isi chain `PP_SCHED` versi default terdokumentasi di [`bukti/soal14/pp-sched.txt`](bukti/soal14/pp-sched.txt).

![kondisi a](assets/soal14-kondisi-a.png)

![kondisi b](assets/soal14-kondisi-b.png)

![pp sched](assets/soal14-pp-sched.png)

## Soal 15

> Banjir ping di pusat komando: batasi Tokyo3-Core agar hanya menjawab maksimal 5 ping per detik, dan buang kelebihannya. Aturan tidak boleh mengganggu ping di bawah batas, tidak boleh membatasi ping keluar Tokyo3-Core. Pastikan rule mengenai paket yang dituju; periksa urutan rule dan jenis paketnya.

### Konfigurasi

Rate limit dipasang di init Tokyo3-Core (blok `# 6. soal 15`):

```sh
iptl INPUT -p icmp --icmp-type echo-request -m hashlimit \
  --hashlimit-name t3cping --hashlimit-above 5/second \
  --hashlimit-burst 5 --hashlimit-mode srcip -j DROP
```

Empat keputusan sesuai tuntutan soal:

1. **Rule mengenai paket yang dituju**: match eksplisit `-p icmp --icmp-type echo-request` — hanya permintaan ping **masuk**; jenis paket lain tak tersentuh.
2. **Urutan & chain**: rule di chain INPUT (tujuan Tokyo3-Core), sebelum policy ACCEPT — paket banjir di-DROP, paket di bawah limit lolos.
3. **Ping di bawah batas tak terganggu**: `--hashlimit-above 5/second` hanya menjaring di atas 5/detik; trafik jarang dijawab normal.
4. **Ping keluar tak terbatas**: rule hanya ada di INPUT — chain OUTPUT tidak tersentuh, sehingga burst ping dari Tokyo3-Core sendiri bebas.

`--hashlimit-mode srcip` membuat limit dihitung per alamat sumber (banjir dari satu node tidak menyita jatah node lain), dan counter rule menjadi bukti pembuangan yang diminta soal.

### Verifikasi

Verifikasi dikerjakan manual dari console node (bukti teks di [`bukti/soal15/`](bukti/soal15)):

| Uji | Command | Hasil |
|---|---|---|
| Banjir ping rapat | dari Lilith: `ping -i 0.1 -c 50 10.70.4.106` | dijawab **30/50** — sebagian hilang (20 dibuang) |
| Counter pembuangan naik | di Tokyo3-Core: `nft list ruleset` (baris meter `t3cping`) | counter DROP **0 → 20 → 40** naik tiap banjir |
| Ping normal tak terganggu | dari Lilith: `ping -c 1` (1 paket/5 detik, dua sampel) | **semua dijawab** |
| Ping keluar tak terbatas | dari Tokyo3-Core: `ping -i 0.1 -c 10 10.70.4.74` | **10/10 dijawab** |

Catatan teknis yang didokumentasikan: counter live terbaca dari sisi nft (`nft list ruleset`) — tampilan `iptables -L -v` pada stack iptables-nft menampilkan counter beku; dan meter hashlimit pasca-banjir besar memerlukan ±45 detik sebelum menerima kembali — sesuai perilaku token bucket.

![banjir](assets/soal15-banjir.png)

![counter](assets/soal15-counter.png)

![ping normal](assets/soal15-ping-normal.png)

## Soal 16

> Setiap koneksi TCP dari Dummy-Plug ke port 22, 23, 3306 Tokyo3-Core dicatat dengan prefix SCAN-NERV: lalu ditolak seketika. Port 80 dan 8080 tetap bisa diakses.

### Konfigurasi

*(akan diisi)*

### Verifikasi

*(akan diisi)*

## Soal 17

> Di Fuyutsuki, alihkan setiap koneksi TCP dari Magi-Casper ke Zeruel supaya sampai di Pen-Pen tanpa Casper sadar; balasan tetap terlihat dari Zeruel. Ping tidak dialihkan. Tunjukkan tabel conntrack.

### Konfigurasi

*(akan diisi)*

### Verifikasi

*(akan diisi)*

## Soal 18

> Di Shigeru: node dalam zona Monolith+Radar boleh memulai koneksi ke mana saja; node luar tidak boleh memulai koneksi masuk, kecuali ping dari subnet Terminal. Tolak berdasarkan arah datang dari sisi Shigeru yang menghadap Gendo.

### Konfigurasi

*(akan diisi)*

### Verifikasi

*(akan diisi)*

## Soal 19

> Blokir semua lalu lintas masuk dan keluar Armisael, termasuk ke gateway dan tetangga satu switch, tanpa menghukum Zeruel. Isolasi dikerjakan di Shigeru, bukan di dalam Armisael.

### Konfigurasi

*(akan diisi)*

### Verifikasi

*(akan diisi)*

## Soal 20

> Pilih tiga node (minimal satu router): simpan rule dengan iptables-save ke /root/<nama>.rules, flush semua rule + rute, pulihkan dengan iptables-restore + /root/<nama>.sh, ulangi dua kali tanpa dobel. Hasil sama dan node berfungsi.

### Konfigurasi

*(akan diisi)*

### Verifikasi

*(akan diisi)*

---

## Struktur Repository

| Jalur | Isi |
|---|---|
| `assets/` | Pohon VLSM dan screenshot bukti tiap soal (`soalN-*.png`) |
| `inits/` | Init script setiap node (`/root/init.sh`) |
| `bukti/soal2/` | Inventori topologi, `ip -br` + ip_forward 17 router, ping 2 ujung 16 link |
| `bukti/soal3/` | `ip route show` 17 router (48 rute terverifikasi), IP sementara node uji, 6 ping bukti |
| `bukti/soal4/` | Rule NAT Gendo, ping internet/DNS Armisael & Lilith, counter MASQUERADE per flow |
| `gns3/` | Export project GNS3 *(menyusul di akhir pengerjaan)* |
| `assets/soal_9_scripts/`, `assets/soal_10_scripts/`, `assets/soal_12_scripts/` | Script eksekutor & verifikasi soal sabotase (9, 10, 12) |
| Spreadsheet | [Modul 5 - Operation Geofront - K-13](https://docs.google.com/spreadsheets/d/1MhwS-NdOhFuMhcFcdckIFui4IpnK9L1RyFxM_VXH_7U) |
