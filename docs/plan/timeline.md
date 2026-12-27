# Timeline Mandor

[Urutan dan dependensi](development-plan.md) · [Bukti penerimaan](traceability.md) · [Keputusan](progress.md)

**Estimasi untuk perencanaan.** Persetujuan desain tidak membuktikan kompatibilitas. Semua fase sesudah M0 bergantung pada hasil lab. Satu developer dibantu Codex memiliki lima hari kerja, empat hari efektif terencana dan satu hari untuk koordinasi atau gangguan tiap minggu. Codex tidak menambah kapasitas orang. HO adalah hari kerja efektif satu orang. Tidak ada tanggal mulai yang disepakati, sehingga jadwal memakai minggu relatif tanpa Gantt bertanggal.

## Kapan hasil tersedia

| Tahap | Hasil | HO optimistis | HO realistis | HO konservatif | Rentang minggu realistis | Minggu selesai optimistis / realistis / konservatif |
| --- | --- | --- | --- | --- | --- | --- |
| M0 | Kompatibilitas | 13 | 19 | 31 | 1 sampai 5 | 4 / 5 / 8 |
| M1 | Fondasi dan demo privat | 72 | 89 | 116 | 5 sampai 27 | 22 / 27 / 37 |
| M2 | HTTPS lewat dua klien | 75 | 93 | 127 | 28 sampai 51 | 40 / 51 / 69 |
| M3 | Pilot internal | 99 | 118 | 153 | 51 sampai 80 | 65 / 80 / 107 |
| M4 | Produksi v1 | 81 | 98 | 131 | 80 sampai 105 | 85 / 105 / 140 |
| Total | v1 | 340 | 417 | 558 | 1 sampai 105 | 85 / 105 / 140 |

Demo privat pertama tersedia pada **Minggu 25** setelah 99 HO. M1 selesai setelah dua situs tersedia. Demo HTTPS lewat CLI dan Console ditargetkan **Minggu 51**, pilot **Minggu 80**, dan keputusan produksi **Minggu 105**. Satu minggu bisa memuat akhir fase dan awal fase berikutnya secara berurutan. Angka minggu tiap tahap memakai hasil pembagian HO kumulatif dengan empat yang dibulatkan ke atas.

**Dasar dan syarat.** M0 membutuhkan 19 HO bila lab tersedia. Tambahan M1 dan M2 sebesar 182 HO bergantung pada kompatibilitas. M3 menambah 118 HO bila akses pilot dan pemulihan tersedia. M4 menambah 98 HO bila infrastruktur produksi dan pemeriksa kedua tersedia. Waktu pengadaan, libur, antrean persetujuan di luar jendela, atau penggantian komponen wajib belum diketahui. Jika salah satunya terjadi, geser batas kalender sesuai waktu tunggu yang tidak dapat diisi tugas independen.

## Cara memperkirakan

Setiap tugas memiliki bobot di Build plan. Umumnya satu HO untuk validasi terarah atau dokumentasi, dua untuk integrasi beberapa komponen atau latihan gangguan, tiga untuk regresi P0 atau pengujian yang memerlukan beberapa kondisi gagal dan bukti lintas komponen. Skenario mengubah biaya sesuai ketidakpastian per scope. Penyesuaian ini merupakan asumsi perencanaan, belum didukung riwayat kecepatan tim.

| Risiko | Scope | Optimistis | Konservatif |
| --- | --- | --- | --- |
| rendah | 5, 6, 9, 12, 15, 16, 17, 26, 27, 36, 37, 38, 49 | Kurang 1 HO | Tambah 1 HO |
| sedang | 4, 7, 8, 10, 18, 28, 30, 33, 34, 39, 46, 48 | Kurang 1 HO | Tambah 2 HO |
| tinggi | 1, 2, 3, 11, 13, 14, 19, 20, 21, 22, 23, 24, 25, 29, 31, 32, 35, 40, 41, 42, 43, 44, 45, 47, 50, 51 | Kurang 2 HO | Tambah 4 HO |

Risiko rendah memakai pola yang sudah ditetapkan. Sedang mencakup integrasi beberapa konsumen. Tinggi mencakup eksperimen, konkurensi, sertifikat, recovery atau penerimaan lingkungan nyata. Skenario optimistis menghemat iterasi saat bukti langsung cocok. Skenario konservatif menambah satu putaran koreksi terbatas. Satu hari koordinasi sudah dikeluarkan dari kapasitas. Tidak ada cadangan persentase tambahan.

### Perubahan setelah konfirmasi

Estimasi awal berjumlah 405 HO. Pemeriksaan akhir menambah 6 HO di M3 dan 6 HO di M4. Tambahan ini sudah termasuk dalam 417 HO dan tercermin langsung pada bobot tugas. Pembaruan kontrak, tampilan dan panduan terkait menggunakan alokasi tugas yang sama.

| Spec | Tugas | Tambahan HO | Bukti yang diperluas |
| --- | --- | --- | --- |
| [SCP-0029](../specs/mandor-manager/0006-pemulihan-rilis.md) | B02 | 1 | Rekonsiliasi ACK yang hilang saat pembatalan |
| [SCP-0032](../specs/mandor-manager/0008-drain-worker.md) | B04 | 1 | Kedua urutan commit cordon dan reservasi |
| [SCP-0035](../specs/_root/0004-backup-dan-upgrade/index.md) | B01 dan B04 | 2 | Penghitung independen dan node yang absen |
| [SCP-0040](../specs/_root/0006-migrasi-percontohan.md) | B04 | 1 | Dua seri trafik dan bukti konsumen tunggal |
| [SCP-0041](../specs/_root/0007-pilot-internal/index.md) | B06 | 1 | Kecocokan bukti dan aturan pengulangan |
| [SCP-0042](../specs/mandor-build/0001-build-terisolasi.md) | B05 | 1 | Validasi HEAD saat mengaitkan hasil |
| [SCP-0043](../specs/mandor-manager/0010-persetujuan-produksi.md) | B03 dan B06 | 2 | Pemilik token dan perubahan SHA sebelum eksekusi |
| [SCP-0045](../specs/mandor-manager/0011-pembaruan-sertifikat.md) | B01 dan B04 | 2 | Order tanpa respons dan isolasi profil CA |
| [SCP-0046](../specs/mandor-manager/0012-operasi-terjadwal.md) | B05 | 1 | Akhir jendela sebelum dan saat perpindahan |

## Diagram dependensi

Angka pada simpul memakai nomor ID scope. Diagram meringkas pertemuan antarcabang. Tabel pengembangan memuat setiap sisi langsung.

```mermaid
flowchart TD
    A["1 Runtime"] --> D["4 sampai 9 Fondasi"]
    B["2 TLS"] --> D
    C["3 Web dan SDK"] --> D
    D --> E["10 sampai 15 Demo privat"]
    D --> F["16 dan 17 Situs awal"]
    E --> G["18 Preview"]
    G --> H["19 sampai 22 Secret, job dan slot"]
    G --> I["23 dan 24 Rute dan TLS"]
    H --> I
    H --> J["25 sampai 28 HTTPS"]
    I --> J
    J --> K["29 sampai 35 Pemulihan dan operasi"]
    F --> L["36 sampai 39 Administrasi, situs dan paket"]
    K --> L
    K --> M["40 Migrasi"]
    L --> M
    L --> N["41 Pilot"]
    M --> N
    N --> O["42 dan 43 Build dan approval"]
    N --> P["44 sampai 46 Gateway dan otomasi"]
    N --> Q["47 Restore"]
    O --> R["48 Console produksi"]
    P --> R
    Q --> R
    R --> S["49 Panduan"]
    R --> T["50 NFR dan soak"]
    S --> U["51 Produksi"]
    T --> U
```

## Jadwal mingguan

Setiap pasangan scope dan tugas diurutkan dari awal minggu. ID di kolom scope mengarah ke path spec lengkap. Angka dalam kurung menyatakan bagian hari tugas yang melintasi batas minggu. Prasyarat menunjukkan pendahulu tugas pertama minggu itu. Tugas berikut mengikuti urutan lokal dan dependensi tabel global. Syarat keluar berasal dari bukti tugas yang selesai minggu itu.

### Minggu 1 sampai 13

