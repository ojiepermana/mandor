# Scope: Mandor

Operator dapat menentukan revisi yang menjawab pengguna, menjelaskan gangguan dan memilih langkah aman dari Console atau CLI tanpa SSH. Dari 60 hasil, 43 masuk pilot, 10 melengkapi produksi dan 7 menunggu keputusan baru. Belum ada produk yang dibangun.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../prd.md).

Mulai dengan [baseline operator](_root/fondasi.md#scp-0059) dan lanjutkan ke [prototipe diagnosis](_root/fondasi.md#scp-0060) setelah baseline manusia dan ketiga matriks M0 lulus. Sesi QA AI terpisah dari pembuat meninjau kesetaraan dan membekukan paket B02 khusus eksplorasi M0 dan M0b. Setelah B03, QA AI menilai hasil privat sesuai rubrik beku. Sebelum setiap T29 di M3 dan M4, QA manusia independen wajib mengesahkan protokol dan pasangan baru. Pengesahan AI eksploratif tidak berlaku untuk penerimaan atau klaim 10×. Validasi trafik nyata berada di [SCP-0041 B06](_root/operasi.md#scp-0041) sebelum pengalihan. Gunakan [urutan kerja](../plan/development-plan.md) untuk memilih tugas berikutnya, [jadwal](../plan/timeline.md) untuk melihat kapasitas dan [peta penerimaan](../plan/traceability.md) untuk menelusuri bukti. [Progres](../plan/progress.md) menyimpan keputusan dan prasyarat eksekusi.

## Workspace

| Area | Aktif | Ditunda | Status |
| --- | --- | --- | --- |
| [mandor-runtime-kiri/scope.md](mandor-runtime-kiri/scope.md) | 1 | 0 | done |
| [mandor-gateway/scope.md](mandor-gateway/scope.md) | 4 | 0 | in-progress |
| [_root/index.md](_root/index.md) | 12 | 7 | in-progress, planned |
| [mandor-core/scope.md](mandor-core/scope.md) | 1 | 0 | in-progress |
| [mandor-store/scope.md](mandor-store/scope.md) | 1 | 0 | in-progress |
| [mandor-contracts/scope.md](mandor-contracts/scope.md) | 1 | 0 | in-progress |
| [brand/scope.md](brand/scope.md) | 1 | 0 | in-progress |
| [mandor/scope.md](mandor/scope.md) | 1 | 0 | in-progress |
| [mandor-manager/scope.md](mandor-manager/scope.md) | 12 | 0 | in-progress |
| [mandor-cli/scope.md](mandor-cli/scope.md) | 2 | 0 | in-progress |
| [mandor-agent/scope.md](mandor-agent/scope.md) | 3 | 0 | in-progress |
| [mandor-console/scope.md](mandor-console/scope.md) | 6 | 0 | in-progress |
| [website/scope.md](website/scope.md) | 2 | 0 | in-progress |
| [docs/scope.md](docs/scope.md) | 3 | 0 | in-progress |
| [mandor-jobs/scope.md](mandor-jobs/scope.md) | 1 | 0 | in-progress |
| [mandor-scheduler/scope.md](mandor-scheduler/scope.md) | 1 | 0 | in-progress |
| [mandor-build/scope.md](mandor-build/scope.md) | 1 | 0 | in-progress |

## At a glance

Baris mengikuti urutan pelaksanaan. Kolom `#` menyimpan nomor awal agar tautan dan ID tetap stabil.

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 59 | [Mengukur diagnosis awal di lab sintetis](_root/fondasi.md#scp-0059) · `SCP-0059` | M0 · P0 | in-progress |
| 1 | [Membuktikan pemulihan container pada Worker Linux](mandor-runtime-kiri/scope.md#scp-0001) · `SCP-0001` | M0 · P0 | done |
| 2 | [Mengganti sertifikat satu dari dua domain saat trafik aktif](mandor-gateway/scope.md#scp-0002) · `SCP-0002` | M0 · P0 | done |
| 3 | [Membuktikan komponen web dan generator SDK kompatibel](_root/fondasi.md#scp-0003) · `SCP-0003` | M0 · P0 | done |
| 60 | [Menguji diagnosis rilis campuran di lab](_root/fondasi.md#scp-0060) · `SCP-0060` | M0b · P0 | in-progress |
| 4 | [Membangun satu binary dan tiga aplikasi terpisah](_root/fondasi.md#scp-0004) · `SCP-0004` | M1 · P0 | in-progress |
| 5 | [Menolak perubahan yang melanggar standar proyek](_root/fondasi.md#scp-0005) · `SCP-0005` | M1 · P0 | in-progress |
| 6 | [Memvalidasi satu manifest layanan bersama](mandor-core/scope.md#scp-0006) · `SCP-0006` | M1 · P0 | in-progress |
| 8 | [Menyamakan kontrak klien dan node](mandor-contracts/scope.md#scp-0008) · `SCP-0008` | M1 · P0 | in-progress |
| 7 | [Menjaga satu tujuan dan bukti lokal yang tahan restart](mandor-store/scope.md#scp-0007) · `SCP-0007` | M1 · P0 | in-progress |
| 9 | [Menyatukan tema dan aksesibilitas tiga aplikasi](brand/scope.md#scp-0009) · `SCP-0009` | M1 · P0 | in-progress |
| 10 | [Menyiapkan instalasi privat yang dapat diulang](mandor/scope.md#scp-0010) · `SCP-0010` | M1 · P0 | in-progress |
| 11 | [Membatasi sesi dan perubahan sesuai peran](mandor-manager/scope.md#scp-0011) · `SCP-0011` | M1 · P0 | in-progress |
| 12 | [Memilih instalasi dan memeriksa Worker lewat terminal](mandor-cli/scope.md#scp-0012) · `SCP-0012` | M1 · P0 | in-progress |
| 13 | [Mendaftarkan dua Worker dengan identitas terpisah](mandor-manager/scope.md#scp-0013) · `SCP-0013` | M1 · P0 | in-progress |
| 14 | [Menjalankan satu replica contoh pada host pilihan](mandor-agent/scope.md#scp-0014) · `SCP-0014` | M1 · P0 | in-progress |
| 15 | [Melihat dua Worker dan membedakan Running dari Ready](mandor-console/scope.md#scp-0015) · `SCP-0015` | M1 · P0 | in-progress |
| 18 | [Mengunci digest dari draft proyek](mandor-manager/scope.md#scp-0018) · `SCP-0018` | M2 · P0 | in-progress |
| 20 | [Memulihkan job tanpa mengulangi efek](mandor-jobs/scope.md#scp-0020) · `SCP-0020` | M2 · P0 | in-progress |
| 21 | [Memesan slot dan port secara atomik](mandor-scheduler/scope.md#scp-0021) · `SCP-0021` | M2 · P0 | in-progress |
| 19 | [Memasang versi secret khusus assignment](mandor-manager/scope.md#scp-0019) · `SCP-0019` | M2 · P0 | in-progress |
| 22 | [Menyediakan dua endpoint privat terverifikasi](mandor-agent/scope.md#scp-0022) · `SCP-0022` | M2 · P0 | in-progress |
| 23 | [Mengaktifkan rute privat dan publik secara atomik](mandor-gateway/scope.md#scp-0023) · `SCP-0023` | M2 · P0 | in-progress |
| 24 | [Melayani HTTPS dengan sertifikat impor](mandor-gateway/scope.md#scp-0024) · `SCP-0024` | M2 · P0 | in-progress |
| 25 | [Menyelesaikan rilis dua slot setelah bukti trafik](mandor-manager/scope.md#scp-0025) · `SCP-0025` | M2 · P0 | in-progress |
| 26 | [Merilis dari terminal dan melanjutkan pemantauan](mandor-cli/scope.md#scp-0026) · `SCP-0026` | M2 · P0 | in-progress |
| 27 | [Membuat layanan sampai pratinjau dampak](mandor-console/scope.md#scp-0027) · `SCP-0027` | M2 · P0 | in-progress |
| 28 | [Membuktikan rilis HTTPS yang sama di dua antarmuka](mandor-console/scope.md#scp-0028) · `SCP-0028` | M2 · P0 | in-progress |
| 29 | [Mengembalikan revisi sehat setelah kegagalan sebagian](mandor-manager/scope.md#scp-0029) · `SCP-0029` | M3 · P0 | in-progress |
| 31 | [Pulih dari crash dan putus kendali tanpa duplikasi](mandor-agent/scope.md#scp-0031) · `SCP-0031` | M3 · P0 | in-progress |
| 30 | [Mempromosikan digest, mengubah skala dan menghapus layanan](mandor-manager/scope.md#scp-0030) · `SCP-0030` | M3 · P0 | in-progress |
| 32 | [Mengosongkan Worker setelah kapasitas terbukti](mandor-manager/scope.md#scp-0032) · `SCP-0032` | M3 · P0 | in-progress |
| 33 | [Menelusuri insiden lewat log dan metrik terbatas](mandor-manager/scope.md#scp-0033) · `SCP-0033` | M3 · P0 | in-progress |
| 35 | [Memulihkan backup harian dan meningkatkan versi bertahap](_root/operasi.md#scp-0035) · `SCP-0035` | M3 · P0 | in-progress |
| 34 | [Mendiagnosis rilis dan menjalankan perawatan melalui Console](mandor-console/scope.md#scp-0034) · `SCP-0034` | M3 · P0 | in-progress |
| 36 | [Mengelola izin dan mengekspor audit tersaring](mandor-console/scope.md#scp-0036) · `SCP-0036` | M3 · P0 | in-progress |
| 17 | [Membuka panduan awal sesuai versi](docs/scope.md#scp-0017) · `SCP-0017` | M3 · P0 | in-progress |
| 16 | [Membuka beranda dan tautan instalasi secara statis](website/scope.md#scp-0016) · `SCP-0016` | M3 · P0 | in-progress |
| 37 | [Menemukan dan mengikuti panduan pemulihan dari Console](docs/scope.md#scp-0037) · `SCP-0037` | M3 · P0 | in-progress |
| 38 | [Menampilkan fitur, arsitektur, unduhan dan riwayat versi](website/scope.md#scp-0038) · `SCP-0038` | M3 · P0 | in-progress |
| 39 | [Menerbitkan artefak sesuai dampak perubahan](_root/operasi.md#scp-0039) · `SCP-0039` | M3 · P0 | in-progress |
| 40 | [Melatih pengalihan satu aplikasi dan jalur kembali](_root/operasi.md#scp-0040) · `SCP-0040` | M3 · P0 | in-progress |
| 41 | [Menerima pilot satu API ERP berisiko rendah](_root/operasi.md#scp-0041) · `SCP-0041` | M3 · P0 | in-progress |
| 42 | [Menghasilkan digest dari satu commit tepercaya](mandor-build/scope.md#scp-0042) · `SCP-0042` | M4 · P1 | in-progress |
| 43 | [Menahan perubahan produksi sampai disetujui pemeriksa kedua](mandor-manager/scope.md#scp-0043) · `SCP-0043` | M4 · P1 | in-progress |
| 44 | [Melayani koneksi panjang melalui dua Gateway](mandor-gateway/scope.md#scp-0044) · `SCP-0044` | M4 · P1 | in-progress |
| 45 | [Memperbarui sertifikat otomatis di semua Gateway](mandor-manager/scope.md#scp-0045) · `SCP-0045` | M4 · P1 | in-progress |
| 46 | [Menjadwalkan drain dan mengirim peringatan terdeduplikasi](mandor-manager/scope.md#scp-0046) · `SCP-0046` | M4 · P1 | in-progress |
| 47 | [Memulihkan data Manager ke titik waktu pilihan](_root/operasi.md#scp-0047) · `SCP-0047` | M4 · P1 | in-progress |
| 48 | [Memeriksa build dan menyetujui promosi dari Console](mandor-console/scope.md#scp-0048) · `SCP-0048` | M4 · P1 | in-progress |
| 50 | [Mengukur enam target layanan dan stabilitas 24 jam](_root/operasi.md#scp-0050) · `SCP-0050` | M4 · P1 | in-progress |
| 49 | [Menyediakan panduan operasi produksi dan salinan tertutup](docs/scope.md#scp-0049) · `SCP-0049` | M4 · P1 | in-progress |
| 51 | [Memutuskan rilis produksi berdasarkan bukti lengkap](_root/operasi.md#scp-0051) · `SCP-0051` | M4 · P1 | in-progress |
| 52 | [Impor Compose parsial](_root/backlog.md#scp-0052) · `SCP-0052` | Deferred · P2 | planned |
| 53 | [Canary berbobot](_root/backlog.md#scp-0053) · `SCP-0053` | Deferred · P2 | planned |
| 54 | [Autoscaling](_root/backlog.md#scp-0054) · `SCP-0054` | Deferred · P2 | planned |
| 55 | [Manager dengan ketersediaan tinggi](_root/backlog.md#scp-0055) · `SCP-0055` | Deferred · P2 | planned |
| 56 | [Penyimpanan terdistribusi](_root/backlog.md#scp-0056) · `SCP-0056` | Deferred · P2 | planned |
| 57 | [Host build tambahan](_root/backlog.md#scp-0057) · `SCP-0057` | Deferred · P2 | planned |
| 58 | [Gateway internal lintas lokasi](_root/backlog.md#scp-0058) · `SCP-0058` | Deferred · P2 | planned |

## Urutan dan batas

Urutan awal ialah SCP-0059 untuk baseline operator, SCP-0001 sampai 0003 untuk kompatibilitas dan SCP-0060 untuk prototipe M0b. Fondasi M1 menunggu keputusan aman. M2 menghubungkan HTTPS, uji bisnis, trafik per revisi dan status rollback. M3 melengkapi kedua situs, lalu menguji 26 kasus dan 10 KPI. M4 mengulangnya dalam 30 kasus dan mengukur NFR.

Satu organisasi, host tepercaya dan aplikasi HTTP stateless membatasi v1. Penagihan, pelacakan pemasaran dan terjemahan tambahan tidak dibutuhkan PRD. Terminal root melalui web, volume otomatis, host tak tepercaya dan tiruan lengkap platform asal berada di luar cakupan.

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
