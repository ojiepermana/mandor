# Scope: _root

Hasil bersama lintas workspace. [Kembali ke indeks](../index.md).

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

| Area | Aktif | Ditunda | Status |
| --- | --- | --- | --- |
| [_root/fondasi.md](fondasi.md) | 5 | 0 | in-progress |
| [_root/operasi.md](operasi.md) | 7 | 0 | in-progress |
| [_root/backlog.md](backlog.md) | 0 | 7 | planned |

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 59 | [Mengukur diagnosis awal dan memilih calon pilot](fondasi.md#scp-0059) · `SCP-0059` | M0 · P0 | in-progress |
| 3 | [Membuktikan komponen web dan generator SDK kompatibel](fondasi.md#scp-0003) · `SCP-0003` | M0 · P0 | in-progress |
| 60 | [Menguji diagnosis rilis campuran di lab](fondasi.md#scp-0060) · `SCP-0060` | M0b · P0 | in-progress |
| 4 | [Membangun satu binary dan tiga aplikasi terpisah](fondasi.md#scp-0004) · `SCP-0004` | M1 · P0 | in-progress |
| 5 | [Menolak perubahan yang melanggar standar proyek](fondasi.md#scp-0005) · `SCP-0005` | M1 · P0 | in-progress |
| 35 | [Memulihkan backup harian dan meningkatkan versi bertahap](operasi.md#scp-0035) · `SCP-0035` | M3 · P0 | in-progress |
| 39 | [Menerbitkan artefak sesuai dampak perubahan](operasi.md#scp-0039) · `SCP-0039` | M3 · P0 | in-progress |
| 40 | [Melatih pengalihan satu aplikasi dan jalur kembali](operasi.md#scp-0040) · `SCP-0040` | M3 · P0 | in-progress |
| 41 | [Menerima pilot satu API ERP berisiko rendah](operasi.md#scp-0041) · `SCP-0041` | M3 · P0 | in-progress |
| 47 | [Memulihkan data Manager ke titik waktu pilihan](operasi.md#scp-0047) · `SCP-0047` | M4 · P1 | in-progress |
| 50 | [Mengukur enam target layanan dan stabilitas 24 jam](operasi.md#scp-0050) · `SCP-0050` | M4 · P1 | in-progress |
| 51 | [Memutuskan rilis produksi berdasarkan bukti lengkap](operasi.md#scp-0051) · `SCP-0051` | M4 · P1 | in-progress |
| 52 | [Impor Compose parsial](backlog.md#scp-0052) · `SCP-0052` | Deferred · P2 | planned |
| 53 | [Canary berbobot](backlog.md#scp-0053) · `SCP-0053` | Deferred · P2 | planned |
| 54 | [Autoscaling](backlog.md#scp-0054) · `SCP-0054` | Deferred · P2 | planned |
| 55 | [Manager dengan ketersediaan tinggi](backlog.md#scp-0055) · `SCP-0055` | Deferred · P2 | planned |
| 56 | [Penyimpanan terdistribusi](backlog.md#scp-0056) · `SCP-0056` | Deferred · P2 | planned |
| 57 | [Host build tambahan](backlog.md#scp-0057) · `SCP-0057` | Deferred · P2 | planned |
| 58 | [Gateway internal lintas lokasi](backlog.md#scp-0058) · `SCP-0058` | Deferred · P2 | planned |

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
