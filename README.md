# Mandor

Mandor adalah platform untuk merilis aplikasi ke server Linux yang dikelola sendiri. Tujuannya agar tim bisa melihat **versi mana yang sedang melayani pengguna**, menemukan penyebab rilis gagal, dan kembali ke versi yang sehat.

> **Status proyek** — Perencanaan dan desain sudah selesai. Implementasi belum dimulai. Repositori ini berisi dokumentasi. Belum ada paket instalasi atau perintah Mandor yang bisa dijalankan.

[Contoh rilis](#contoh-rilis-aplikasi) · [Cara kerja](#cara-kerja-mandor) · [Tahapan pengembangan](#tahapan-pengembangan) · [Panduan membaca repositori](#panduan-membaca-repositori)

## Masalah yang ingin diselesaikan

Tim baru saja memperbarui aplikasi persetujuan pembelian. Versi baru sudah berjalan di server, tetapi pengguna masih melihat versi lama. Apakah aplikasi baru gagal terhubung ke database? Atau apakah server yang mengatur lalu lintas (*Gateway*) masih mengarahkan pengguna ke versi lama?

Mandor dirancang untuk memperlihatkan tiga hal dalam satu riwayat rilis.

| Pertanyaan | Bukti yang bisa diperiksa |
| --- | --- |
| Apakah aplikasi sudah berjalan? | `Running` berarti proses aplikasi berjalan di server. |
| Apakah aplikasi siap melayani permintaan? | `Ready` berarti aplikasi sudah lolos pemeriksaan kesiapan tiga kali berturut-turut. |
| Versi mana yang menerima trafik? | Gateway melaporkan rute yang aktif dan salinan aplikasi yang bisa dijangkau dari jalur pengguna. |

## Untuk siapa Mandor dirancang?

Mandor dirancang sebagai alternatif Dokploy bagi tim yang ingin mengelola rilis melalui dasbor web atau terminal tanpa harus mengoperasikan Docker Swarm atau Kubernetes. Satu instalasi melayani satu organisasi dengan satu atau beberapa server Linux privat, misalnya mesin virtual di Proxmox atau cloud.

Fokus awalnya adalah aplikasi HTTP seperti API dan layanan web yang dapat diganti atau dijalankan di beberapa server tanpa bergantung pada data di disk lokal. Tim tetap mengelola database, antrean data, dan penyimpanan berkas secara terpisah.

## Contoh rilis aplikasi

Misalnya, tim ingin memperbarui layanan persetujuan pembelian (`approval-api`) di lingkungan uji (`staging`) proyek `erp`. Dua salinan aplikasi sedang melayani pengguna. Tim ingin menggantinya satu per satu.

1. **Tinjau perubahan.** Pengembang memilih versi `1.8.0` di dasbor Mandor Console atau lewat berkas `mandor.yaml`. Mandor menunjukkan perubahan konfigurasi, kebutuhan server, dan identitas tetap paket aplikasi (*digest*).
2. **Mulai satu salinan baru.** Mandor memeriksa izin dan kapasitas server. Kedua salinan lama tetap melayani pengguna selama salinan baru disiapkan.
3. **Periksa kesiapan.** Aplikasi harus menjawab `HTTP 200` pada `/ready` tiga kali berturut-turut. Gateway juga memeriksa apakah aplikasi bisa dijangkau melalui jaringan privat.
4. **Alihkan trafik secara bertahap.** Gateway mulai mengirim permintaan baru ke salinan yang sudah siap. Mandor menunggu konfirmasi rute dan memberi waktu bagi koneksi lama untuk selesai sebelum mengganti salinan berikutnya.
5. **Pastikan rilis berhasil.** Mandor menandai rilis sebagai `Succeeded` setelah kedua salinan baru siap, rute lama sudah tidak aktif, dan layanan stabil selama 60 detik pengamatan akhir.

### Bagaimana jika salinan kedua gagal?

Jika pemeriksaan `/ready` pada salinan kedua terus mengembalikan `HTTP 500`, Gateway tidak mengirim trafik ke salinan itu. Untuk sementara, satu salinan versi baru dan satu salinan versi lama bisa sama-sama melayani pengguna. Riwayat rilis memperlihatkan versi masing-masing dan tahap yang gagal.

Mandor dapat memulai pemulihan otomatis (*rollback*) jika revisi sebelumnya terbukti sehat, masih tersedia, dan kompatibel. Jika pemulihan tidak aman, Mandor mempertahankan salinan yang masih sehat dan menampilkan `NeedsIntervention` agar operator dapat bertindak.

**Rollback aplikasi tidak membatalkan migrasi database.** Perubahan skema yang tidak kompatibel memerlukan prosedur pemulihan tersendiri.

### Bagaimana jika versi baru siap masuk produksi?

Tim menggunakan paket yang sama persis dengan yang lolos pengujian di `staging`. Mandor memeriksa *digest* paket itu, lalu memakai domain, konfigurasi, dan kredensial khusus produksi. Dengan begitu, aplikasi yang sudah diuji tidak perlu dibangun ulang.

Pada tahap produksi v1, orang yang mengusulkan rilis memerlukan persetujuan dari pemeriksa lain. Jika paket, tujuan, atau versi kredensial berubah, tim harus meminta persetujuan baru.

### Contoh dari terminal

Contoh ini menunjukkan rancangan Mandor CLI untuk layanan yang sudah terdaftar. [Contoh lengkap `mandor.yaml`](docs/prd.md#24-manifest-layanan-dan-validasi) memuat paket aplikasi, jumlah salinan, batas sumber daya, domain, dan pemeriksaan kesiapan.

```bash
# Tinjau dampak perubahan tanpa memulai rilis
mandor deploy -f mandor.yaml --dry-run

# Terapkan hasil tinjauan yang masih berlaku dan tunggu hasilnya
mandor deploy --preview-id ID_PREVIEW --wait

# Periksa versi yang aktif dan lihat 100 baris log terakhir
mandor status approval-api --project erp --env staging
mandor logs approval-api --project erp --env staging --tail 100
```

`ID_PREVIEW` mewakili ID yang diberikan oleh perintah pertama. Mandor Console dan Mandor CLI menggunakan API yang sama sehingga izin dan aturan rilis berlaku di kedua antarmuka.

## Cara kerja Mandor

Mandor memisahkan jalur pengelolaan rilis dari jalur permintaan pengguna. **Worker** adalah server Linux tempat aplikasi dijalankan.

```mermaid
flowchart TD
    Team["Tim melalui Console atau CLI"] -->|Permintaan rilis| Manager["Mandor Manager"]
    Manager -->|Instruksi rilis| Agent["Mandor Agent di Worker"]
    Agent -->|Melalui Kiri Runtime| App["Aplikasi di Worker"]
    Manager -->|Konfigurasi rute| Gateway["Mandor Gateway"]
    User["Pengguna aplikasi"] -->|HTTPS| Gateway
    Gateway -->|Jaringan privat| App
```

Permintaan pengguna langsung melewati Gateway menuju aplikasi. Jika Manager sementara tidak tersedia, Gateway dapat terus memakai rute terakhir selama konfigurasi dan sertifikatnya masih sah serta aplikasi tetap sehat.

### Tujuh komponen utama

| Komponen | Tanggung jawab |
| --- | --- |
| **Mandor Console** | Dasbor web berbasis Angular untuk meninjau perubahan, mengikuti rilis, dan memeriksa gangguan. |
| **Mandor CLI** | Antarmuka terminal untuk menjalankan operasi yang sama dari skrip atau secara interaktif. |
| **Mandor Manager** | Pusat kendali berbasis Rust dan Axum yang memeriksa izin, memilih server, dan menyimpan riwayat di PostgreSQL. |
| **Mandor Agent** | Mengelola aplikasi melalui Kiri Runtime, memeriksa kesiapan, dan mencatat pekerjaan lokal di SQLite. |
| **Mandor Gateway** | Menerima koneksi HTTPS dan memakai Pingora untuk meneruskan permintaan ke aplikasi yang sehat. |
| **Mandor Build** | Membuat paket aplikasi dari kode di GitHub pada server terpisah. Direncanakan untuk tahap produksi. |
| **Mandor Core** | Pustaka Rust yang menyatukan aturan validasi, identitas, dan status di seluruh komponen. |

Untuk uji coba internal (*pilot*), tim dapat memakai sistem build yang sudah ada. Hasilnya berupa paket aplikasi berformat **image OCI** yang disimpan di *registry*. Kiri mengambil paket ini untuk menjalankannya di Worker.

## Tahapan pengembangan

| Tahap | Hasil yang ingin dibuktikan |
| --- | --- |
| **M0 · Kompatibilitas** | Kiri dapat memulihkan aplikasi setelah restart, Pingora dapat mengganti sertifikat saat trafik aktif, dan komponen Angular bekerja bersama. |
| **M1 · Demo privat** | Dua Worker terdaftar dan satu aplikasi contoh menunjukkan perbedaan antara `Running` dan `Ready`. |
| **M2 · Rilis HTTPS** | Tim dapat merilis dua salinan aplikasi yang sehat melalui Console maupun CLI dan mengaksesnya lewat HTTPS. |
| **M3 · Pilot internal** | Tim menguji perawatan server, diagnosis gangguan, rollback, dan pemulihan data dari cadangan sebelum mencoba satu layanan ERP berisiko rendah. |
| **M4 · Produksi v1** | Rilis dari GitHub, persetujuan dua orang, pembaruan sertifikat otomatis, dua Gateway, dan pemulihan data diuji bersama. |

### Target keberhasilan pilot

Angka berikut adalah **target pengujian**. Belum ada hasil pengukuran.

| Target | Cara menilainya |
| --- | --- |
| Rilis pertama dalam 15 menit | Hitung sejak Worker siap dan image tersedia hingga respons HTTPS pertama. Waktu propagasi DNS dikecualikan. |
| Satu perubahan meski perintah dikirim 100 kali | Setelah sinkronisasi, jumlah salinan aplikasi tetap sesuai permintaan awal. |
| Pemulihan versi dalam 5 menit | Hitung sejak rollback disetujui hingga semua rute sehat kembali dengan image yang sudah tersedia di server. |
| Trafik tetap berjalan selama 30 menit tanpa Manager | Kirim permintaan terus-menerus dengan rute dan sertifikat yang masih berlaku. |

## Panduan membaca repositori

| Topik | Mulai dari |
| --- | --- |
| Tujuan produk, kebutuhan pengguna, dan batas versi pertama | [Dokumen kebutuhan produk](docs/prd.md) |
| Fitur yang direncanakan dan yang ditunda | [Indeks scope](docs/scope/index.md) |
| Cara setiap fitur dirancang | [Daftar spesifikasi dan keputusan desain](docs/plan/progress.md#daftar-keputusan-desain) |
| Urutan pengerjaan dan dependensi antarfitur | [Rencana pengembangan](docs/plan/development-plan.md) |
| Estimasi waktu dan hasil setiap minggu | [Jadwal pengembangan](docs/plan/timeline.md) |
| Cara setiap kebutuhan akan diuji | [Peta kebutuhan dan skenario penerimaan](docs/plan/traceability.md) |
| Status terbaru dan pekerjaan berikutnya | [Catatan progres](docs/plan/progress.md) |

Langkah pertama yang direncanakan adalah [menguji pemulihan aplikasi pada Worker Linux](docs/specs/mandor-runtime-kiri/0001-pemulihan-linux.md). Pengujian ini akan memeriksa apakah aplikasi kembali berjalan setelah proses, layanan Kiri, atau server dimulai ulang tanpa membuat salinan tambahan.
