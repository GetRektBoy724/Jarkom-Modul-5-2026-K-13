# Laporan Resmi Praktikum Modul 5 Jarkom

| No | Nama Anggota | NRP |
|---|---|---|
| 1. | Atik Putri Matulina | 5027251128 |
| 2. | Muhammad Syihan Zhafiri | 5027251052 |

> Prefix IP Kelompok: `10.70.0.0/16` (K-13) · Platform: **GNS3** (image `ardhptr21/alpinet:latest`) · Tema soal: **Operation Geofront** (17 router, 17 LAN, 16 link antar-router, NAT tunggal di Gendo).

## Pembagian Tugas

| Bagian | Pengerja |
|---|---|
| Babak 1 — Membangun Geofront (soal 1–8) | Muhammad Syihan Zhafiri |
| Babak 2 + 3 + Final — Sabotase, Keamanan, dan Recovery (soal 9–20) | Atik Putri Matulina |

---

## A. Pengerjaan Babak 1 — Membangun Geofront

*Dikerjakan oleh Muhammad Syihan Zhafiri (NRP 5027251052).*

### Soal 1 — VLSM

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
| L1 | Gendo–Yui | 10.70.4.108 | /30 | 10.70.4.109 | 10.70.4.111 | 2 | 0 |
| L2 | Gendo–Fuyutsuki | 10.70.4.112 | /30 | 10.70.4.113 | 10.70.4.115 | 2 | 0 |
| L3 | Gendo–Hikari | 10.70.4.116 | /30 | 10.70.4.117 | 10.70.4.119 | 2 | 0 |
| L4 | Gendo–Asuka | 10.70.4.120 | /30 | 10.70.4.121 | 10.70.4.123 | 2 | 0 |
| L5 | Gendo–Shigeru | 10.70.4.124 | /30 | 10.70.4.125 | 10.70.4.127 | 2 | 0 |
| L6 | Gendo–Misato | 10.70.4.128 | /30 | 10.70.4.129 | 10.70.4.131 | 2 | 0 |
| L7 | Gendo–Kaji | 10.70.4.132 | /30 | 10.70.4.133 | 10.70.4.135 | 2 | 0 |
| L8 | Yui–Rei | 10.70.4.136 | /30 | 10.70.4.137 | 10.70.4.139 | 2 | 0 |
| L9 | Yui–Shinji | 10.70.4.140 | /30 | 10.70.4.141 | 10.70.4.143 | 2 | 0 |
| L10 | Yui–Mari | 10.70.4.144 | /30 | 10.70.4.145 | 10.70.4.147 | 2 | 0 |
| L11 | Fuyutsuki–Toji | 10.70.4.148 | /30 | 10.70.4.149 | 10.70.4.151 | 2 | 0 |
| L12 | Fuyutsuki–Maya | 10.70.4.152 | /30 | 10.70.4.153 | 10.70.4.155 | 2 | 0 |
| L13 | Hikari–Kaworu | 10.70.4.156 | /30 | 10.70.4.157 | 10.70.4.159 | 2 | 0 |
| L14 | Asuka–Kensuke | 10.70.4.160 | /30 | 10.70.4.161 | 10.70.4.163 | 2 | 0 |
| L15 | Asuka–Ritsuko | 10.70.4.164 | /30 | 10.70.4.165 | 10.70.4.167 | 2 | 0 |
| L16 | Shigeru–Makoto | 10.70.4.168 | /30 | 10.70.4.169 | 10.70.4.171 | 2 | 0 |

Total: **33 subnet** (17 LAN + 16 link antar-router) dengan total pemakaian **1003 IP**; seluruh alokasi berada di dalam `10.70.0.0/21` sehingga sisa blok `10.70.8.0/21` masih tersedia (tidak dipakai).

Contoh perhitungan satu subnet (Garden): kebutuhan = 14 host Garden-Staff + 1 gateway router = 15 IP. Prefix `/28` hanya menyediakan 14 IP usable (15 > 14), sehingga dipilih `/27` (30 IP usable), dengan gateway `10.70.4.1` dan broadcast `10.70.4.31`.

