# Pengujian independen SCP-0002

Sesi test02 memakai gpt-6.2-sol medium sesuai metadata Codex. Tester mengekstrak `git archive e3be3d3 tests/contract/gateway` ke direktori sementara bersih. Isi lab identik dengan ee4c54d yang disetujui. Kiri Linux aarch64 menjalankan container tanpa jaringan eksternal. Nama container ditetapkan melalui `LAB_NAME=mandor-scp0002-test`.

| Perintah dari tests/contract/gateway | Kode keluar | Hasil |
| --- | --- | --- |
| `./lab.sh build` | 0 | Buildx memakai cache untuk format, Clippy, kompilasi dan uji unit. |
| `./lab.sh b01` | 0 | Enam respons 200 dari A dan B. |
| `./lab.sh smoke` | 0 | Lima detik beban, 12 restart, dua penolakan startup. |
| `./lab.sh full` | 0 | 28 Desember 2026 pukul 11.49.58 sampai 11.55.04 UTC. 20 peristiwa diperiksa kembali oleh Leader. |

## Hasil

- AC-1 lulus. 30.000 respons dalam 300,0394 detik, keterlambatan penjadwalan maksimum 42,1 ms. Per nama ada 300 respons pada koneksi lama, 1.200 HTTP dan 13.500 handshake baru. Tiga permintaan A beririsan dengan aktivasi. A baru memakai v2 setelah ACK, B dan kedua socket lama mempertahankan v1.
- AC-2 lulus. Seluruh 16 kasus penolakan dan versi usang memberi hasil yang diharapkan. Tidak ada koneksi putus saat rotasi normal.
- AC-3 lulus. Setelah SIGKILL, dua kasus memulihkan v1 dan sepuluh memulihkan v2. B tetap v1. ACK pengiriman ulang identik dengan penanda dan cocok dengan hasil klien. Snapshot rusak dan penanda hilang masing-masing menggagalkan startup.
- Regresi BUG-001 lulus. Tester menjalankan simulasi Python sementara di container terisolasi. Penundaan respons 1.150 ms tidak menimbulkan pembacaan bersamaan pada 200 permintaan. Masing-masing dari delapan penghilangan kelompok TLS terdeteksi. Pemeriksaan ulang checksum, sidik, jumlah dan ACK di kedua log keluar 0.

SHA256 [log uji independen](test-evidence.jsonl) `748a8c5cb8baa18ed3a6b619efb65ba4f52d06db1c4a137c80fa52d21e0f001e`. [Bukti pengembangan](../../../../tests/contract/gateway/evidence.jsonl) berasal dari putaran terpisah. Tiap putaran memakai CA uji baru.