| Minggu | Fase | Scope dan spec | Tugas berurutan | Output yang dapat didemokan | HO | Dependensi awal | Kriteria keluar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Minggu 1 | M0 | [SCP-0001](../specs/mandor-runtime-kiri/0001-pemulihan-linux.md) | 1 · B01 Catat konfigurasi dan uji satu siklus image<br>1 · B02 Bandingkan limit dan port aktual<br>1 · B03 (1/2) Ulangi tiga jenis restart | inventaris Linux sebelum dan sesudah<br>matriks resource dan bind privat | 4 / 4 | Lab siap | Simpan progres 1 · B03 |
| Minggu 2 | M0 | [SCP-0001](../specs/mandor-runtime-kiri/0001-pemulihan-linux.md)<br>[SCP-0002](../specs/mandor-gateway/0001-rotasi-dua-domain.md) | 1 · B03 (2/2) Ulangi tiga jenis restart<br>1 · B04 Uji digest salah, isolasi dan penghentian loop<br>1 · B05 Tinjau matriks dengan QA dan tulis batas dukungan<br>2 · B01 Catat versi dan hubungkan dua nama lab | sembilan jejak boot dan probe<br>hasil penolakan serta bukti stop<br>keputusan per kemampuan dan prosedur pengulangan<br>dua respons dengan identitas pembeda | 4 / 4 | Lanjutan 1 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 3 | M0 | [SCP-0002](../specs/mandor-gateway/0001-rotasi-dua-domain.md) | 2 · B02 Putar A di bawah beban dan ukur koneksi<br>2 · B03 Uji ketidakcocokan nama, masa berlaku dan kunci<br>2 · B04 Pulihkan proses setelah aktivasi | jejak handshake serta kontinuitas A dan B<br>matriks penolakan TLS<br>catatan pemilihan versi terakhir | 4 / 4 | 2 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 4 | M0 | [SCP-0002](../specs/mandor-gateway/0001-rotasi-dua-domain.md)<br>[SCP-0003](../specs/_root/0001-kompatibilitas-web.md) | 2 · B05 Tinjau laporan dan dokumentasikan keputusan<br>3 · B01 Rekam metadata dan bentuk contoh minimal tiga target<br>3 · B02 Uji paket dan shell pada tiga build | batas dukungan dan prosedur rotasi<br>matriks peer dari registry<br>laporan ekspor dan render | 4 / 4 | 2 · B04 | Bukti lengkap dan uji lokal lulus |
| Minggu 5 | M0 / M1 | [SCP-0003](../specs/_root/0001-kompatibilitas-web.md)<br>[SCP-0004](../specs/_root/0002-fondasi-monorepo/index.md) | 3 · B03 Regenerasi klien dua kali<br>3 · B04 Simulasikan pembaruan gagal dan ulangi pemasangan<br>3 · B05 Dokumentasikan kombinasi dan tinjau celah<br>4 · B01 Satukan target Rust dan bukti versi lokal | diff kosong serta kompilasi SDK<br>lockfile tetap dan pesan pemblokiran<br>matriks kompatibilitas untuk CI<br>binary mandor dapat diidentifikasi | 4 / 4 | 3 · B02 | Matriks M0 disetujui |
| Minggu 6 | M1 | [SCP-0004](../specs/_root/0002-fondasi-monorepo/index.md) | 4 · B02 Buktikan tiga target web terisolasi<br>4 · B03 Periksa batas dependensi dan jalur aset<br>4 · B04 Ulangi build bersih dan catat cara reproduksi | tiga keluaran terpisah<br>graf konsumen tervalidasi<br>laporan build monorepo | 4 / 4 | 4 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 7 | M1 | [SCP-0005](../specs/_root/0003-standar-perubahan.md) | 5 · B01 Catat standar dari fondasi aktual<br>5 · B02 Hubungkan pemeriksaan lokal<br>5 · B03 Pasang pemeriksaan graf impor<br>5 · B04 Ulangi di CI serta tinjau petunjuk perbaikan | konvensi dan pemilik per area<br>laporan format dan lint<br>contoh pelanggaran tertolak<br>hasil lokal dan CI setara | 4 / 4 | SCP-0004 | Bukti lengkap dan uji lokal lulus |
| Minggu 8 | M1 | [SCP-0006](../specs/mandor-core/0001-identitas-manifest.md) | 6 · B01 Definisikan nilai dan identitas domain<br>6 · B02 Validasi contoh melalui schema dan Core<br>6 · B03 Tolak duplikasi serta kombinasi buntu | tipe service dan revisi tanpa dependensi proses<br>fixture bersama dan tiga slot terhitung<br>korpus kesalahan per bidang | 4 / 4 | SCP-0005 | Bukti lengkap dan uji lokal lulus |
| Minggu 9 | M1 | [SCP-0006](../specs/mandor-core/0001-identitas-manifest.md)<br>[SCP-0008](../specs/mandor-contracts/0001-kontrak-kendali/index.md) | 6 · B04 Periksa kebijakan dan ekspor<br>6 · B05 Uji kompatibilitas konsumen dan tulis referensi<br>8 · B01 Bakukan bentuk respons dan operasi REST | contoh keluaran tersanitasi<br>laporan validasi dan panduan skema<br>OpenAPI dengan contoh data dan error | 4 / 4 | 6 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 10 | M1 | [SCP-0008](../specs/mandor-contracts/0001-kontrak-kendali/index.md) | 8 · B02 Tetapkan pesan dan skema evolusi<br>8 · B03 Buat binding dan regenerasi SDK | kontrak sesi dua versi<br>dua konsumen terkompilasi | 4 / 4 | 8 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 11 | M1 | [SCP-0008](../specs/mandor-contracts/0001-kontrak-kendali/index.md)<br>[SCP-0007](../specs/mandor-store/0001-model-dan-integritas/index.md) | 8 · B04 Uji replay, Gap dan kompatibilitas<br>8 · B05 Tinjau drift dan dokumentasikan kontrak<br>7 · B01 Tetapkan urutan migrasi dan tipe kunci | rekaman resync tanpa duplikasi<br>matriks klien dan protokol<br>peta tabel dengan pemilik tiap fase | 4 / 4 | 8 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 12 | M1 | [SCP-0007](../specs/mandor-store/0001-model-dan-integritas/index.md) | 7 · B02 Buat migrasi PostgreSQL jalur minimum<br>7 · B03 Buat migrasi SQLite lokal | relasi dan indeks inti<br>jurnal dan watermark tahan reboot | 4 / 4 | 7 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 13 | M1 | [SCP-0007](../specs/mandor-store/0001-model-dan-integritas/index.md)<br>[SCP-0009](../specs/brand/0001-bahasa-tampilan/index.md) | 7 · B04 Uji perebutan dan pembatalan transaksi<br>7 · B05 Periksa upgrade serta dokumentasikan pemulihan<br>9 · B01 Petakan token dan komposisi shell | bukti satu penulis dan nol residu<br>laporan migrasi dua mesin<br>pedoman tema brand | 4 / 4 | 7 · B03 | Bukti lengkap dan uji lokal lulus |

### Minggu 14 sampai 26

