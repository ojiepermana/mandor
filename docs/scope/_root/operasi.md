# Scope: _root · operasi

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 35 | Memulihkan backup harian dan meningkatkan versi bertahap · `SCP-0035` | M3 · P0 | in-progress |
| 39 | Menerbitkan artefak sesuai dampak perubahan · `SCP-0039` | M3 · P0 | in-progress |
| 40 | Melatih pengalihan satu aplikasi dan jalur kembali · `SCP-0040` | M3 · P0 | in-progress |
| 41 | Menerima pilot satu API ERP berisiko rendah · `SCP-0041` | M3 · P0 | in-progress |
| 47 | Memulihkan data Manager ke titik waktu pilihan · `SCP-0047` | M4 · P1 | in-progress |
| 50 | Mengukur enam target layanan dan stabilitas 24 jam · `SCP-0050` | M4 · P1 | in-progress |
| 51 | Memutuskan rilis produksi berdasarkan bukti lengkap · `SCP-0051` | M4 · P1 | in-progress |

## M3

<a id="scp-0035"></a>

### 35. Memulihkan backup harian dan meningkatkan versi bertahap · in-progress

Melindungi data kendali serta aplikasi yang lebih baru dari backup.

**Done when:** Restore memakai epoch lebih tinggi meski satu node absen. Node lama wajib sinkron penuh dan upgrade menjaga kompatibilitas dua versi.

