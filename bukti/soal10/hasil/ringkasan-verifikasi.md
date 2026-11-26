# Ringkasan validasi soal 10
# waktu: 2026-11-26 20:01:46

- Unit-01 -> 8.8.8.8 (syarat soal): OK
- Spy -> 8.8.8.8 (tidak terdampak): OK
- Unit-01 -> Lilith (antar-LAN): OK
- Gendo MASQUERADE + counter naik (NAT di sini): OK
- Misato tanpa rule NAT (bukan lokasi NAT): OK

## Jawaban konsep soal
- Di router mana alamat sumber diterjemahkan: **Gendo**
  (satu-satunya router dengan rule MASQUERADE; counter nft naik
  setiap kali node internal mengirim ke internet).
- Kenapa Cage terdampak tapi Intel tidak: lihat diagnose.txt —
  break_nat.sh mengganggu jalur/forwarding/NAT pada sisi yang
  menaungi Cage (Misato-Gendo chain), sedangkan jalur Spy
  (Kaji->Gendo) tidak tersentuh sabotase.
