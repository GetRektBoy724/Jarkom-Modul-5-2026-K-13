# Ringkasan validasi soal 5
# waktu: 2026-11-25 13:30:21

- policy-input-drop: OK
- policy-forward-drop: OK
- established-input: OK
- established-forward: OK
- loopback: OK
- dhcp-nat1: OK
- internal-ke-gendo: OK
- internal-ke-internet: OK
- antar-lan: OK
- nat-masquerade: OK
- loopback + lease eth0: OK
- INPUT eth0 hanya menerima DHCP dari NAT1: OK
- regresi soal 2-4 (antar-LAN, internet, NAT): OK