| Minggu | Fase | Scope dan spec | Tugas berurutan | Output yang dapat didemokan | HO | Dependensi awal | Kriteria keluar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Minggu 14 | M1 | [SCP-0009](../specs/brand/0001-bahasa-tampilan/index.md) | 9 · B02 Hubungkan halaman contoh per target<br>9 · B03 Uji dialog dan state gangguan<br>9 · B04 Tinjau enam kombinasi layar dan tulis panduan | tiga shell terpisah<br>matriks fokus dan label<br>laporan aksesibilitas serta inventaris komponen | 4 / 4 | 9 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 15 | M1 | [SCP-0010](../specs/mandor/0001-instalasi-lokal.md) | 10 · B01 Validasi bootstrap dan migrasi awal<br>10 · B02 Rangkai unit dan akun terpisah<br>10 · B03 Uji isolasi alamat dan SIGTERM | identitas tersimpan sekali<br>status foreground per peran<br>matriks akses dan jejak shutdown | 4 / 4 | SCP-0007, SCP-0008 | Bukti lengkap dan uji lokal lulus |
| Minggu 16 | M1 | [SCP-0010](../specs/mandor/0001-instalasi-lokal.md)<br>[SCP-0011](../specs/mandor-manager/0001-akses-dan-audit/index.md) | 10 · B04 Dokumentasikan instalasi dan pemulihan<br>11 · B01 Migrasikan sesi, membership dan audit<br>11 · B02 Hubungkan login dan callback ke sesi | petunjuk standalone teruji<br>identitas terhubung ke proyek<br>login lab dan bootstrap terkunci | 4 / 4 | 10 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 17 | M1 | [SCP-0011](../specs/mandor-manager/0001-akses-dan-audit/index.md) | 11 · B03 Lindungi REST dan stream dengan izin<br>11 · B04 Tutup sesi saat akses berubah | matriks lima peran dan dua environment<br>stream lama berakhir dan aksi ditolak | 4 / 4 | 11 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 18 | M1 | [SCP-0011](../specs/mandor-manager/0001-akses-dan-audit/index.md)<br>[SCP-0012](../specs/mandor-cli/0001-konteks-dan-node.md) | 11 · B05 Uji origin dan kegagalan audit<br>11 · B06 Tinjau batas akses dan panduan pemulihan<br>12 · B01 Tetapkan metadata bantuan dan mode lokal<br>12 · B02 (1/2) Hubungkan permintaan login dan penyimpan OS | jejak penolakan tanpa mutasi<br>prosedur admin dan retensi<br>version dan help tanpa jaringan | 4 / 4 | 11 · B04 | Simpan progres 12 · B02 |
| Minggu 19 | M1 | [SCP-0012](../specs/mandor-cli/0001-konteks-dan-node.md) | 12 · B02 (2/2) Hubungkan permintaan login dan penyimpan OS<br>12 · B03 Baca daftar dan detail node<br>12 · B04 Uji penolakan serta pemisahan output | sesi CLI dapat dicabut<br>klien berhalaman dengan context eksplisit<br>transkrip JSON dan exit code | 4 / 4 | Lanjutan 12 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 20 | M1 | [SCP-0012](../specs/mandor-cli/0001-konteks-dan-node.md)<br>[SCP-0013](../specs/mandor-manager/0002-registrasi-node.md) | 12 · B05 Terbitkan petunjuk login dan diagnosis<br>13 · B01 Migrasikan token dan sesi node<br>13 · B02 Hubungkan penerbitan dan join pertama | referensi CLI awal<br>kendala konsumsi atomik<br>CSR sah menghasilkan identitas permanen | 4 / 4 | 12 · B04 | Bukti lengkap dan uji lokal lulus |
| Minggu 21 | M1 | [SCP-0013](../specs/mandor-manager/0002-registrasi-node.md) | 13 · B03 Buka sesi dua arah dan preflight<br>13 · B04 Uji balapan dan TTL<br>13 · B05 (1/2) Uji rotasi, revoke serta reboot | dua Worker dengan inventaris<br>tepat satu pemenang dan denial tercatat | 4 / 4 | 13 · B02 | Simpan progres 13 · B05 |
| Minggu 22 | M1 | [SCP-0013](../specs/mandor-manager/0002-registrasi-node.md)<br>[SCP-0014](../specs/mandor-agent/0001-replica-pertama.md) | 13 · B05 (2/2) Uji rotasi, revoke serta reboot<br>13 · B06 Dokumentasikan pemulihan identitas<br>14 · B01 Tambahkan spool dan reservasi minimum<br>14 · B02 (1/2) Kirim perintah Manager hingga inspect Kiri | tidak ada sesi lama aktif<br>prosedur join dan revoke<br>penempatan lab tercatat | 4 / 4 | Lanjutan 13 · B05 | Simpan progres 14 · B02 |
| Minggu 23 | M1 | [SCP-0014](../specs/mandor-agent/0001-replica-pertama.md) | 14 · B02 (2/2) Kirim perintah Manager hingga inspect Kiri<br>14 · B03 Laporkan probe lokal dan inventaris<br>14 · B04 (1/2) Uji pengiriman ulang dan objek asing | proses contoh berlabel<br>dua kondisi terpisah | 4 / 4 | Lanjutan 14 · B02 | Simpan progres 14 · B04 |
| Minggu 24 | M1 | [SCP-0014](../specs/mandor-agent/0001-replica-pertama.md)<br>[SCP-0015](../specs/mandor-console/0001-status-pertama.md) | 14 · B04 (2/2) Uji pengiriman ulang dan objek asing<br>14 · B05 Tinjau hasil serta petunjuk cleanup<br>15 · B01 Hubungkan login dan ringkasan ke SDK<br>15 · B02 (1/2) Tampilkan tabel dan detail status | satu objek setelah replay<br>bukti operasi satu slot<br>halaman privat berisi data nyata | 4 / 4 | Lanjutan 14 · B04 | Simpan progres 15 · B02 |
| Minggu 25 | M1 | [SCP-0015](../specs/mandor-console/0001-status-pertama.md)<br>[SCP-0017](../specs/docs/0001-panduan-berversi.md) | 15 · B02 (2/2) Tampilkan tabel dan detail status<br>15 · B03 Uji putus sambung serta hak akses<br>15 · B04 Demokan perubahan probe serta rekam bantuan<br>17 · B01 Validasi metadata dan render artikel | dua Worker dan satu replica teramati<br>banner dan filter sesuai peran<br>demo M1 dari Console dan CLI<br>quickstart dari Markdown | 4 / 4 | Lanjutan 15 · B02 | Demo privat |
| Minggu 26 | M1 | [SCP-0017](../specs/docs/0001-panduan-berversi.md) | 17 · B02 Rangkai navigasi dan alias versi<br>17 · B03 Uji duplikasi dan sanitasi<br>17 · B04 Tinjau petunjuk serta fallback | tautan berurutan dengan versi stabil<br>laporan penolakan konten<br>panduan awal berversi | 4 / 4 | 17 · B01 | Bukti lengkap dan uji lokal lulus |

### Minggu 27 sampai 39

