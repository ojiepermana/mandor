# Scope: _root · fondasi

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 59 | Mengukur diagnosis awal di lab sintetis · `SCP-0059` | M0 · P0 | in-progress |
| 3 | Membuktikan komponen web dan generator SDK kompatibel · `SCP-0003` | M0 · P0 | done |
| 60 | Menguji diagnosis rilis campuran di lab · `SCP-0060` | M0b · P0 | in-progress |
| 4 | Membangun satu binary dan tiga aplikasi terpisah · `SCP-0004` | M1 · P0 | in-progress |
| 5 | Menolak perubahan yang melanggar standar proyek · `SCP-0005` | M1 · P0 | in-progress |

## M0

<a id="scp-0059"></a>

### 59. Mengukur diagnosis awal di lab sintetis · in-progress

Siapkan lab lokal terisolasi untuk mengukur cara kerja operator sebelum ia melihat prototipe Mandor.

**Done when:** Baseline eksploratif merekam proses saat ini dari minimal satu operator manusia independen sebelum paparan prototipe, termasuk durasi, hasil tiap percobaan dan batas interpretasi.

`SCP-0059` · M0 · P0 · Dependensi tanpa pendahulu · PRD 01, 25, DX-01 · Area sasaran `docs/engineering/`, `tests/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0059 Mengukur diagnosis awal di lab sintetis` · [docs/specs/_root/0011-baseline-diagnosis.md](../../specs/_root/0011-baseline-diagnosis.md)
- [ ] Build it: `/develop SCP-0059 Mengukur diagnosis awal di lab sintetis`
  - [x] Profil dan hasil pengukuran sintetis dapat direproduksi di lab lokal terisolasi tanpa akses produksi. (AC-1)
  - [x] Sesi QA AI independen untuk eksplorasi membekukan pasangan kasus tersamar, rubrik, tenggat dan penilaian tindakan berbahaya sebelum sesi serta menyimpan kunci jawaban terpisah. (AC-2)
  - [ ] Baseline eksploratif merekam proses saat ini dari minimal satu operator manusia independen sebelum paparan prototipe, termasuk durasi, hasil tiap percobaan dan batas interpretasi. (AC-3)
- [ ] Verify it: `/check verify SCP-0059 Mengukur diagnosis awal di lab sintetis`
- [ ] Test it: `/test SCP-0059 Mengukur diagnosis awal di lab sintetis`
- [ ] Review it: `/check review SCP-0059 Mengukur diagnosis awal di lab sintetis`
- [ ] Document it: `/document SCP-0059 Mengukur diagnosis awal di lab sintetis`

<a id="scp-0003"></a>

### 3. Membuktikan komponen web dan generator SDK kompatibel · done

Mencari satu kombinasi paket yang dapat dipasang ulang untuk tiga aplikasi.

**Done when:** Ketiga aplikasi bisa dibangun dari penguncian yang sama dan dua regenerasi klien memberi hasil identik.

`SCP-0003` · M0 · P0 · Dependensi tanpa pendahulu · PRD 19, 32, UI-00A, UI-01, WEB-02 · Area sasaran `tests/contract/`, `packages/mandor-sdk/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0003 Membuktikan komponen web dan generator SDK kompatibel` · [docs/specs/_root/0001-kompatibilitas-web.md](../../specs/_root/0001-kompatibilitas-web.md)
- [x] Build it: `/develop SCP-0003 Membuktikan komponen web dan generator SDK kompatibel`
  - [x] Matriks peer dari registry serta laporan ekspor dan render (AC-1)
  - [x] Diff kosong serta kompilasi SDK serta lockfile tetap dan pesan pemblokiran (AC-2)
  - [x] Matriks kompatibilitas untuk CI (AC-3)
- [x] Verify it: `/check verify SCP-0003 Membuktikan komponen web dan generator SDK kompatibel`
- [x] Test it: `/test SCP-0003 Membuktikan komponen web dan generator SDK kompatibel`
- [x] Review it: `/check review SCP-0003 Membuktikan komponen web dan generator SDK kompatibel`
- [x] Document it: `/document SCP-0003 Membuktikan komponen web dan generator SDK kompatibel`

[Fixture dan panduan CI](../../../tests/contract/web/README.md) · [Laporan akhir](../index/SCP-0003/final-report.md)


## M0b

<a id="scp-0060"></a>

### 60. Menguji diagnosis rilis campuran di lab · in-progress

Setelah baseline manusia B03 dan ketiga matriks M0 lulus, uji apakah operator dapat memilih langkah aman dari satu ringkasan sebelum membangun fondasi lengkap.

**Done when:** Operator independen mengenali revisi terdampak, menjelaskan bukti dan memilih langkah aman tanpa SSH. Simulasi ditandai.

