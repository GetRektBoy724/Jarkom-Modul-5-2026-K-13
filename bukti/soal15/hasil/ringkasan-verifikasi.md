# Ringkasan validasi soal 15
# waktu: 2026-11-28 23:44:23

| Uji | Hasil |
|---|---|
| rule hashlimit INPUT echo-request >5/s DROP | OK |
| banjir 50 ping: sebagian hilang + counter DROP naik | OK |
| ping normal (1 pkt/5s) dijawab semua | OK |
| ping keluar T3C tak terbatas (10/10) | OK |