| Minggu | Fase | Scope dan spec | Tugas berurutan | Output yang dapat didemokan | HO | Dependensi awal | Kriteria keluar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Minggu 27 | M1 | [SCP-0016](../specs/website/0001-beranda-statis.md) | 16 · B01 Rangkai beranda dan contoh sintetis<br>16 · B02 Hubungkan tindakan dan metadata<br>16 · B03 Uji prerender dan halaman hilang<br>16 · B04 Periksa aksesibilitas dan tulis panduan publikasi | konten utama statis<br>tautan instalasi satu langkah<br>HTML mandiri serta 404 benar<br>laporan navigasi beranda | 4 / 4 | SCP-0009 | M1 lengkap |
| Minggu 28 | M2 | [SCP-0018](../specs/mandor-manager/0003-draft-dan-preview.md) | 18 · B01 Migrasikan draft dan preview<br>18 · B02 Hubungkan proyek hingga draft dengan ETag<br>18 · B03 (1/2) Resolusi registry dan validasi platform | versi draft per service<br>struktur environment terisolasi | 4 / 4 | SCP-0015 | Simpan progres 18 · B03 |
| Minggu 29 | M2 | [SCP-0018](../specs/mandor-manager/0003-draft-dan-preview.md) | 18 · B03 (2/2) Resolusi registry dan validasi platform<br>18 · B04 Hitung diff dan kebutuhan puncak<br>18 · B05 Uji dua tab dan tag berubah | digest serta metadata tetap<br>pratinjau tanpa reservasi<br>konflik serta expiry teramati | 4 / 4 | Lanjutan 18 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 30 | M2 | [SCP-0018](../specs/mandor-manager/0003-draft-dan-preview.md)<br>[SCP-0020](../specs/mandor-jobs/0001-antrean-dan-replay.md) | 18 · B06 Dokumentasikan kontrak preview<br>20 · B01 Migrasikan indeks dan kunci idempotensi<br>20 · B02 Satukan replay dengan commit service | contoh input dan diff aman<br>antrean jatuh tempo terindeks<br>respons awal dapat diputar ulang | 4 / 4 | 18 · B05 | Bukti lengkap dan uji lokal lulus |
| Minggu 31 | M2 | [SCP-0020](../specs/mandor-jobs/0001-antrean-dan-replay.md) | 20 · B03 Klaim dan perbarui lease<br>20 · B04 Hubungkan outbox ke jurnal | hanya token terbaru berlaku<br>command tetap lintas percobaan | 4 / 4 | 20 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 32 | M2 | [SCP-0020](../specs/mandor-jobs/0001-antrean-dan-replay.md)<br>[SCP-0021](../specs/mandor-scheduler/0001-kapasitas-dan-port.md) | 20 · B05 Uji seratus replay dan lima retry<br>20 · B06 Tinjau antrean gagal dan panduan operator<br>21 · B01 Migrasikan kapasitas dan lease | jumlah efek dan jadwal terbukti<br>prosedur retry manual teraudit<br>kendala unik port dan reservasi | 4 / 4 | 20 · B04 | Bukti lengkap dan uji lokal lulus |
| Minggu 33 | M2 | [SCP-0021](../specs/mandor-scheduler/0001-kapasitas-dan-port.md) | 21 · B02 Gunakan satu simulasi untuk preview<br>21 · B03 Kunci alokasi bersama outbox | urutan dan alasan tiap Worker<br>satu transaksi penempatan | 4 / 4 | 21 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 34 | M2 | [SCP-0021](../specs/mandor-scheduler/0001-kapasitas-dan-port.md)<br>[SCP-0019](../specs/mandor-manager/0004-versi-secret.md) | 21 · B04 Uji balapan dan pemisahan<br>21 · B05 Terbitkan diagnostik kuota<br>19 · B01 Migrasikan secret dan referensi revisi | pemenang tunggal dan PendingCapacity<br>tabel perhitungan dan prosedur antre ulang<br>versi immutable terlindungi | 4 / 4 | 21 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 35 | M2 | [SCP-0019](../specs/mandor-manager/0004-versi-secret.md) | 19 · B02 Hubungkan simpan dan baca metadata<br>19 · B03 Pasang berkas lewat assignment aktif | hasil tanpa plaintext<br>mount terbatas dan terverifikasi | 4 / 4 | 19 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 36 | M2 | [SCP-0019](../specs/mandor-manager/0004-versi-secret.md) | 19 · B04 Uji rotasi, cabut dan hilang kunci<br>19 · B05 Periksa jejak nilai sintetis<br>19 · B06 Tulis prosedur kehilangan akses | bukti pemblokiran dan cleanup<br>laporan redaksi semua kanal<br>panduan pemulihan kunci | 4 / 4 | 19 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 37 | M2 | [SCP-0022](../specs/mandor-agent/0002-endpoint-privat.md) | 22 · B01 Hubungkan reservasi ke pemeriksaan lokal<br>22 · B02 Buktikan pemetaan dua slot<br>22 · B03 (1/2) Perbarui status probe dan inventaris | alamat milik Worker terverifikasi<br>dua hasil inspect privat | 4 / 4 | SCP-0019, SCP-0021 | Simpan progres 22 · B03 |
| Minggu 38 | M2 | [SCP-0022](../specs/mandor-agent/0002-endpoint-privat.md)<br>[SCP-0023](../specs/mandor-gateway/0002-snapshot-dan-rute.md) | 22 · B03 (2/2) Perbarui status probe dan inventaris<br>22 · B04 Uji reboot, konflik dan karantina<br>22 · B05 Tulis panduan diagnosis bind<br>23 · B01 Migrasikan rute, snapshot dan ACK | ambang kesiapan terukur<br>matriks akses jaringan<br>prosedur pemulihan endpoint<br>tujuan kanonik unik | 4 / 4 | Lanjutan 22 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 39 | M2 | [SCP-0023](../specs/mandor-gateway/0002-snapshot-dan-rute.md) | 23 · B02 Terbitkan kandidat dari inventaris<br>23 · B03 Validasi dan aktifkan di Gateway | snapshot dengan anggota tetap<br>Applied untuk versi aktual | 4 / 4 | 23 · B01 | Bukti lengkap dan uji lokal lulus |

### Minggu 40 sampai 52

| Minggu | Fase | Scope dan spec | Tugas berurutan | Output yang dapat didemokan | HO | Dependensi awal | Kriteria keluar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Minggu 40 | M2 | [SCP-0023](../specs/mandor-gateway/0002-snapshot-dan-rute.md) | 23 · B04 Hubungkan filter dan pemilih sehat<br>23 · B05 Uji NACK serta pemulihan terakhir | respons host dan prefix benar<br>konfigurasi lama tetap sah | 4 / 4 | 23 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 41 | M2 | [SCP-0023](../specs/mandor-gateway/0002-snapshot-dan-rute.md)<br>[SCP-0024](../specs/mandor-gateway/0003-domain-dan-tls.md) | 23 · B06 Tinjau audit jaringan dan dokumentasikan<br>24 · B01 Tambah relasi domain dan sertifikat<br>24 · B02 Validasi TXT dan impor pasangan | matriks respons proxy<br>kepemilikan domain tersimpan<br>rantai dan SAN sesuai | 4 / 4 | 23 · B05 | Bukti lengkap dan uji lokal lulus |
| Minggu 42 | M2 | [SCP-0024](../specs/mandor-gateway/0003-domain-dan-tls.md) | 24 · B03 Distribusikan referensi dan aktifkan SNI<br>24 · B04 Uji rotasi dan kedaluwarsa | dua handshake sah<br>penolakan tanpa salah sertifikat | 4 / 4 | 24 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 43 | M2 | [SCP-0024](../specs/mandor-gateway/0003-domain-dan-tls.md)<br>[SCP-0025](../specs/mandor-manager/0005-rilis-dua-slot/index.md) | 24 · B05 Susun prosedur rotasi manual<br>25 · B01 Hubungkan transaksi preview ke status 202<br>25 · B02 Jalankan satu slot melalui Agent | panduan dan jejak aktivasi<br>satu ID rilis dan riwayat langkah<br>slot pertama siap lokal | 4 / 4 | 24 · B04 | Bukti lengkap dan uji lokal lulus |
| Minggu 44 | M2 | [SCP-0025](../specs/mandor-manager/0005-rilis-dua-slot/index.md) | 25 · B03 Tunggu probe Gateway dan Applied<br>25 · B04 Ulangi slot kedua dan drain | versi rute aktif terkonfirmasi<br>dua replica sehat tanpa rute lama | 4 / 4 | 25 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 45 | M2 | [SCP-0025](../specs/mandor-manager/0005-rilis-dua-slot/index.md)<br>[SCP-0026](../specs/mandor-cli/0002-deploy-terminal.md) | 25 · B05 Uji NACK, kehilangan respons dan observasi<br>25 · B06 Dokumentasikan status serta intervensi<br>26 · B01 Hubungkan parser dan deteksi konflik | bukti penahanan lease dan replay<br>jejak rilis dua slot<br>target eksplisit dari manifest | 4 / 4 | 25 · B04 | Bukti lengkap dan uji lokal lulus |
| Minggu 46 | M2 | [SCP-0026](../specs/mandor-cli/0002-deploy-terminal.md) | 26 · B02 Hubungkan preview serta konfirmasi<br>26 · B03 Pantau deployment dan inspeksi ulang | ringkasan dan satu 202<br>status terminal atau ID pemulihan | 4 / 4 | 26 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 47 | M2 | [SCP-0026](../specs/mandor-cli/0002-deploy-terminal.md)<br>[SCP-0027](../specs/mandor-console/0002-proyek-dan-layanan.md) | 26 · B04 Uji respons hilang dan mode mesin<br>26 · B05 Tulis contoh terminal yang dapat diulang<br>27 · B01 Hubungkan daftar, tab dan pemilih environment<br>27 · B02 (1/2) Rangkai input sumber, registry dan resource | JSON serta exit code terverifikasi<br>referensi rilis dari fixture<br>konteks proyek terlihat | 4 / 4 | 26 · B03 | Simpan progres 27 · B02 |
| Minggu 48 | M2 | [SCP-0027](../specs/mandor-console/0002-proyek-dan-layanan.md) | 27 · B02 (2/2) Rangkai input sumber, registry dan resource<br>27 · B03 Hubungkan ringkasan dengan hasil preview<br>27 · B04 Uji dialog serta dua tab | draft aman berversi<br>preflight dan dampak terlihat<br>konflik dapat dipulihkan | 4 / 4 | Lanjutan 27 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 49 | M2 | [SCP-0027](../specs/mandor-console/0002-proyek-dan-layanan.md)<br>[SCP-0028](../specs/mandor-console/0003-linimasa-https.md) | 27 · B05 Tulis bantuan kontekstual<br>28 · B01 Hubungkan aksi deploy dan status awal<br>28 · B02 Tampilkan tahap, slot dan trafik | panduan pembuatan layanan<br>satu ID terlihat di browser<br>linimasa dari bukti Manager | 4 / 4 | 27 · B04 | Bukti lengkap dan uji lokal lulus |
| Minggu 50 | M2 | [SCP-0028](../specs/mandor-console/0003-linimasa-https.md) | 28 · B03 Pulihkan stream dan konflik<br>28 · B04 Jalankan dua jalur deploy dan ukur HTTPS | status sinkron sesudah resync<br>dua transkrip serta durasi dari klien | 4 / 4 | 28 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 51 | M2 / M3 | [SCP-0028](../specs/mandor-console/0003-linimasa-https.md)<br>[SCP-0029](../specs/mandor-manager/0006-pemulihan-rilis.md) | 28 · B05 Tinjau demo dan dokumentasikan bukti<br>29 · B01 Tautkan deployment asal dan kompensasi<br>29 · B02 (1/3 dan 2/3) Rekonsiliasi versi aktif sebelum memproses cancel | penerimaan M2<br>generation baru tanpa dua operasi aktif | 4 / 4 | 28 · B04 | HTTPS dua klien. Simpan progres 29 · B02 |
| Minggu 52 | M3 | [SCP-0029](../specs/mandor-manager/0006-pemulihan-rilis.md) | 29 · B02 (3/3) Rekonsiliasi versi aktif sebelum memproses cancel<br>29 · B03 Pulihkan revisi sehat lewat snapshot kompensasi<br>29 · B04 (1/2) Hubungkan CLI cancel dan rollback | kedua slot ditahan saat hasil belum pasti<br>versi lebih tinggi diakui sebelum cleanup | 4 / 4 | Lanjutan 29 · B02 | Simpan progres 29 · B04 |

