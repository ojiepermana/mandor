# SCP-0002 · Rotasi TLS dua nama di lab M0

[Spesifikasi dan AC](../../../docs/specs/mandor-gateway/0001-rotasi-dua-domain.md) · [Scope Gateway](../../../docs/scope/mandor-gateway/scope.md#scp-0002) · [Bukti satu putaran penuh](evidence.jsonl)

Percobaan ini menjalankan Pingora dengan OpenSSL di container Linux Kiri. Persetujuan lab lokal menggantikan VM Proxmox untuk percobaan M0 ini. Hasilnya hanya berlaku untuk profil di baris pertama bukti.

## Hasil 28 Desember 2026

Putaran 11.41.57 sampai 11.47.03 UTC memakai Linux aarch64 6.18.58, Pingora 0.9.1 dan OpenSSL 3.0.22. Klien memeriksa 15.000 respons per nama. Tiap nama mencakup 300 respons pada socket lama, 1.200 HTTP baru, 6.000 TLS 1.2 baru dan 7.500 TLS 1.3 baru. Semua cocok, termasuk tiga permintaan A yang beririsan dengan aktivasi. B mempertahankan sidik sertifikat awal. Seluruh kasus penolakan dan 12 pemulihan sesuai tabel di bawah.

Jadwal 100 permintaan per detik menghasilkan 30.000 respons dalam 300,0447 detik, setara 99,99 per detik. Keterlambatan mulai maksimum mencapai 136,16 ms. Bukti ini tidak menjamin laju aktual seragam pada setiap detik. Hasil mendukung percobaan kompatibilitas M0 pada profil ini. Pengukuran NFR tetap terpisah.

## Cara mengulang

Dari akar repositori, siapkan Docker dengan Buildx dan akses ke registry, Debian, Rust dan crates.io untuk build. Jalankan di mesin lab yang dapat mempertahankan 100 permintaan per detik.

```sh
cd tests/contract/gateway
./lab.sh build
./lab.sh b01
./lab.sh smoke
./lab.sh full > /tmp/scp0002-full.jsonl
```

Build memakai image Rust yang dikunci dengan digest dan dependensi di [Cargo.lock](Cargo.lock). Tahap ini menjalankan `cargo fmt --check`, Clippy dengan `-D warnings`, build dan uji unit. OpenSSL berasal dari sistem di image. Perintah `b01` berhenti setelah memeriksa dua domain. `smoke` menguji seluruh alur dengan beban lima detik. Hanya `full` menjalankan beban lima menit. Setiap perintah harus keluar dengan kode 0. Berkas hasil yang terpotong tidak membuktikan kelulusan. Bila nama container sudah dipakai, pilih nama unik melalui `LAB_NAME`.

Setiap putaran memakai `--network none`, tanpa publikasi port atau mount direktori host. Sistem berkas image hanya dapat dibaca. Volume anonim di `/state` menyimpan snapshot dan penanda selama proses Gateway dihentikan. Docker menghapus volume bersama container saat perintah selesai. CA lab menerbitkan sertifikat daun secara langsung. Kunci sekali pakai berada di tmpfs `/tmp/vault` dengan mode direktori 0700. Proses penyiapan dan Gateway berbagi identitas pemilik kunci. Klien dan kedua backend berjalan sebagai UID 65534 tanpa akses ke direktori tersebut. Pengulangan menghasilkan sidik sertifikat baru.

## Cara membaca bukti

[Pengendali](run.py) menyiapkan data sintetis dan bertindak sebagai Manager serta penerima ACK. [Klien](client.py) membuka socket sendiri dan memeriksa nama, rantai, sidik SHA256 sertifikat publik, status dan identitas dari dua backend HTTP. [Gateway](src/main.rs) menerima kedua SNI di satu listener TLS pada loopback port 8443. Port 8080 melayani HTTP. Backend A mendengarkan di 9101 dan B di 9102. Rute mengubah path ke revisi yang dipilih, sehingga respons membedakan domain serta revisi walaupun port tetap sama.

| Langkah | Pemeriksaan |
| --- | --- |
| B01 · AC-1 | Setiap nama memberi HTTP 200 melalui HTTP, TLS 1.2 dan TLS 1.3. Identitas awal adalah `a.test/v1` dan `b.test/v1`. |
| B02 · AC-1 | Klien menjadwalkan satu permintaan tiap 10 ms bergantian A dan B. Dua socket TLS lama dipakai sekali per detik tanpa mekanisme sambung ulang. Permintaan lainnya memakai koneksi baru. Setelah pemanasan sekitar 60 detik, A berubah ke v2. Percobaan kunci salah dan sertifikat kedaluwarsa menyusul sekitar detik 120 dan 180. |
| B03 · AC-2 | Handshake tanpa SNI atau dengan SNI asing gagal. Host ganda, cacat atau hilang mendapat 400, Host berbeda dari SNI mendapat 421, nama HTTP dan path asing mendapat 404. Kunci salah, masa berlaku habis, SAN keliru, CA asing, checksum keliru, pasangan tidak cocok dan versi usang ditolak. |
| B04 · AC-2, AC-3 | Untuk dua urutan kedatangan, kirim SIGKILL sebelum dan sesudah penulisan penanda, pertukaran referensi memori dan ACK. Setiap kasus dimulai dari v1. Setelah menerima satu bagian saja, Gateway tetap harus melayani v1. |
| B05 · AC-3 | Cocokkan penanda dengan hasil klien, keadaan aktif dan ACK setelah pengiriman ulang identik. Gateway harus gagal memulai layanan ketika isi snapshot berubah atau penanda hilang. |

Pengukuran B02 memakai jam monoton. `counts` menghitung respons yang cocok menurut domain, revisi dan jenis koneksi. `held` menandai socket lama. Tiap socket lama memiliki satu pekerja dan klien memastikan waktu permintaannya tidak bertumpang tindih. `fresh_tls` menghitung koneksi TLS baru yang selesai sebelum pengiriman atau mulai setelah ACK. Setiap domain wajib memiliki sampel TLS 1.2 dan 1.3 pada kedua periode. `max_lag_ms` adalah selisih terburuk dari waktu mulai yang dijadwalkan. `crossing` menghitung permintaan A baru yang beririsan dengan jendela pengiriman sampai ACK. Pada jendela itu hanya pasangan v1 atau v2 yang lengkap diterima. Setiap permintaan A baru yang mulai sesudah ACK wajib memakai v2. Semua permintaan B dan kedua socket lama mempertahankan v1. Waktu tunggu, kegagalan socket atau respons yang keliru menggagalkan putaran.

## Matriks pemulihan T10

[Pengelola aktivasi](src/state.rs) memeriksa pasangan lengkap dan menyimpan snapshot menurut checksum. Kunci tulis melindungi pemeriksaan versi dasar, penggantian penanda secara atomik dan pertukaran referensi memori. Penanda disinkronkan ke sistem berkas sebelum referensi berpindah. ACK membaca kembali keadaan aktif. Saat restart hanya pasangan yang ditunjuk penanda boleh dilayani.

| Titik SIGKILL | Pasangan A setelah restart | B | ACK terkirim sebelum mati |
| --- | --- | --- | --- |
| `before_marker` | v1 dan a1 | v1 dan b1 | Tidak |
| `after_marker` | v2 dan a2 | v1 dan b1 | Tidak |
| `before_swap` | v2 dan a2 | v1 dan b1 | Tidak |
| `after_swap` | v2 dan a2 | v1 dan b1 | Tidak |
| `before_ack` | v2 dan a2 | v1 dan b1 | Tidak |
| `after_ack` | v2 dan a2 | v1 dan b1 | Ya |

Dua urutan kedatangan memakai ekspektasi yang sama. Baris B04 mencatat ACK hasil sinkronisasi di `recovered` sesudah pemeriksaan penanda dan klien. `clients` merangkum sampel TLS 1.3. Klien juga memeriksa HTTP dan TLS 1.2 pada tiap restart. Pengiriman ulang identik harus menghasilkan `replay=true` tanpa aktivasi kedua.

Pengujian ini terbatas pada dua nama, satu grup, epoch 1, HTTP/1.1, handshake baru tanpa resumption dan sertifikat satu tingkat. Proses SIGKILL dipisahkan dari pengukuran kontinuitas. Pengujian tidak mencakup mati listrik, reboot host, distribusi dari Manager sungguhan atau beban NFR. Ulangi T10 pada M2 sebelum memakai hasil untuk keputusan integrasi.