`SCP-0060` · M0b · P0 · Dependensi [SCP-0001](../mandor-runtime-kiri/scope.md#scp-0001), [SCP-0002](../mandor-gateway/scope.md#scp-0002), [SCP-0003](fondasi.md#scp-0003), [SCP-0059](fondasi.md#scp-0059) · PRD 01, 11, 14, 25, DX-01, OBS-04, REL-04, REL-05 · Area sasaran `tests/e2e/`, `tests/failure/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0060 Menguji diagnosis rilis campuran di lab` · [docs/specs/_root/0012-prototipe-diagnosis.md](../../specs/_root/0012-prototipe-diagnosis.md)
- [ ] Build it: `/develop SCP-0060 Menguji diagnosis rilis campuran di lab`
  - [ ] Dua versi sintetis pada dua Worker memberi respons pembeda melalui satu Gateway. Manager minimal mencatat pilihan dan hasil. (AC-1)
  - [ ] Ringkasan memisahkan respons per revisi, probe, nol dan data usang saat satu versi gagal uji bisnis. (AC-2)
  - [ ] Operator independen mengenali revisi terdampak, menjelaskan bukti dan memilih langkah aman tanpa SSH. Simulasi ditandai. (AC-3)
- [ ] Verify it: `/check verify SCP-0060 Menguji diagnosis rilis campuran di lab`
- [ ] Test it: `/test SCP-0060 Menguji diagnosis rilis campuran di lab`
- [ ] Review it: `/check review SCP-0060 Menguji diagnosis rilis campuran di lab`
- [ ] Document it: `/document SCP-0060 Menguji diagnosis rilis campuran di lab`

## M1

<a id="scp-0004"></a>

### 4. Membangun satu binary dan tiga aplikasi terpisah · in-progress

Setelah prototipe M0b lulus, siapkan struktur yang dapat dijalankan dari satu checkout.

**Done when:** Binary menampilkan versi secara lokal dan tiga target menghasilkan keluaran terpisah tanpa dependensi privat di situs publik.

`SCP-0004` · M1 · P0 · Dependensi [SCP-0060](fondasi.md#scp-0060) · PRD 04, 31, REPO-01, REPO-02, REPO-03, UI-00 · Area sasaran `apps/mandor/`, `crates/`, `packages/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0004 Membangun satu binary dan tiga aplikasi terpisah` · [docs/specs/_root/0002-fondasi-monorepo/index.md](../../specs/_root/0002-fondasi-monorepo/index.md)
- [ ] Build it: `/develop SCP-0004 Membangun satu binary dan tiga aplikasi terpisah`
  - [ ] Binary mandor dapat diidentifikasi serta tiga keluaran terpisah (AC-1)
  - [ ] Graf konsumen tervalidasi (AC-2)
  - [ ] Laporan build monorepo (AC-3)
- [ ] Verify it: `/check verify SCP-0004 Membangun satu binary dan tiga aplikasi terpisah`
- [ ] Test it: `/test SCP-0004 Membangun satu binary dan tiga aplikasi terpisah`
- [ ] Review it: `/check review SCP-0004 Membangun satu binary dan tiga aplikasi terpisah`
- [ ] Document it: `/document SCP-0004 Membangun satu binary dan tiga aplikasi terpisah`

<a id="scp-0005"></a>

### 5. Menolak perubahan yang melanggar standar proyek · in-progress

Membuat hasil pemeriksaan lokal dan integrasi otomatis dapat dibandingkan.

**Done when:** Kesalahan format, lint dan impor terlarang membuat pemeriksaan gagal dengan lokasi yang jelas.

`SCP-0005` · M1 · P0 · Dependensi [SCP-0004](fondasi.md#scp-0004) · PRD 31, REPO-03, REPO-04 · Area sasaran `scripts/`, `.github/workflows/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0005 Menolak perubahan yang melanggar standar proyek` · [docs/specs/_root/0003-standar-perubahan.md](../../specs/_root/0003-standar-perubahan.md)
- [ ] Catat konvensi · `/audit`
- [ ] Build it: `/develop tooling`
  - [ ] Konvensi dan pemilik per area serta laporan format dan lint (AC-1)
  - [ ] Contoh pelanggaran tertolak (AC-2)
  - [ ] Hasil lokal dan CI setara (AC-3)
- [ ] Verify it: `/check verify SCP-0005 Menolak perubahan yang melanggar standar proyek`
- [ ] Test it: `/test SCP-0005 Menolak perubahan yang melanggar standar proyek`
- [ ] Review it: `/check review SCP-0005 Menolak perubahan yang melanggar standar proyek`
- [ ] Document it: `/document SCP-0005 Menolak perubahan yang melanggar standar proyek`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
