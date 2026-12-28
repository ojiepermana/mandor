# Rotasi sertifikat dua domain · M0 · SCP-0002

Tim Jaringan dapat mengulang [percobaan Gateway](../../../../tests/contract/gateway/README.md) dengan Pingora 0.9.1 dan OpenSSL 3.0.22. Kombinasi ini layak dipakai untuk integrasi berikutnya pada profil yang diuji. Hasil berlaku untuk lab sintetis Kiri Linux arm64 yang disetujui sebagai pengganti VM Proxmox. Tidak ada konfigurasi produksi yang diubah.

## Hasil untuk operator

- AC-1. Sesudah rotasi, koneksi baru ke A menerima sertifikat baru. Koneksi lama A dan B tetap terhubung. Sidik sertifikat B tidak berubah. [Uji independen](test-report.md) mencatat 15.000 respons per domain selama lima menit.
- AC-2. Gateway menolak nama asing, pasangan kunci yang salah, sertifikat kedaluwarsa dan kandidat tidak sah lainnya. [Klien memeriksa](../../../../tests/contract/gateway/client.py) identitas backend dan sidik sertifikat bersama.
- AC-3. Sesudah 12 penghentian proses, [hasil klien dan ACK](test-evidence.jsonl) cocok dengan pasangan yang ditunjuk penanda. Tanpa penanda atau saat snapshot rusak, Gateway tidak mulai melayani.

## Keputusan dan batas

Pertahankan satu penanda persisten untuk rute dan sertifikat. Saat pemulihan, periksa checksum snapshot, identitas backend dan sertifikat kedua nama. Kirim ulang pasangan yang sama untuk mengonfirmasi ACK. Jika bukti tidak cocok, tahan trafik terkait. Untuk mengulang lab dari awal, jalankan perintah full dengan volume baru. Container dibuang saat selesai. Tidak ada migrasi data produk.

Uji mencakup HTTP/1.1, TLS 1.2 dan 1.3 tanpa pemakaian ulang sesi TLS, satu grup dan satu CA lab. SIGKILL menguji kematian proses secara terpisah dari rotasi normal. Mati listrik, reboot, laju seragam tiap detik dan kapasitas produksi belum dibuktikan. Ulangi T10 dengan distribusi Manager di M2. Hasil ini tidak membuka M0b sendiri.

## Riwayat perubahan

| Commit | Hasil |
| --- | --- |
| 4a6ea84 | [Lab dan verifikasi awal](development-report.md) |
| ee4c54d | [Perbaikan antrean socket dan cakupan TLS](bugs/BUG-001.md) |
| e3be3d3 | [Persetujuan tinjauan independen](review-report.md) |
| 90445f6 | [Pengulangan dari arsip bersih](test-report.md) |

Leader mengoordinasikan sesi anak dua arah untuk pengembangan, tinjauan dan tes. Desain yang telah dicentang dipertahankan. Publikasi langsung ke main mengikuti instruksi pemilik tanpa PR.