`SCP-0035` · M3 · P0 · Dependensi [SCP-0031](../mandor-agent/scope.md#scp-0031), [SCP-0033](../mandor-manager/scope.md#scp-0033) · PRD 22, 26, 27, DR-01, DR-02, UPG-01, RPC-03 · Area sasaran `migrations/`, `deploy/`, `tests/failure/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0035 Memulihkan backup harian dan meningkatkan versi bertahap` · [docs/specs/_root/0004-backup-dan-upgrade/index.md](../../specs/_root/0004-backup-dan-upgrade/index.md)
- [ ] Build it: `/develop SCP-0035 Memulihkan backup harian dan meningkatkan versi bertahap`
  - [ ] Backup pulih dengan epoch baru dan satu penulis walau node absen (AC-1)
  - [ ] Upgrade kompatibel dua versi dan kegagalan penghitung tertahan (AC-2)
  - [ ] Waktu dan prosedur pemulihan terdokumentasi (AC-3)
- [ ] Verify it: `/check verify SCP-0035 Memulihkan backup harian dan meningkatkan versi bertahap`
- [ ] Test it: `/test SCP-0035 Memulihkan backup harian dan meningkatkan versi bertahap`
- [ ] Review it: `/check review SCP-0035 Memulihkan backup harian dan meningkatkan versi bertahap`
- [ ] Document it: `/document SCP-0035 Memulihkan backup harian dan meningkatkan versi bertahap`

<a id="scp-0039"></a>

### 39. Menerbitkan artefak sesuai dampak perubahan · in-progress

Mencegah perubahan konten mengubah instalasi privat.

**Done when:** Perubahan artikel hanya menerbitkan Docs dan perubahan skema menguji semua konsumen terkait.

`SCP-0039` · M3 · P0 · Dependensi [SCP-0036](../mandor-console/scope.md#scp-0036), [SCP-0037](../docs/scope.md#scp-0037), [SCP-0038](../website/scope.md#scp-0038) · PRD 19, 31, REPO-02, REPO-03, REPO-04, UI-00A · Area sasaran `.github/workflows/`, `scripts/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0039 Menerbitkan artefak sesuai dampak perubahan` · [docs/specs/_root/0005-artefak-terpisah.md](../../specs/_root/0005-artefak-terpisah.md)
- [ ] Build it: `/develop SCP-0039 Menerbitkan artefak sesuai dampak perubahan`
  - [ ] Matriks pemicu per path serta manifest setelah checksum tersedia (AC-1)
  - [ ] Jejak T27 dan T28 (AC-2)
  - [ ] Prosedur penerbitan dan pembatalan (AC-3)
- [ ] Verify it: `/check verify SCP-0039 Menerbitkan artefak sesuai dampak perubahan`
- [ ] Test it: `/test SCP-0039 Menerbitkan artefak sesuai dampak perubahan`
- [ ] Review it: `/check review SCP-0039 Menerbitkan artefak sesuai dampak perubahan`
- [ ] Document it: `/document SCP-0039 Menerbitkan artefak sesuai dampak perubahan`

<a id="scp-0040"></a>

### 40. Melatih pengalihan satu aplikasi dan jalur kembali · in-progress

Verifikasi ulang volume trafik SCP-0059 dan bukti pemilik ERP sebelum menetapkan kelayakan.

Membuktikan kecocokan layanan tanpa mengambil alih instalasi asal.

**Done when:** Kedua arah membuktikan satu konsumen aktif dan rasio 5xx terpisah. Jalur lama tetap tersedia minimal 24 jam dan satu TTL penuh.

`SCP-0040` · M3 · P0 · Dependensi [SCP-0032](../mandor-manager/scope.md#scp-0032), [SCP-0035](operasi.md#scp-0035), [SCP-0037](../docs/scope.md#scp-0037) · PRD 27, 32, MIG-01, MIG-02 · Area sasaran `tests/e2e/`, `docs/engineering/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0040 Melatih pengalihan satu aplikasi dan jalur kembali` · [docs/specs/_root/0006-migrasi-percontohan.md](../../specs/_root/0006-migrasi-percontohan.md)
- [ ] Build it: `/develop SCP-0040 Melatih pengalihan satu aplikasi dan jalur kembali`
  - [ ] Transaksi setara dan satu konsumen aktif di kedua arah (AC-1)
  - [ ] Pengamatan satu TTL dan 24 jam memisahkan rasio dua kelas trafik (AC-2)
  - [ ] Prosedur pengalihan dan keputusan pemilik tercatat (AC-3)
- [ ] Verify it: `/check verify SCP-0040 Melatih pengalihan satu aplikasi dan jalur kembali`
- [ ] Test it: `/test SCP-0040 Melatih pengalihan satu aplikasi dan jalur kembali`
- [ ] Review it: `/check review SCP-0040 Melatih pengalihan satu aplikasi dan jalur kembali`
- [ ] Document it: `/document SCP-0040 Melatih pengalihan satu aplikasi dan jalur kembali`

<a id="scp-0041"></a>

### 41. Menerima pilot satu API ERP berisiko rendah · in-progress

Mengumpulkan bukti operasi normal dan gagal di Linux sasaran.

**Done when:** Satu kandidat lulus 26 kasus P0, 10 KPI dan demo gagal lalu pulih. Pemilik ERP memastikan sampel nyata cukup sebelum pengalihan dan menyetujui pilot setelah bukti pengalihan lengkap.

`SCP-0041` · M3 · P0 · Dependensi [SCP-0039](operasi.md#scp-0039), [SCP-0040](operasi.md#scp-0040) · PRD DX-01, DX-02, MIG-02, 01, 02, 25, 27, 29, 30, 31, 32 · Area sasaran `tests/contract/`, `tests/e2e/`, `tests/failure/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0041 Menerima pilot satu API ERP berisiko rendah` · [docs/specs/_root/0007-pilot-internal/index.md](../../specs/_root/0007-pilot-internal/index.md)
- [ ] Build it: `/develop SCP-0041 Menerima pilot satu API ERP berisiko rendah`
  - [ ] Seluruh 26 kasus lulus untuk satu kandidat (AC-1)
  - [ ] 10 KPI, demo gagal pulih dan aturan pengulangan penuh terbukti (AC-2)
  - [ ] B06 menolak bukti campuran dan memeriksa [profil ERP](../../engineering/scp-0041-b06.md) serta kecukupan sampel nyata. B07 memerlukan izin pengalihan dan catatan keputusan pilot (AC-3)
- [ ] Verify it: `/check verify SCP-0041 Menerima pilot satu API ERP berisiko rendah`
- [ ] Test it: `/test SCP-0041 Menerima pilot satu API ERP berisiko rendah`
- [ ] Review it: `/check review SCP-0041 Menerima pilot satu API ERP berisiko rendah`
- [ ] Document it: `/document SCP-0041 Menerima pilot satu API ERP berisiko rendah`


## M4

<a id="scp-0047"></a>

### 47. Memulihkan data Manager ke titik waktu pilihan · in-progress

Mengukur kehilangan data dan waktu pemulihan pada skala acuan.

**Done when:** Simulasi bulanan membuktikan RPO maksimal 15 menit dan RTO maksimal 60 menit dengan salinan terpisah.

`SCP-0047` · M4 · P1 · Dependensi [SCP-0041](operasi.md#scp-0041) · PRD 26, DR-01, DR-02 · Area sasaran `tests/failure/`, `docs/engineering/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0047 Memulihkan data Manager ke titik waktu pilihan` · [docs/specs/_root/0008-pemulihan-titik-waktu.md](../../specs/_root/0008-pemulihan-titik-waktu.md)
- [ ] Build it: `/develop SCP-0047 Memulihkan data Manager ke titik waktu pilihan`
  - [ ] Backup mingguan, arsip WAL dan penanda setiap menit dapat dipulihkan (AC-1)
  - [ ] Putus rantai menahan mutasi dan memerlukan rekonsiliasi (AC-2)
  - [ ] RPO serta RTO tercatat dalam latihan bulanan (AC-3)
- [ ] Verify it: `/check verify SCP-0047 Memulihkan data Manager ke titik waktu pilihan`
- [ ] Test it: `/test SCP-0047 Memulihkan data Manager ke titik waktu pilihan`
- [ ] Review it: `/check review SCP-0047 Memulihkan data Manager ke titik waktu pilihan`
- [ ] Document it: `/document SCP-0047 Memulihkan data Manager ke titik waktu pilihan`

<a id="scp-0050"></a>

### 50. Mengukur enam target layanan dan stabilitas 24 jam · in-progress

Memberi tim rilis bukti kinerja yang bisa diulang.

**Done when:** Tiga putaran menghasilkan laporan lengkap dan uji 24 jam tidak menunjukkan kebocoran port, antrean tumbuh atau rute liar.

`SCP-0050` · M4 · P1 · Dependensi [SCP-0048](../mandor-console/scope.md#scp-0048) · PRD 28, 30, NFR-01, NFR-02 · Area sasaran `tests/e2e/`, `tests/failure/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0050 Mengukur enam target layanan dan stabilitas 24 jam` · [docs/specs/_root/0009-kapasitas-dan-soak.md](../../specs/_root/0009-kapasitas-dan-soak.md)
- [ ] Build it: `/develop SCP-0050 Mengukur enam target layanan dan stabilitas 24 jam`
  - [ ] Ketiga putaran dan enam ambang memakai satu kandidat serta profil (AC-1)
  - [ ] Rekaman 24 jam kontinu dan pemeriksaan pelepasan tersedia (AC-2)
  - [ ] Laporan NFR dan stabilitas lengkap (AC-3)
- [ ] Verify it: `/check verify SCP-0050 Mengukur enam target layanan dan stabilitas 24 jam`
- [ ] Test it: `/test SCP-0050 Mengukur enam target layanan dan stabilitas 24 jam`
- [ ] Review it: `/check review SCP-0050 Mengukur enam target layanan dan stabilitas 24 jam`
- [ ] Document it: `/document SCP-0050 Mengukur enam target layanan dan stabilitas 24 jam`

<a id="scp-0051"></a>

### 51. Memutuskan rilis produksi berdasarkan bukti lengkap · in-progress

Menyatukan penerimaan, pemulihan, migrasi balik dan artefak versi yang sama.

**Done when:** 30 skenario, target kinerja, restore dan pengalihan balik lolos tanpa penghalang rilis terbuka.

`SCP-0051` · M4 · P1 · Dependensi [SCP-0049](../docs/scope.md#scp-0049), [SCP-0050](operasi.md#scp-0050) · PRD DX-01, DX-02, 02, 27, 29, 30, 31, 32, MIG-02, UPG-01, REPO-04 · Area sasaran `tests/e2e/`, `tests/failure/`, `.github/workflows/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0051 Memutuskan rilis produksi berdasarkan bukti lengkap` · [docs/specs/_root/0010-rilis-produksi/index.md](../../specs/_root/0010-rilis-produksi/index.md)
- [ ] Build it: `/develop SCP-0051 Memutuskan rilis produksi berdasarkan bukti lengkap`
  - [ ] Bukti 30 kasus, 10 KPI, NFR, pemulihan dan migrasi balik cocok (AC-1)
  - [ ] Kandidat berubah menggugurkan bukti terdahulu (AC-2)
  - [ ] Keputusan dan daftar artefak rilis tersedia (AC-3)
- [ ] Verify it: `/check verify SCP-0051 Memutuskan rilis produksi berdasarkan bukti lengkap`
- [ ] Test it: `/test SCP-0051 Memutuskan rilis produksi berdasarkan bukti lengkap`
- [ ] Review it: `/check review SCP-0051 Memutuskan rilis produksi berdasarkan bukti lengkap`
- [ ] Document it: `/document SCP-0051 Memutuskan rilis produksi berdasarkan bukti lengkap`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
