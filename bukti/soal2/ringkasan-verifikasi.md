# Ringkasan verifikasi soal 2
# waktu: 2026-11-24 15:27:02

## ip_forward semua router
- semua router OK (ip_forward = 1)

## ping dua ujung 16 link
| Link | Dari | IP | Ke | IP | Hasil |
|---|---|---|---|---|---|
| L1 | Gendo | 10.70.4.109 | Yui | 10.70.4.110 | Gendo->Yui OK, Yui->Gendo OK |
| L2 | Gendo | 10.70.4.113 | Fuyutsuki | 10.70.4.114 | Gendo->Fuyutsuki OK, Fuyutsuki->Gendo OK |
| L3 | Gendo | 10.70.4.117 | Hikari | 10.70.4.118 | Gendo->Hikari OK, Hikari->Gendo OK |
| L4 | Gendo | 10.70.4.121 | Asuka | 10.70.4.122 | Gendo->Asuka OK, Asuka->Gendo OK |
| L5 | Gendo | 10.70.4.125 | Shigeru | 10.70.4.126 | Gendo->Shigeru OK, Shigeru->Gendo OK |
| L6 | Gendo | 10.70.4.129 | Misato | 10.70.4.130 | Gendo->Misato OK, Misato->Gendo OK |
| L7 | Gendo | 10.70.4.133 | Kaji | 10.70.4.134 | Gendo->Kaji OK, Kaji->Gendo OK |
| L8 | Yui | 10.70.4.137 | Rei | 10.70.4.138 | Yui->Rei OK, Rei->Yui OK |
| L9 | Yui | 10.70.4.141 | Shinji | 10.70.4.142 | Yui->Shinji OK, Shinji->Yui OK |
| L10 | Yui | 10.70.4.145 | Mari | 10.70.4.146 | Yui->Mari OK, Mari->Yui OK |
| L11 | Fuyutsuki | 10.70.4.149 | Toji | 10.70.4.150 | Fuyutsuki->Toji OK, Toji->Fuyutsuki OK |
| L12 | Fuyutsuki | 10.70.4.153 | Maya | 10.70.4.154 | Fuyutsuki->Maya OK, Maya->Fuyutsuki OK |
| L13 | Hikari | 10.70.4.157 | Kaworu | 10.70.4.158 | Hikari->Kaworu OK, Kaworu->Hikari OK |
| L14 | Asuka | 10.70.4.161 | Kensuke | 10.70.4.162 | Asuka->Kensuke OK, Kensuke->Asuka OK |
| L15 | Asuka | 10.70.4.165 | Ritsuko | 10.70.4.166 | Asuka->Ritsuko OK, Ritsuko->Asuka OK |
| L16 | Shigeru | 10.70.4.169 | Makoto | 10.70.4.170 | Shigeru->Makoto OK, Makoto->Shigeru OK |

Total: 16/16 link OK dua arah