### Minggu 53 sampai 65

| Minggu | Fase | Scope dan spec | Tugas berurutan | Output yang dapat didemokan | HO | Dependensi awal | Kriteria keluar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Minggu 53 | M3 | [SCP-0029](../specs/mandor-manager/0006-pemulihan-rilis.md) | 29 · B04 (2/2) Hubungkan CLI cancel dan rollback<br>29 · B05 Uji batas lima menit, ACK hilang dan rollback gagal<br>29 · B06 Susun prosedur skema manual | hasil terminal sesuai CLI-05<br>jejak ACK, lease dan NeedsIntervention<br>panduan rollback dan intervensi | 4 / 4 | Lanjutan 29 · B04 | Bukti lengkap dan uji lokal lulus |
| Minggu 54 | M3 | [SCP-0031](../specs/mandor-agent/0003-pulih-setelah-partisi.md) | 31 · B01 Catat jendela crash dan heartbeat<br>31 · B02 Terapkan CrashLoop dan reboot<br>31 · B03 (1/2) Hubungkan ACK serta izin pemindahan | timeline batas 30, 60 dan 120 detik<br>stop terverifikasi dan probe baru | 4 / 4 | SCP-0029 | Simpan progres 31 · B03 |
| Minggu 55 | M3 | [SCP-0031](../specs/mandor-agent/0003-pulih-setelah-partisi.md) | 31 · B03 (2/2) Hubungkan ACK serta izin pemindahan<br>31 · B04 Rekonsiliasi inventaris saat kembali<br>31 · B05 (1/2) Uji partisi dan kontinuitas 30 menit | keputusan berdasarkan bukti isolasi<br>objek asing tetap utuh | 4 / 4 | Lanjutan 31 · B03 | Simpan progres 31 · B05 |
| Minggu 56 | M3 | [SCP-0031](../specs/mandor-agent/0003-pulih-setelah-partisi.md)<br>[SCP-0030](../specs/mandor-manager/0007-siklus-layanan.md) | 31 · B05 (2/2) Uji partisi dan kontinuitas 30 menit<br>31 · B06 Tulis prosedur fencing<br>30 · B01 Bangun preview promosi dari tujuan<br>30 · B02 (1/2) Hubungkan skala absolut dan CLI | trafik klien dan jumlah assignment<br>panduan pemulihan tanpa duplikasi<br>diff tujuan tanpa secret sumber | 4 / 4 | Lanjutan 31 · B05 | Simpan progres 30 · B02 |
| Minggu 57 | M3 | [SCP-0030](../specs/mandor-manager/0007-siklus-layanan.md) | 30 · B02 (2/2) Hubungkan skala absolut dan CLI<br>30 · B03 Tambahkan penghapusan bertahap<br>30 · B04 Uji tabrakan dan dependensi aktif | tiga slot lalu nol terkonfirmasi<br>pembersihan dapat dilanjutkan<br>penolakan dan audit tersimpan | 4 / 4 | Lanjutan 30 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 58 | M3 | [SCP-0030](../specs/mandor-manager/0007-siklus-layanan.md)<br>[SCP-0032](../specs/mandor-manager/0008-drain-worker.md) | 30 · B05 Catat prosedur pemulihan layanan<br>32 · B01 Kunci Worker saat cordon dan catat seluruh reservasi<br>32 · B02 Hitung dampak tanpa mutasi | panduan promosi, stop dan hapus<br>daftar penempatan dan reservasi konsisten<br>daftar blocker per service | 4 / 4 | 30 · B04 | Bukti lengkap dan uji lokal lulus |
| Minggu 59 | M3 | [SCP-0032](../specs/mandor-manager/0008-drain-worker.md) | 32 · B03 Pindahkan slot dan periksa syarat perawatan<br>32 · B04 Uji balapan drain dan placement melalui CLI | tidak ada reservasi atau koneksi tersisa<br>dua urutan commit, simulasi dan resume aman | 4 / 4 | 32 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 60 | M3 | [SCP-0032](../specs/mandor-manager/0008-drain-worker.md)<br>[SCP-0033](../specs/mandor-manager/0009-telemetri-pilot.md) | 32 · B05 Susun daftar periksa operasi<br>33 · B01 Tambahkan agregat serta indeks insiden<br>33 · B02 Batasi dan redaksi spool | panduan perawatan host<br>metrik per menit terhubung ke service<br>buffer lokal dengan batas host | 4 / 4 | 32 · B04 | Bukti lengkap dan uji lokal lulus |
| Minggu 61 | M3 | [SCP-0033](../specs/mandor-manager/0009-telemetri-pilot.md) | 33 · B03 Hubungkan live tail dan CLI<br>33 · B04 Evaluasi ambang serta deduplikasi | Gap dan batas pengguna terlihat<br>satu insiden dan status pulih | 4 / 4 | 33 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 62 | M3 | [SCP-0033](../specs/mandor-manager/0009-telemetri-pilot.md)<br>[SCP-0035](../specs/_root/0004-backup-dan-upgrade/index.md) | 33 · B05 Uji beban dan disk penuh<br>33 · B06 Tinjau kebijakan pemangkasan<br>35 · B01 (1/2) Siapkan backup serta penghitung epoch di lokasi terpisah | jejak heartbeat tetap lancar<br>panduan retensi awal | 4 / 4 | 33 · B04 | Simpan progres 35 · B01 |
| Minggu 63 | M3 | [SCP-0035](../specs/_root/0004-backup-dan-upgrade/index.md) | 35 · B01 (2/2) Siapkan backup serta penghitung epoch di lokasi terpisah<br>35 · B02 Pulihkan data, CA dan secret sintetis<br>35 · B03 (1/2) Bandingkan inventaris dan tampung konflik | arsip terverifikasi dan penghitung independen<br>lingkungan terisolasi baca saja | 4 / 4 | Lanjutan 35 · B01 | Simpan progres 35 · B03 |
| Minggu 64 | M3 | [SCP-0035](../specs/_root/0004-backup-dan-upgrade/index.md) | 35 · B03 (2/2) Bandingkan inventaris dan tampung konflik<br>35 · B04 Terbitkan epoch baru dan uji kembalinya node yang absen | daftar keputusan pemilik<br>satu penulis, resync lengkap dan rilis uji pulih | 4 / 4 | Lanjutan 35 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 65 | M3 | [SCP-0035](../specs/_root/0004-backup-dan-upgrade/index.md)<br>[SCP-0034](../specs/mandor-console/0004-operasi-dan-trafik.md) | 35 · B05 Latih upgrade dan pembatalan gelombang<br>35 · B06 Dokumentasikan latihan<br>34 · B01 Hubungkan ringkasan dan grafik | matriks dua versi dan backup awal<br>catatan waktu dan prosedur pemulihan<br>insiden terurut dengan tabel pembanding | 4 / 4 | 35 · B04 | Bukti lengkap dan uji lokal lulus |

