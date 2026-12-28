# Scope: _root · backlog

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

Tinjau permintaan tambahan dengan bukti T29 dan T30 serta hasil pilot. P2 tidak mengubah dukungan v1 yang terbatas pada aplikasi HTTP stateless.

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 52 | Impor Compose parsial · `SCP-0052` | Deferred · P2 | planned |
| 53 | Canary berbobot · `SCP-0053` | Deferred · P2 | planned |
| 54 | Autoscaling · `SCP-0054` | Deferred · P2 | planned |
| 55 | Manager dengan ketersediaan tinggi · `SCP-0055` | Deferred · P2 | planned |
| 56 | Penyimpanan terdistribusi · `SCP-0056` | Deferred · P2 | planned |
| 57 | Host build tambahan · `SCP-0057` | Deferred · P2 | planned |
| 58 | Gateway internal lintas lokasi · `SCP-0058` | Deferred · P2 | planned |

## Deferred

<a id="scp-0052"></a>

### 52. Impor Compose parsial · planned · needs a decision

Menilai konversi layanan yang memiliki padanan.

**Done when:** Contoh tanpa padanan menghasilkan daftar pengecualian sebelum impor.

`SCP-0052` · Deferred · P2 · Dependensi [SCP-0041](operasi.md#scp-0041) · PRD 02, 32 · Area sasaran `contracts/schema/` · Needs spec: yes (setelah keputusan produk)

- [ ] Design it (spec): `/architect SCP-0052 Impor Compose parsial`

<a id="scp-0053"></a>

### 53. Canary berbobot · planned · needs a decision

Membatasi paparan awal revisi.

**Done when:** Distribusi terukur mengikuti bobot dan dapat dikembalikan.

`SCP-0053` · Deferred · P2 · Dependensi [SCP-0041](operasi.md#scp-0041) · PRD 02 · Area sasaran `crates/mandor-gateway/` · Needs spec: yes (setelah keputusan produk)

- [ ] Design it (spec): `/architect SCP-0053 Canary berbobot`

<a id="scp-0054"></a>

### 54. Autoscaling · planned · needs a decision

Menyesuaikan jumlah replica mengikuti beban.

**Done when:** Batas dan jeda perubahan terbukti mencegah fluktuasi berlebih.

`SCP-0054` · Deferred · P2 · Dependensi [SCP-0041](operasi.md#scp-0041) · PRD 02 · Area sasaran `crates/mandor-scheduler/` · Needs spec: yes (setelah keputusan produk)

- [ ] Design it (spec): `/architect SCP-0054 Autoscaling`

<a id="scp-0055"></a>

### 55. Manager dengan ketersediaan tinggi · planned · needs a decision

Memulihkan kendali saat satu pengelola gagal.

**Done when:** Hanya satu penulis efektif selama pergantian pemimpin.

`SCP-0055` · Deferred · P2 · Dependensi [SCP-0041](operasi.md#scp-0041) · PRD 02, 32 · Area sasaran `crates/mandor-manager/` · Needs spec: yes (setelah keputusan produk)

- [ ] Design it (spec): `/architect SCP-0055 Manager dengan ketersediaan tinggi`

<a id="scp-0056"></a>

### 56. Penyimpanan terdistribusi · planned · needs a decision

Melindungi volume ketika host hilang.

**Done when:** Pemulihan dan pencegahan dua penulis terbukti pada jenis data sasaran.

`SCP-0056` · Deferred · P2 · Dependensi [SCP-0041](operasi.md#scp-0041) · PRD 02, 32 · Area sasaran `crates/mandor-store/` · Needs spec: yes (setelah keputusan produk)

- [ ] Design it (spec): `/architect SCP-0056 Penyimpanan terdistribusi`

<a id="scp-0057"></a>

### 57. Host build tambahan · planned · needs a decision

Menambah kapasitas bila waktu antre terbukti menghambat rilis.

**Done when:** Dua host berbagi antrean tanpa menggandakan publikasi.

`SCP-0057` · Deferred · P2 · Dependensi [SCP-0041](operasi.md#scp-0041), [SCP-0042](../mandor-build/scope.md#scp-0042) · PRD 32 · Area sasaran `crates/mandor-build/` · Needs spec: yes (setelah keputusan produk)

- [ ] Design it (spec): `/architect SCP-0057 Host build tambahan`

<a id="scp-0058"></a>

### 58. Gateway internal lintas lokasi · planned · needs a decision

Melayani zona privat terpisah bila pilot membuktikan kebutuhan.

**Done when:** Uji putus tautan menjaga isolasi rute tiap lokasi.

`SCP-0058` · Deferred · P2 · Dependensi [SCP-0041](operasi.md#scp-0041) · PRD 32 · Area sasaran `crates/mandor-gateway/` · Needs spec: yes (setelah keputusan produk)

- [ ] Design it (spec): `/architect SCP-0058 Gateway internal lintas lokasi`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
