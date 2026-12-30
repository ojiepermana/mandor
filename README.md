# Mandor

Mandor dirancang untuk membantu tim merilis aplikasi ke server Linux yang dikelola sendiri. Saat rilis bermasalah, operator bisa melihat **revisi mana yang menjawab pengguna, apa yang gagal, dan langkah pemulihan yang aman** lewat satu tampilan Console atau satu perintah CLI, tanpa SSH.

> **Status proyek** — Repositori ini berisi [PRD v1.2](docs/prd.md), spesifikasi, dan rencana pengembangan. Implementasi belum dimulai. Belum ada paket instalasi, perintah yang bisa dijalankan, atau hasil pengujian produk.

[Contoh insiden](#contoh-insiden) · [Alur rilis](#contoh-rilis-aplikasi) · [Cara kerja](#cara-kerja-mandor) · [Tahapan](#tahapan-pengembangan) · [Target pilot](#target-keberhasilan-pilot) · [Dokumentasi](#panduan-membaca-repositori)

## Untuk siapa Mandor dirancang?

Mandor ditujukan bagi tim yang mencari alternatif Dokploy untuk server Linux privat, misalnya VM di Proxmox atau cloud. Satu instalasi melayani satu organisasi dengan satu atau beberapa server, tanpa Docker Swarm atau Kubernetes.

Versi pertama berfokus pada **layanan HTTP stateless** seperti API dan aplikasi web. Tim mengelola database, antrean, dan penyimpanan berkas secara terpisah. Proses latar mandiri dan pekerjaan sekali jalan berada di luar cakupan v1.

## Contoh insiden

Tim sedang memperbarui layanan persetujuan pembelian (`approval-api`). Kedua revisi menjawab `HTTP 200` pada `/ready`, tetapi sebagian pengguna gagal membuka daftar persetujuan. Bagaimana operator tahu revisi mana yang bermasalah?

Berikut contoh ringkasan dengan **data simulasi** selama lima menit.

| Revisi | Proses | Kesiapan | Rute | Respons pengguna | 5xx aplikasi | Uji baca persetujuan |
| --- | --- | --- | --- | ---: | ---: | --- |
| 17 | Running | Ready | Aktif | 80 | 0 | Lulus |
| 18 | Running | Ready | Aktif | 20 | 8 | Gagal |

Gateway mengonfirmasi rute aktif untuk kedua revisi. Dari 20 respons revisi 18, delapan berakhir dengan kesalahan server. Uji baca yang diwajibkan pemilik aplikasi juga gagal pada revisi itu. Mandor menahan pergantian salinan berikutnya, melindungi revisi 17, dan menunjukkan apakah pemulihan ke revisi tersebut aman.

Gateway mencatat revisi yang dipilih saat permintaan masuk, sekalipun rute berubah sebelum respons selesai. Hitungan pengguna terpisah dari pemeriksaan kesiapan dan transaksi uji. Jika laporan terlambat atau hilang, operator melihat waktu pengamatan terakhir. Angka nol hanya ditampilkan bila laporan lengkap dan masih segar.

## Contoh rilis aplikasi

Misalnya, tim ingin memperbarui layanan persetujuan pembelian (`approval-api`) di lingkungan uji (`staging`) proyek `erp`. Dua salinan aplikasi sedang melayani pengguna. Tim ingin menggantinya satu per satu.

1. **Tinjau perubahan.** Pengembang memilih versi `1.8.0` di dasbor Mandor Console atau lewat berkas `mandor.yaml`. Pratinjau menampilkan perubahan konfigurasi, kebutuhan server, identitas tetap paket aplikasi (*digest*), dan kelayakan pemulihan.
2. **Mulai satu salinan baru.** Mandor memeriksa izin dan kapasitas server. Kedua salinan lama tetap melayani pengguna selama salinan baru disiapkan.
3. **Periksa kesiapan.** Aplikasi harus menjawab `HTTP 200` pada `/ready` tiga kali berturut-turut. Gateway juga memeriksa apakah aplikasi bisa dijangkau melalui jaringan privat.
4. **Alihkan trafik secara bertahap.** Gateway mulai mengirim permintaan baru ke salinan yang sudah siap. Mandor menunggu konfirmasi rute, mengamati tiap salinan selama 30 detik, dan memberi waktu bagi koneksi lama untuk selesai. Uji baca bisnis wajib untuk pilot.
5. **Pastikan rilis berhasil.** Mandor menandai rilis sebagai `Succeeded` setelah kedua salinan baru siap, rute lama sudah tidak aktif, semua pemeriksaan wajib lulus, dan layanan stabil selama 60 detik pengamatan akhir. Layanan yang sepi bisa lulus tanpa menunggu pengguna pertama.

### Bagaimana jika salinan kedua gagal?

Jika pemeriksaan `/ready` pada salinan kedua terus mengembalikan `HTTP 500`, Gateway tidak mengirim trafik ke salinan itu. Untuk sementara, satu salinan versi baru dan satu salinan versi lama bisa sama-sama melayani pengguna. Riwayat rilis memperlihatkan versi masing-masing dan tahap yang gagal.

Sejak pratinjau, Mandor menampilkan sasaran pemulihan (*rollback*) dan alasannya. Manager memeriksa ulang izin, ketersediaan paket, kapasitas, versi kredensial, serta bukti kompatibilitas skema dari pemilik aplikasi sebelum bertindak.

| Status pemulihan | Arti bagi operator |
| --- | --- |
| Otomatis (`automatic`) | Semua syarat terpenuhi dan kebijakan mengizinkan pemulihan otomatis. |
| Manual (`manual`) | Ikuti prosedur pemilik aplikasi, misalnya saat kompatibilitas skema belum terbukti. |
| Terblokir (`blocked`) | Sasaran belum ada atau tidak bisa dipakai, misalnya pada rilis pertama atau saat kredensial lama sudah dicabut. |

Jika pemulihan gagal, Mandor mempertahankan salinan yang masih sehat dan menampilkan `NeedsIntervention`. Pemulihan satu layanan harus mempertahankan perubahan layanan lain yang berbagi Gateway.

**Rollback aplikasi tidak membatalkan migrasi database.** Perubahan skema yang tidak kompatibel memerlukan prosedur pemulihan tersendiri.

### Bagaimana jika versi baru siap masuk produksi?

Tim menggunakan paket yang sama persis dengan yang lolos pengujian di `staging`. Mandor memeriksa *digest* paket itu, lalu memakai domain, konfigurasi, dan kredensial khusus produksi. Dengan begitu, aplikasi yang sudah diuji tidak perlu dibangun ulang.

Pada tahap produksi v1, orang yang mengusulkan rilis memerlukan persetujuan dari pemeriksa lain. Perubahan paket, tujuan, sumber Git, versi kredensial, bukti kompatibilitas, atau versi uji bisnis memerlukan persetujuan baru.

### Contoh dari terminal

Contoh ini menunjukkan rancangan Mandor CLI untuk layanan yang sudah terdaftar. [Contoh lengkap `mandor.yaml`](docs/prd.md#24-manifest-layanan-dan-validasi) memuat paket aplikasi, jumlah salinan, batas sumber daya, domain, dan pemeriksaan kesiapan.

```bash
# Periksa prasyarat lokal tanpa mengubah instalasi
mandor doctor

# Tambahkan pemeriksaan Manager sesuai izin
mandor doctor --online

# Tinjau dampak perubahan tanpa memulai rilis
mandor deploy -f mandor.yaml --dry-run

# Terapkan hasil tinjauan yang masih berlaku dan tunggu hasilnya
mandor deploy --preview-id ID_PREVIEW --wait

# Lihat trafik per revisi, diagnosis, dan pilihan pemulihan
mandor status approval-api --project erp --env staging

# Lihat 100 baris log terakhir
mandor logs approval-api --project erp --env staging --tail 100
```

Ganti `ID_PREVIEW` dengan ID dari `--dry-run`. Pratinjau berlaku lima menit dan mengikat rilis ke *digest* yang sudah ditinjau, meski tag berubah. Mandor Console dan Mandor CLI menggunakan API yang sama sehingga izin dan aturan rilis berlaku di kedua antarmuka.

## Cara kerja Mandor

Mandor memisahkan jalur pengelolaan rilis dari jalur permintaan pengguna. **Worker** adalah server Linux tempat aplikasi dijalankan.

```mermaid
flowchart TD
    Team["Tim melalui Console atau CLI"] -->|Permintaan rilis| Manager["Mandor Manager"]
    Manager -->|Instruksi rilis| Agent["Mandor Agent di Worker"]
    Agent -->|Melalui Kiri Runtime| App["Aplikasi di Worker"]
    Manager -->|Konfigurasi rute| Gateway["Mandor Gateway"]
    Gateway -->|Rute aktif dan respons per revisi| Manager
    Agent -->|Status proses dan kesiapan| Manager
    User["Pengguna aplikasi"] -->|HTTPS| Gateway
    Gateway -->|Jaringan privat| App
```

Permintaan pengguna langsung melewati Gateway menuju aplikasi. Jika Manager sementara tidak tersedia, Gateway dapat terus memakai rute terakhir selama konfigurasi dan sertifikatnya masih sah serta aplikasi tetap sehat.

### Tujuh komponen utama

| Komponen | Tanggung jawab |
| --- | --- |
| **Mandor Console** | Dasbor web berbasis Angular untuk meninjau perubahan, mengikuti rilis, dan memeriksa gangguan. |
| **Mandor CLI** | Antarmuka terminal untuk menjalankan operasi yang sama dari skrip atau secara interaktif. |
| **Mandor Manager** | Pusat kendali berbasis Rust dan Axum yang memeriksa izin, memilih server, menyusun diagnosis dari bukti, dan menyimpan riwayat di PostgreSQL. |
| **Mandor Agent** | Mengelola aplikasi melalui Kiri Runtime, memeriksa kesiapan, dan mencatat pekerjaan lokal di SQLite. |
| **Mandor Gateway** | Menerima koneksi HTTPS dan memakai Pingora untuk meneruskan permintaan ke aplikasi yang sehat serta menghitung respons per revisi. |
| **Mandor Build** | Membuat paket aplikasi dari kode di GitHub pada server terpisah. Direncanakan untuk tahap produksi. |
| **Mandor Core** | Pustaka Rust yang menyatukan aturan validasi, identitas, dan status di seluruh komponen. |

Untuk uji coba internal (*pilot*), tim dapat memakai sistem build yang sudah ada. Hasilnya berupa paket aplikasi berformat **image OCI** yang disimpan di *registry*. Kiri mengambil paket ini untuk menjalankannya di Worker.

## Tahapan pengembangan

[Jadwal realistis](docs/plan/timeline.md#kapan-hasil-tersedia) memperkirakan **465 hari kerja efektif** untuk satu pengembang dibantu Codex, dengan empat hari efektif per minggu. Minggu dihitung sejak pekerjaan dimulai. Tanggal mulai belum ditetapkan.

| Tahap | Target selesai | Hasil yang ingin dibuktikan |
| --- | ---: | --- |
| M0 · Pengukuran awal dan kompatibilitas | Minggu 6 | Ukur proses diagnosis saat ini bersama operator independen di lab sintetis dan uji Kiri, Pingora, Angular serta SDK. |
| M0b · Prototipe diagnosis | Minggu 7 | Operator mengenali revisi bermasalah dan memilih tindakan aman di lab dengan satu Gateway dan dua Worker. |
| M1 · Demo privat | Minggu 29 | Daftarkan dua Worker, periksa instalasi dengan `doctor`, dan bedakan `Running` dari `Ready`. |
| M2 · Rilis HTTPS | Minggu 56 | Rilis dua salinan melalui Console dan CLI. Cocokkan trafik per revisi, hasil uji bisnis, dan pilihan pemulihan. |
| M3 · Pilot internal | Minggu 91 | Lengkapi Website dan Docs. Uji pemulihan, 26 skenario dan 10 indikator. Validasi sampel nyata dan izin pemilik sebelum mengalihkan satu API ERP berisiko rendah. |
| M4 · Keputusan produksi v1 | Minggu 117 | Uji 30 skenario, 10 indikator, kinerja, stabilitas 24 jam, pemulihan data, dan migrasi balik pada satu kandidat. |

### Target keberhasilan pilot

**Diagnosis 10× lebih cepat** adalah target yang akan diuji bersama operator independen. Pada pasangan insiden yang setara, median waktu diagnosis yang benar harus paling lama sepersepuluh median cara kerja saat ini, dengan tingkat keberhasilan setidaknya sama. Prototipe M0b menguji kelayakan awal. Pengukuran lengkap dilakukan pada M3 dan diulang pada M4.

| Indikator | Target |
| --- | --- |
| Waktu diagnosis benar | Median ≤ 1/10 waktu pembanding, dari gejala sampai operator menjelaskan revisi, bukti, dan langkah aman. |
| Identifikasi revisi | ≤ 10 detik untuk menyebut semua revisi yang menjawab pengguna saat ada trafik dan data segar. |
| Diagnosis mandiri | ≥ 95% dari seluruh percobaan, termasuk yang melewati batas waktu, dijawab benar tanpa SSH atau bantuan. |
| Alasan kegagalan | 100% rilis gagal menunjukkan kode, tahap, waktu bukti, dan langkah aman. |
| Kelayakan pemulihan | 100% pratinjau berhasil dan rilis yang diterima memuat status pemulihan, alasan, dan sasaran bila tersedia. |
| Tindakan berbahaya | Nol pilihan yang melanggar prosedur aman, termasuk yang ditolak sistem. |
| Rilis pertama | ≤ 15 menit dari Worker siap dan image tersedia hingga respons HTTPS pertama, di luar propagasi DNS. |
| Konsistensi | Mengirim perintah yang sama 100 kali menghasilkan satu perubahan tanpa salinan tambahan permanen. |
| Pemulihan versi | ≤ 5 menit dari persetujuan rollback hingga semua rute sehat kembali dengan image lokal. |
| Kontinuitas | Trafik berjalan 30 menit tanpa Manager selama rute dan sertifikat masih sah. |

Waktu instalasi dari VM kosong sampai HTTPS pertama diukur terpisah, termasuk waktu tunggu DNS. [Protokol pengujian](docs/plan/traceability.md#sepuluh-kpi-per-kandidat) menjelaskan bukti untuk setiap indikator.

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

Untuk [baseline diagnosis](docs/specs/_root/0011-baseline-diagnosis.md), gunakan lab lokal terisolasi dengan `approval-api` sintetis, PostgreSQL dummy dan generator trafik sintetis tanpa akses produksi. B01 dapat dimulai tanpa data ERP atau kehadiran operator. Sesi QA AI terpisah dari pembuat meninjau kesetaraan dan membekukan paket B02 khusus eksplorasi M0 dan M0b. Setelah B03, QA AI menilai hasil privat sesuai rubrik beku. Sebelum setiap T29 di M3 dan M4, QA manusia independen wajib mengesahkan protokol dan pasangan baru. Pengesahan AI eksploratif tidak berlaku untuk penerimaan atau klaim 10×. B03 memerlukan minimal satu operator manusia independen yang menjalankan proses saat ini sebelum melihat prototipe. Setelah baseline dan ketiga uji kompatibilitas lulus, tim dapat [menguji prototipe diagnosis di lab](docs/specs/_root/0012-prototipe-diagnosis.md).