### Minggu 66 sampai 78

| Minggu | Fase | Scope dan spec | Tugas berurutan | Output yang dapat didemokan | HO | Dependensi awal | Kriteria keluar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Minggu 66 | M3 | [SCP-0034](../specs/mandor-console/0004-operasi-dan-trafik.md) | 34 · B02 Lengkapi dialog rilis dan layanan<br>34 · B03 Hubungkan node, drain dan trafik | aksi aman dari bukti tiap slot<br>simulasi perawatan di layar | 4 / 4 | 34 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 67 | M3 | [SCP-0034](../specs/mandor-console/0004-operasi-dan-trafik.md) | 34 · B04 Lengkapi kendali log<br>34 · B05 Uji gangguan dan aksesibilitas<br>34 · B06 Catat jalur diagnosis | pause, pencarian dan unduhan tersaring<br>fokus dan data stale benar<br>panduan operator Console | 4 / 4 | 34 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 68 | M3 | [SCP-0036](../specs/mandor-console/0005-administrasi-instalasi.md) | 36 · B01 Hubungkan pengaturan dan pemeriksaan instalasi<br>36 · B02 Ubah anggota melalui pemeriksaan izin<br>36 · B03 (1/2) Tambahkan filter dan ekspor | status backup dan preflight<br>peran dibatasi scope | 4 / 4 | SCP-0034, SCP-0035 | Simpan progres 36 · B03 |
| Minggu 69 | M3 | [SCP-0036](../specs/mandor-console/0005-administrasi-instalasi.md)<br>[SCP-0037](../specs/docs/0002-panduan-operasi.md) | 36 · B03 (2/2) Tambahkan filter dan ekspor<br>36 · B04 Uji pencabutan dan admin terakhir<br>36 · B05 Tulis petunjuk audit<br>37 · B01 Tulis panduan deployment dan host | baris audit tersanitasi<br>penolakan terverifikasi<br>panduan ekspor sesuai peran<br>langkah dua klien dan prosedur batal | 4 / 4 | Lanjutan 36 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 70 | M3 | [SCP-0037](../specs/docs/0002-panduan-operasi.md) | 37 · B02 Hasilkan referensi dan validasi contoh<br>37 · B03 Buat indeks dan interaksi pencarian | opsi CLI dan YAML cocok<br>pencarian lokal per versi | 4 / 4 | 37 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 71 | M3 | [SCP-0037](../specs/docs/0002-panduan-operasi.md)<br>[SCP-0038](../specs/website/0002-fitur-dan-unduhan.md) | 37 · B04 Integrasikan Bantuan Console<br>37 · B05 Uji paket tertutup serta koreksi panduan<br>38 · B01 Tambahkan fitur dan diagram arsitektur | tautan tersanitasi dan dapat dimatikan<br>salinan statis P0 siap diuji<br>status kemampuan dan tautan peran | 4 / 4 | 37 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 72 | M3 | [SCP-0038](../specs/website/0002-fitur-dan-unduhan.md) | 38 · B02 Rangkai katalog dan riwayat<br>38 · B03 Uji manifest dan SEO<br>38 · B04 Tinjau navigasi dan tulis proses pembaruan | unduhan sesuai OS dan versi<br>tautan salah diblokir<br>lima halaman terverifikasi | 4 / 4 | 38 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 73 | M3 | [SCP-0039](../specs/_root/0005-artefak-terpisah.md) | 39 · B01 Klasifikasikan perubahan dan konsumen<br>39 · B02 Rangkai build terkunci dan pemeriksaan drift<br>39 · B03 (1/2) Kemas binary, Console, unit dan konfigurasi | matriks pemicu per path<br>checkout bersih dapat diulang | 4 / 4 | SCP-0036, SCP-0037, SCP-0038 | Simpan progres 39 · B03 |
| Minggu 74 | M3 | [SCP-0039](../specs/_root/0005-artefak-terpisah.md) | 39 · B03 (2/2) Kemas binary, Console, unit dan konfigurasi<br>39 · B04 Pisahkan publikasi dua situs<br>39 · B05 Uji dua perubahan dan kegagalan publikasi | arsip per arsitektur serta SBOM<br>manifest setelah checksum tersedia<br>jejak T27 dan T28 | 4 / 4 | Lanjutan 39 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 75 | M3 | [SCP-0039](../specs/_root/0005-artefak-terpisah.md)<br>[SCP-0040](../specs/_root/0006-migrasi-percontohan.md) | 39 · B06 Tinjau daftar selesai serta catatan versi<br>40 · B01 Inventarisasi padanan dan pengecualian<br>40 · B02 Siapkan hostname sementara dan baseline per jenis trafik | prosedur penerbitan dan pembatalan<br>peta aset dan blocker<br>dua kelas trafik uji dapat dibedakan | 4 / 4 | 39 · B05 | Bukti lengkap dan uji lokal lulus |
| Minggu 76 | M3 | [SCP-0040](../specs/_root/0006-migrasi-percontohan.md) | 40 · B03 Latih cutover dan failback dengan bukti penghentian<br>40 · B04 Amati dua rasio 5xx selama minimal 24 jam dan satu TTL | satu konsumen aktif pada setiap arah<br>dua seri pengukuran serta keputusan kembali | 4 / 4 | 40 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 77 | M3 | [SCP-0040](../specs/_root/0006-migrasi-percontohan.md)<br>[SCP-0041](../specs/_root/0007-pilot-internal/index.md) | 40 · B05 Tinjau kesiapan bersama pemilik<br>41 · B01 Bekukan identitas kandidat dan profil uji<br>41 · B02 Jalankan T01 sampai T10 | prosedur cutover dengan keputusan terpisah<br>manifest dengan digest serta konfigurasi<br>hasil host dan trafik | 4 / 4 | 40 · B04 | Bukti lengkap dan uji lokal lulus |
| Minggu 78 | M3 | [SCP-0041](../specs/_root/0007-pilot-internal/index.md) | 41 · B03 Jalankan T11 sampai T16<br>41 · B04 Jalankan T21 sampai T28 | hasil akses, gangguan dan restore<br>hasil klien serta artefak | 4 / 4 | 41 · B02 | Bukti lengkap dan uji lokal lulus |

### Minggu 79 sampai 91