Pohon pembagian IP:

![pohon-vlsm](assets/pohon-vlsm-modul5.png)

Pohon dihasilkan dari binary splitting blok `10.70.0.0/16` hingga diperoleh blok terkecil yang menampung kebutuhan tiap subnet. Lingkaran merah menandai subnet jalur **Dummy-Plug → Armisael** (Dummy-Plug di Lab → Ritsuko → Asuka → Gendo → Shigeru → Armisael di Monolith), yaitu `LAN9 (10.70.4.48/29)`, `L15 (10.70.4.164/30)`, `L4 (10.70.4.120/30)`, `L5 (10.70.4.124/30)`, dan `LAN13 (10.70.4.80/29)`.

Tabel lengkap beserta IP per node ada di [spreadsheet Modul 5 - Operation Geofront - K-13](https://docs.google.com/spreadsheets/d/1MhwS-NdOhFuMhcFcdckIFui4IpnK9L1RyFxM_VXH_7U).

### Soal 2 — Topologi dan IP

Topologi dibangun di GNS3 sesuai `topo_5.png`: **17 router** docker (`ardhptr21/debinet:latest`), **17 Ethernet switch**, **25 container host**, dan **NAT1** yang hanya terhubung ke Gendo. Posisi seluruh 60 node dipetakan blob-per-blob dari gambar soal sehingga tata letak kanvas identik dengan foto; total **59 link** (16 antar-router, 17 router-switch, 25 host-switch, 1 Gendo–NAT).

Setiap router dikonfigurasi melalui `/root/init.sh` masing-masing (lihat [`inits/`](inits)) yang berisi: hostname, seluruh alamat interface sesuai tabel Soal 1, penerapan live yang idempoten (`ip link set up` + `ip addr replace`), dan **ip_forward = 1 di semua router**. Image debinet menjalankan ulang `/root/init.sh` pada setiap boot, sehingga konfigurasi persisten.

Gendo mendapat alamat eth0 dari **DHCP NAT1**. Ada dua rintangan yang diatasi di script init (blok dhcp):

1. debinet tidak membawa klien DHCP apa pun (`udhcpc`/`dhclient` tidak ada) → `isc-dhcp-client` di-bootstrap lewat `apt-get` terlebih dahulu.
2. Saat pengerjaan, dnsmasq pada jaringan `virbr0` di host GNS3 sempat mati untuk seluruh kelas (153 DHCPDISCOVER dari 6 MAC berbeda, 0 OFFER) → script memakai fallback statis `192.168.122.50/24` (di luar pool DHCP `.100`–`.254`, tidak mungkin bentrok) dan **otomatis berpindah ke lease DHCP asli begitu host diperbaiki** — setelah dnsmasq hidup kembali, Gendo kembali menerima lease murni dari NAT1.

Verifikasi (`bukti/soal2/`): `ip -br addr` + status `ip_forward` tersimpan untuk 17 router (`ipbr/`), dan ping **dua ujung tiap link router-ke-router** berhasil **16/16 link, 32/32 ping dua arah** (`ping/`, ringkasan di `ringkasan-verifikasi.md`).

### Soal 3 — Routing Statis

Routing statis minimal sesuai ketentuan: router selain Gendo cukup **satu default route ke atas + rute untuk subnet di bawahnya**; Gendo memakai default ke NAT1 (dari DHCP). Total **48 entri**: 23 static di Gendo, 8 rute subnet di router cabang (Yui 3, Fuyutsuki 2, Asuka 2, Shigeru 1), dan 17 default route.

Ringkasan CIDR yang wajib (subnet satu cabang yang tepat menjadi satu CIDR):

| Cabang | Subnet yang digabung | Hasil ringkasan |
|---|---|---|
| Shigeru | LAN13 Monolith `10.70.4.80/29` + LAN14 Radar `10.70.4.88/29` | `10.70.4.80/28` → Shigeru |
| Asuka | L14 `10.70.4.160/30` + L15 `10.70.4.164/30` | `10.70.4.160/29` → Asuka |

Subnet lain tidak dapat digabung tepat menjadi satu CIDR per cabang (alokasi VLSM menurut tie-break soal membuat subnet antar-cabang berinterspersi), sehingga tetap rute spesifik.

Pelukan teknis yang diatasi: `ip route replace` **menolak next-hop yang belum terjangkau** saat route dibuat, sehingga next-hop Gendo untuk subnet di bawah router tingkat-2 (Garden, Dock, Medic, Dogma, link L8–L16) harus menunjuk **IP router tingkat-1** (Yui/Fuyutsuki/Hikari) yang terhubung langsung, bukan IP link yang lebih dalam; `via <IP sendiri>` juga menghasilkan forwarding rusak (kernel menerimanya lewat tabel local). Tabel lengkap dan per-router ada di [`bukti/soal3/rute/`](bukti/soal3/rute).

Untuk soal 3–5 dipakai **IP sementara** pada node uji (IP permanen di soal 6): Armisael `10.70.4.83/29`, Lilith `10.70.4.74/29`, Sachiel `10.70.3.130/26`, Comm-Net `10.70.2.2/24` — masing-masing terverifikasi ping ke gateway-nya.

Bukti (`bukti/soal3/`): Armisael berhasil ping ke **Lilith, Sachiel, dan Comm-Net** (3/3 wajib) plus arah balik (3/3) — total 6/6 ping lintas cabang (`ping/`), dan `ip route show` 17 router terverifikasi cocok dengan tabel rute (`rute/`).

### Soal 4 — NAT

*(akan diisi)*

### Soal 5 — Firewall Gendo

*(akan diisi)*

### Soal 6 — IP Statis Semua Node

*(akan diisi)*

### Soal 7 — Listener MAGI

*(akan diisi)*

### Soal 8 — Layanan Pen-Pen dan Tokyo3-Core

*(akan diisi)*

---

## B. Pengerjaan Babak 2, 3, dan Final — Sabotase, Keamanan, dan Recovery

*Dikerjakan oleh Atik Putri Matulina (NRP 5027251128).*

### Soal 9 — break_routing.sh

*(akan diisi)*

### Soal 10 — break_nat.sh

*(akan diisi)*

### Soal 11 — Casper Hantu

*(akan diisi)*

### Soal 12 — break_fw.sh

*(akan diisi)*

### Soal 13 — Brankas Balthasar

*(akan diisi)*

### Soal 14 — Jadwal Pen-Pen

*(akan diisi)*

### Soal 15 — Limit Ping Tokyo3-Core

*(akan diisi)*

### Soal 16 — Log SCAN-NERV

*(akan diisi)*

### Soal 17 — DNAT Fuyutsuki

*(akan diisi)*

### Soal 18 — Zona Monolith dan Radar

*(akan diisi)*

### Soal 19 — Isolasi Armisael

*(akan diisi)*

### Soal 20 — Uji Kebakaran Geofront

*(akan diisi)*

---

## C. Deliverables

| Berkas | Keterangan |
|---|---|
| `assets/pohon-vlsm-modul5.png` | Pohon pembagian IP VLSM (jalur Dummy-Plug → Armisael dilingkari) |
| `inits/` | Init script tiap router (`/root/init.sh`): IP, forwarding, rute statis |
| `bukti/soal2/` | Inventori, `ip -br` + ip_forward 17 router, ping 2 ujung 16 link |
| `bukti/soal3/` | `ip route show` 17 router, IP sementara node uji, bukti ping Armisael |
| `gns3/K-13-MODUL-5.gns3project` | Export project GNS3 *(menyusul)* |
| Template spreadsheet | [Modul 5 - Operation Geofront - K-13](https://docs.google.com/spreadsheets/d/1MhwS-NdOhFuMhcFcdckIFui4IpnK9L1RyFxM_VXH_7U) |
