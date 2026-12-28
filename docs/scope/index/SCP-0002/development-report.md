# Pengembangan SCP-0002

Desain pada [scope](../../mandor-gateway/scope.md#scp-0002) sudah diterima untuk eksperimen. Implementasi mandiri di [tests/contract/gateway](../../../../tests/contract/gateway) memakai panduan logika develop. Sesi dua arah Codex dev02 di bawah Leader Astra mengerjakan lab. Metadata host mengonfirmasi gpt-6.3-astra high. Basis 8856c94. Tidak ada perubahan layanan produksi.

## B01

Verifikasi Leader pada 28 Desember 2026 pukul 11.30.46 UTC dengan `LAB_NAME=mandor-scp0002-verify ./lab.sh b01` keluar 0. Linux 6.18.58 aarch64, rustc 1.100.1, Pingora 0.9.1 dengan fitur proxy dan openssl, OpenSSL 3.0.22. SHA256 biner `eddba261890b09d279130315d9bf2054f165af288924b6477d037fcfe92c4f4f`.

| SAN | Backend | HTTP, TLS 1.2, TLS 1.3 | SHA256 sertifikat dari CA lab |
| --- | --- | --- | --- |
| a.test | a.test/v1 | 200, 200, 200 | cd9fa37d7e929b94e8439dee4c60a2e8697b51db3719c91569b6bf6335401259 |
| b.test | b.test/v1 | 200, 200, 200 | 42cb0867c853099e7fe97e79b80d8e1c7892cd54097bbac9f79fc39f3b2357f9 |

Setiap putaran membuat CA dan sertifikat sementara baru. Bandingkan sidik sebelum dan sesudah aktivasi dalam putaran yang sama.

## B02 sampai B05 pada 4a6ea84

Basis diperbarui secara fast forward ke 9cfbfa0 setelah percobaan web diterbitkan. Tidak ada perubahan sumber Gateway dari pembaruan itu. Docker Buildx menjalankan pemeriksaan format, Clippy dengan peringatan sebagai kesalahan, build dan satu tes unit. Build Linux berhasil setelah menyediakan CMake di image build.

`LAB_NAME=mandor-scp0002-dev ./lab.sh full` keluar 0. Leader memantau log Docker secara langsung, membandingkan dengan 20 peristiwa pada revisi awal dan memeriksa ulang jumlah serta pasangan hasil. Pengulangan `LAB_NAME=mandor-scp0002-verify ./lab.sh smoke` keluar 0 setelah pembaruan basis.

| Kriteria | Hasil verifikasi runtime |
| --- | --- |
| AC-1 | 15.000 respons per nama selama 300,0411 detik. Masing-masing socket lama bertahan untuk 300 permintaan. Setiap nama menerima 13.500 handshake baru dan 1.200 permintaan HTTP. Dua permintaan A beririsan dengan aktivasi. Keduanya menunjukkan pasangan lengkap. |
| AC-2 | SNI asing dan kosong gagal pada kedua versi TLS. Host ganda, cacat dan kosong menghasilkan 400. Host yang berbeda dengan SNI menghasilkan 421. Seluruh kandidat tidak sah ditolak dan pasangan aktif tetap berlaku. |
| AC-3 | Enam titik penghentian untuk masing-masing dari dua urutan pengiriman menghasilkan dua pemulihan v1 dan sepuluh v2. B mempertahankan v1. Semua ACK ulang cocok dengan penanda dan klien. Snapshot rusak atau penanda hilang mencegah Gateway mulai. |

Jadwal beban 100 permintaan per detik menghasilkan rata-rata 99,986 per detik. Keterlambatan awal permintaan maksimum 2.968,68 ms membatasi interpretasi laju tiap detik. Angka ini bukan pengukuran kapasitas produksi.

## Verifikasi ulang setelah BUG-001

Sesi fix02 (gpt-6.3-astra high, dikonfirmasi Codex) memisahkan pekerja untuk tiap koneksi lama. Build, smoke dan full keluar 0. Leader membandingkan keluaran Docker dengan [bukti akhir](../../../../tests/contract/gateway/evidence.jsonl). Dari 30.000 permintaan dalam 300,0447 detik, masing-masing nama mempertahankan 300 respons melalui satu socket dan menerima 13.500 handshake baru. Tiga permintaan baru A beririsan dengan perubahan. Jeda penjadwalan maksimum 136,16 ms.

Untuk setiap nama, 1.200 handshake TLS 1.2 dan 1.499 TLS 1.3 selesai sebelum perubahan. Sebanyak 4.799 dan 5.999 lainnya dimulai setelah ACK. Semua kelompok terisi tanpa mengandalkan sampel saat aktivasi. Hasil penolakan, dua belas pemulihan dan dua kegagalan startup sesuai dengan putaran awal.