| Minggu | Fase | Scope dan spec | Tugas berurutan | Output yang dapat didemokan | HO | Dependensi awal | Kriteria keluar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Minggu 79 | M3 | [SCP-0041](../specs/_root/0007-pilot-internal/index.md) | 41 · B05 Ukur empat KPI dan demo gagal pulih<br>41 · B06 (1/3 dan 2/3) Periksa kesamaan kandidat dan perbaiki temuan | rekaman dari Console dan sisi klien | 4 / 4 | 41 · B04 | Simpan progres 41 · B06 |
| Minggu 80 | M3 / M4 | [SCP-0041](../specs/_root/0007-pilot-internal/index.md)<br>[SCP-0042](../specs/mandor-build/0001-build-terisolasi.md) | 41 · B06 (3/3) Periksa kesamaan kandidat dan perbaiki temuan<br>41 · B07 Verifikasi izin pemilik dan amati pengalihan pilot<br>42 · B01 Migrasikan delivery dan rekaman build | bukti campuran ditolak dan aturan uji ulang terbukti<br>konsumen tunggal, rasio terpisah dan berita acara<br>deduplikasi per sumber | 4 / 4 | Lanjutan 41 · B06 | Pilot disahkan |
| Minggu 81 | M4 | [SCP-0042](../specs/mandor-build/0001-build-terisolasi.md) | 42 · B02 Pilih SHA dengan event terverifikasi dan HEAD<br>42 · B03 Daftarkan host terpisah dan uji Forge | checkout mengacu pada sumber terdaftar<br>matriks Dockerfile dan batas host | 4 / 4 | 42 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 82 | M4 | [SCP-0042](../specs/mandor-build/0001-build-terisolasi.md) | 42 · B04 Bangun, push dan verifikasi digest<br>42 · B05 (1/3 dan 2/3) Periksa ulang HEAD dan tautkan hasil ke draft | asal image terbukti | 4 / 4 | 42 · B03 | Simpan progres 42 · B05 |
| Minggu 83 | M4 | [SCP-0042](../specs/mandor-build/0001-build-terisolasi.md) | 42 · B05 (3/3) Periksa ulang HEAD dan tautkan hasil ke draft<br>42 · B06 Uji urutan terbalik, timeout dan pencabutan akses<br>42 · B07 Terbitkan panduan build | asal build, versi draft dan metrik tersimpan<br>hasil lama ditahan meski digest sama<br>prosedur fallback CI eksternal | 4 / 4 | Lanjutan 42 · B05 | Bukti lengkap dan uji lokal lulus |
| Minggu 84 | M4 | [SCP-0043](../specs/mandor-manager/0010-persetujuan-produksi.md) | 43 · B01 Migrasikan permintaan dan token<br>43 · B02 Ikat permintaan pada target, asal dan pengusul manusia<br>43 · B03 (1/3) Validasi pemilik, pemeriksa, MFA dan masa berlaku | kunci keputusan final unik<br>identitas build dan pemilik dapat ditelusuri | 4 / 4 | SCP-0041 | Simpan progres 43 · B03 |
| Minggu 85 | M4 | [SCP-0043](../specs/mandor-manager/0010-persetujuan-produksi.md) | 43 · B03 (2/3 dan 3/3) Validasi pemilik, pemeriksa, MFA dan masa berlaku<br>43 · B04 Segarkan preview dan periksa HEAD sebelum konsumsi | pemilik token pengusul ditolak<br>satu persetujuan untuk satu rilis yang cocok | 4 / 4 | Lanjutan 43 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 86 | M4 | [SCP-0043](../specs/mandor-manager/0010-persetujuan-produksi.md) | 43 · B05 Batasi token CLI dan revoke<br>43 · B06 Uji keputusan serentak, revoke dan perubahan SHA | otomasi terikat scope<br>izin usang dan persetujuan sendiri ditolak | 4 / 4 | 43 · B04 | Bukti lengkap dan uji lokal lulus |
| Minggu 87 | M4 | [SCP-0043](../specs/mandor-manager/0010-persetujuan-produksi.md)<br>[SCP-0044](../specs/mandor-gateway/0004-dua-gateway.md) | 43 · B07 Dokumentasikan kebijakan produksi<br>44 · B01 Migrasikan bukti anggota dan isolasi<br>44 · B02 Hubungkan dua Gateway dan LB | panduan pengusul dan pemeriksa<br>daftar wajib per snapshot<br>kesiapan tervalidasi sebelum masuk | 4 / 4 | 43 · B06 | Bukti lengkap dan uji lokal lulus |
| Minggu 88 | M4 | [SCP-0044](../specs/mandor-gateway/0004-dua-gateway.md) | 44 · B03 Bekukan drain dan pulihkan snapshot<br>44 · B04 Dukung aliran panjang dan reconnect | port tertahan hingga aman<br>klien SSE dan WebSocket pulih | 4 / 4 | 44 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 89 | M4 | [SCP-0044](../specs/mandor-gateway/0004-dua-gateway.md)<br>[SCP-0045](../specs/mandor-manager/0011-pembaruan-sertifikat.md) | 44 · B05 Latih kehilangan anggota dan LB<br>44 · B06 Terbitkan prosedur isolasi<br>45 · B01 (1/2) Simpan intent, profil dan kunci order per domain | rekaman ACK serta putus paksa<br>panduan kembali ke kelompok | 4 / 4 | 44 · B04 | Simpan progres 45 · B01 |
| Minggu 90 | M4 | [SCP-0045](../specs/mandor-manager/0011-pembaruan-sertifikat.md) | 45 · B01 (2/2) Simpan intent, profil dan kunci order per domain<br>45 · B02 Sebarkan challenge sesuai profil ke dua Gateway<br>45 · B03 (1/2) Verifikasi profil dan aktifkan hasil renewal | satu order aktif termasuk saat hasil belum pasti<br>seluruh ACK cocok sebelum validasi | 4 / 4 | Lanjutan 45 · B01 | Simpan progres 45 · B03 |
| Minggu 91 | M4 | [SCP-0045](../specs/mandor-manager/0011-pembaruan-sertifikat.md) | 45 · B03 (2/2) Verifikasi profil dan aktifkan hasil renewal<br>45 · B04 Uji respons hilang, profil silang dan kegagalan CA | pasangan sah serta jadwal berikutnya<br>tanpa order ganda, pasangan sah tetap aktif | 4 / 4 | Lanjutan 45 · B03 | Bukti lengkap dan uji lokal lulus |

### Minggu 92 sampai 104

| Minggu | Fase | Scope dan spec | Tugas berurutan | Output yang dapat didemokan | HO | Dependensi awal | Kriteria keluar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Minggu 92 | M4 | [SCP-0045](../specs/mandor-manager/0011-pembaruan-sertifikat.md)<br>[SCP-0046](../specs/mandor-manager/0012-operasi-terjadwal.md) | 45 · B05 Dokumentasikan rekonsiliasi dan transisi CA<br>46 · B01 Migrasikan jadwal serta pengiriman<br>46 · B02 Klaim atomik dan cek ulang jendela tiap slot | panduan profil dan pemulihan order<br>kunci pemicu dan delivery unik<br>pembatalan dan batas waktu dihormati | 4 / 4 | 45 · B04 | Bukti lengkap dan uji lokal lulus |
| Minggu 93 | M4 | [SCP-0046](../specs/mandor-manager/0012-operasi-terjadwal.md) | 46 · B03 Otomatiskan retensi terukur<br>46 · B04 Ekspor telemetri dan webhook | laporan pemangkasan per kelas<br>insiden hingga pulih terlacak | 4 / 4 | 46 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 94 | M4 | [SCP-0046](../specs/mandor-manager/0012-operasi-terjadwal.md)<br>[SCP-0047](../specs/_root/0008-pemulihan-titik-waktu.md) | 46 · B05 Uji balapan klaim, habis waktu dan putus Collector<br>46 · B06 Tinjau kebijakan dan panduan jadwal<br>47 · B01 Siapkan salinan dasar mingguan serta retensi | slot tertahan, heartbeat dan notifikasi terjaga<br>panduan notifikasi dan perawatan<br>arsip terenkripsi di lokasi kedua | 4 / 4 | 46 · B04 | Bukti lengkap dan uji lokal lulus |
| Minggu 95 | M4 | [SCP-0047](../specs/_root/0008-pemulihan-titik-waktu.md) | 47 · B02 Arsipkan WAL dan tulis penanda setiap menit<br>47 · B03 Pulihkan ke target dan titik terbaru | rantai WAL, penanda dan alarm teruji<br>dua hasil marker terpisah | 4 / 4 | 47 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 96 | M4 | [SCP-0047](../specs/_root/0008-pemulihan-titik-waktu.md)<br>[SCP-0048](../specs/mandor-console/0006-integrasi-produksi.md) | 47 · B04 Uji putus rantai dan rekonsiliasi<br>47 · B05 Rekam simulasi dan jadwal bulanan<br>48 · B01 Perluas pembacaan SDK dan integrasi | penahanan aman saat data kurang<br>laporan RPO dan RTO<br>event Git terhubung dengan build | 4 / 4 | 47 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 97 | M4 | [SCP-0048](../specs/mandor-console/0006-integrasi-produksi.md) | 48 · B02 Tampilkan asal, pemilik dan keputusan promosi<br>48 · B03 Bedakan drain tertahan dan order CA tak pasti | identitas dua manusia dan sumber terlihat<br>status trafik dan jalur pemulihan terlihat | 4 / 4 | 48 · B01 | Bukti lengkap dan uji lokal lulus |
| Minggu 98 | M4 | [SCP-0048](../specs/mandor-console/0006-integrasi-produksi.md) | 48 · B04 Rangkai notifikasi dan bukti restore<br>48 · B05 Uji izin dan pergantian SHA pada build nyata<br>48 · B06 Rekam alur pemulihan | operasi tertaut ke insiden<br>konflik terlihat di tiga lebar dan ditolak Manager<br>panduan pemeriksa produksi | 4 / 4 | 48 · B03 | Bukti lengkap dan uji lokal lulus |
| Minggu 99 | M4 | [SCP-0050](../specs/_root/0009-kapasitas-dan-soak.md) | 50 · B01 Kunci kandidat, profil dan alat ukur<br>50 · B02 Jalankan tiga putaran API dan proxy<br>50 · B03 (1/2) Ukur perubahan rute, rollout dan RSS | identitas kandidat dan profil terukur<br>distribusi latency dibanding kontrol | 4 / 4 | SCP-0048 | Simpan progres 50 · B03 |
| Minggu 100 | M4 | [SCP-0050](../specs/_root/0009-kapasitas-dan-soak.md) | 50 · B03 (2/2) Ukur perubahan rute, rollout dan RSS<br>50 · B04 Mulai observasi dan pantau beban<br>50 · B05 Akhiri setelah 24 jam dan cocokkan bukti<br>50 · B06 (1/2) Koreksi hasil dan tinjau laporan | enam ambang per putaran<br>awal soak tercatat<br>graf antrean serta lease bersih | 4 / 4 | Lanjutan 50 · B03 | Simpan progres 50 · B06 |
| Minggu 101 | M4 | [SCP-0050](../specs/_root/0009-kapasitas-dan-soak.md)<br>[SCP-0049](../specs/docs/0003-panduan-produksi.md) | 50 · B06 (2/2) Koreksi hasil dan tinjau laporan<br>49 · B01 Dokumentasikan HEAD, promosi dan pemilik token<br>49 · B02 Lengkapi panduan order tak pasti, drain dan restore | laporan NFR dan stabilitas lengkap<br>prosedur build dan persetujuan dua orang<br>panduan insiden produksi | 4 / 4 | Lanjutan 50 · B06 | Bukti lengkap dan uji lokal lulus |
| Minggu 102 | M4 | [SCP-0049](../specs/docs/0003-panduan-produksi.md)<br>[SCP-0051](../specs/_root/0010-rilis-produksi/index.md) | 49 · B03 Validasi perintah dan tautan<br>49 · B04 Uji salinan tertutup dan tinjau rilis<br>51 · B01 Bekukan kandidat dan kaitkan bukti<br>51 · B02 (1/3) Ulangi 24 kasus P0 dan empat KPI pilot | referensi kandidat cocok<br>paket Docs sesuai versi<br>peta digest seluruh artefak | 4 / 4 | 49 · B02 | Simpan progres 51 · B02 |
| Minggu 103 | M4 | [SCP-0051](../specs/_root/0010-rilis-produksi/index.md) | 51 · B02 (2/3 dan 3/3) Ulangi 24 kasus P0 dan empat KPI pilot<br>51 · B03 Uji T17 sampai T19 dan verifikasi kecocokan T20 | regresi P0 pada kandidat final<br>hasil produksi, RPO, RTO dan NFR | 4 / 4 | Lanjutan 51 · B02 | Bukti lengkap dan uji lokal lulus |
| Minggu 104 | M4 | [SCP-0051](../specs/_root/0010-rilis-produksi/index.md) | 51 · B04 Latih upgrade dan migrasi balik dengan observasi<br>51 · B05 Uji penghalang rilis dan koreksi temuan | konsumen tunggal dan dua seri 5xx selama satu TTL dan 24 jam<br>putusan yang menolak bukti lama | 4 / 4 | 51 · B03 | Bukti lengkap dan uji lokal lulus |

### Minggu 105

| Minggu | Fase | Scope dan spec | Tugas berurutan | Output yang dapat didemokan | HO | Dependensi awal | Kriteria keluar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Minggu 105 | M4 | [SCP-0051](../specs/_root/0010-rilis-produksi/index.md) | 51 · B06 Tinjau catatan rilis dan mekanisme publikasi | berita acara rilis serta daftar artefak | 1 / 4 | 51 · B05 | Keputusan produksi |

Total 417 HO dari 420 HO kapasitas hingga Minggu 105. Sisa 3 HO di minggu terakhir karena pembulatan, tanpa tambahan lingkup.

## Waktu tunggu dan perhitungan ulang

| Kondisi | Dampak dan penyesuaian |
| --- | --- |
| Kiri gagal pada SCP-0001 | Tahan adapter, readiness dan pemulihan. Lanjutkan TLS dan web di lab terpisah. Ulangi matriks terkait setelah kandidat baru tersedia. Hitung ulang M1 sampai M4 sebelum memilih versi. |
| Pingora gagal pada SCP-0002 | Tahan domain impor, ACK dan multi Gateway. Ukur biaya uji backend TLS berikutnya dengan beban identik. Perbarui jadwal sebelum integrasi Gateway. |
| Angular atau SDK gagal pada SCP-0003 | Ketiga aplikasi dan generator tertahan. Catat peer atau ekspor yang gagal. Setelah matriks baru lulus, hitung ulang biaya wrapper dan regresi tiga target. |
| Migrasi dan observasi | SCP-0040 B03 di Minggu 76 melatih kedua arah. B04 pada hari efektif ketiga dan keempat mengamati dua seri data simulasi selama minimal 24 jam dan satu TTL penuh. Asumsi lab TTL maksimal 24 jam. Pertahankan jalur lama bila TTL aktual lebih panjang. |
| Soak 24 jam | SCP-0050 B04 dimulai hari efektif kedua Minggu 100. B05 berakhir hari ketiga sesudah 24 jam kontinu. HO mencakup penyiapan dan pembacaan, tanpa menambah 24 jam kerja orang. Bila pengamatan terputus mulai ulang. |
| Pilot dan migrasi balik | SCP-0041 B07 berlangsung dari hari efektif kedua sampai hari ketiga Minggu 80. SCP-0051 B04 memakai dua hari pertama Minggu 104. Buktikan penghentian konsumen dan pisahkan 5xx nyata dari sintetis. Mulai observasi pada awal setiap kegiatan dan tutup setelah paling sedikit 24 jam serta satu TTL. Jadwalkan operator siaga saat cutover. Tambah waktu kalender bila jendela belum cukup. |
| Kandidat NFR | SCP-0050 B01 di Minggu 99 mengikat digest binary, Console, konfigurasi, skema dan profil beban pada setiap hasil. SCP-0051 B01 di Minggu 102 memeriksa kecocokan sebelum memakai T20. |
| Pembaruan estimasi | Hitung ulang setelah setiap fase, dua minggu pertama data realisasi, pergantian tim, perubahan versi atau kegagalan yang menyentuh kontrak. Bukti kandidat lama tidak boleh menutupi kegagalan baru. |

## Biaya jika kandidat berubah

Jadwal realistis mencakup satu putaran lengkap per tahap dan pemeriksaan bukti. Pengujian aturan penolakan memakai contoh hasil usang. Perubahan nyata pada kandidat setelah pengujian memerlukan putaran baru. Jangan menjumlahkan rentang konservatif dan biaya koreksi untuk pekerjaan yang sama.

| Gerbang | Pekerjaan yang diulang bila semua hasil sebelumnya gugur | Biaya tambahan terhadap jadwal realistis |
| --- | --- | --- |
| Pilot M3 | SCP-0041 B01 sampai B05. Identitas baru, 24 kasus, empat KPI dan demo gagal lalu pulih. Ulangi penilaian B06 sebelum keputusan. | 9 HO untuk B01 sampai B05. Jika seluruh B06 juga diulang, total 12 HO. |
| Produksi M4 | SCP-0050 B01 sampai B06, termasuk tiga putaran dan soak baru selama 24 jam. Kemudian SCP-0051 B01 sampai B04, termasuk T01 sampai T28, KPI, restore dan pengalihan balik. | 9 + 8 = 17 HO. Jika seluruh B05 pemeriksaan akhir juga diulang, total 19 HO. |

Jika perubahan terjadi di tengah putaran, hitung hanya pekerjaan yang sudah dilakukan dan harus dikerjakan lagi. Gunakan sisa alokasi pemeriksaan untuk penilaian ulang bila cukup. Tambahkan waktu perbaikan yang melampaui alokasi dan waktu tunggu nyata secara terpisah. Contohnya, satu pengulangan penuh M3 sebesar 12 HO menggeser target pilot dari minggu 80 ke 83 dan produksi dari minggu 105 ke 108 bila faktor lain tetap.
