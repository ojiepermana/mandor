# Scope: mandor-console

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 15 | Melihat dua Worker dan membedakan Running dari Ready · `SCP-0015` | M1 · P0 | in-progress |
| 27 | Membuat layanan sampai pratinjau dampak · `SCP-0027` | M2 · P0 | in-progress |
| 28 | Membuktikan rilis HTTPS yang sama di dua antarmuka · `SCP-0028` | M2 · P0 | in-progress |
| 34 | Mendiagnosis rilis dan menjalankan perawatan melalui Console · `SCP-0034` | M3 · P0 | in-progress |
| 36 | Mengelola izin dan mengekspor audit tersaring · `SCP-0036` | M3 · P0 | in-progress |
| 48 | Memeriksa build dan menyetujui promosi dari Console · `SCP-0048` | M4 · P1 | in-progress |

## M1

<a id="scp-0015"></a>

### 15. Melihat dua Worker dan membedakan Running dari Ready · in-progress

Menunjukkan dari browser apa yang benar terjadi pada aplikasi contoh.

**Done when:** Console dan CLI menampilkan dua Worker yang sama. Operator dapat membedakan Running, Ready, rute belum terbit dan data usang.

`SCP-0015` · M1 · P0 · Dependensi [SCP-0009](../brand/scope.md#scp-0009), [SCP-0014](../mandor-agent/scope.md#scp-0014) · PRD 01, 19, 20, 31, UI-01, UI-03, UI-05 · Area sasaran `apps/mandor-console/`, `packages/mandor-sdk/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0015 Melihat dua Worker dan membedakan Running dari Ready` · [docs/specs/mandor-console/0001-status-pertama.md](../../specs/mandor-console/0001-status-pertama.md)
- [ ] Build it: `/develop SCP-0015 Melihat dua Worker dan membedakan Running dari Ready`
  - [ ] Dua Worker dan satu replica tanpa rute terpantau di halaman privat (AC-1)
  - [ ] Banner dan filter sesuai peran (AC-2)
  - [ ] Demo M1 dari Console dan CLI (AC-3)
- [ ] Verify it: `/check verify SCP-0015 Melihat dua Worker dan membedakan Running dari Ready`
- [ ] Test it: `/test SCP-0015 Melihat dua Worker dan membedakan Running dari Ready`
- [ ] Review it: `/check review SCP-0015 Melihat dua Worker dan membedakan Running dari Ready`
- [ ] Document it: `/document SCP-0015 Melihat dua Worker dan membedakan Running dari Ready`


## M2

<a id="scp-0027"></a>

### 27. Membuat layanan sampai pratinjau dampak · in-progress

Mengarahkan operator dari pilihan proyek hingga ringkasan risiko dan kuota.

**Done when:** Setiap preview menampilkan kelayakan rollback, alasan dan target. Konflik mempertahankan draft aman dan perubahan membatalkan preview lama.

`SCP-0027` · M2 · P0 · Dependensi [SCP-0019](../mandor-manager/scope.md#scp-0019), [SCP-0021](../mandor-scheduler/scope.md#scp-0021) · PRD 08, 20, UI-03, UI-04, UI-05, APP-02, REL-05 · Area sasaran `apps/mandor-console/`, `packages/mandor-sdk/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0027 Membuat layanan sampai pratinjau dampak` · [docs/specs/mandor-console/0002-proyek-dan-layanan.md](../../specs/mandor-console/0002-proyek-dan-layanan.md)
- [ ] Build it: `/develop SCP-0027 Membuat layanan sampai pratinjau dampak`
  - [ ] Draft berversi dalam proyek yang tepat dan kelayakan rollback per preview (AC-1)
  - [ ] Draft aman pulih tanpa memakai preview lama (AC-2)
  - [ ] Panduan untuk tiga mode pemulihan (AC-3)
- [ ] Verify it: `/check verify SCP-0027 Membuat layanan sampai pratinjau dampak`
- [ ] Test it: `/test SCP-0027 Membuat layanan sampai pratinjau dampak`
- [ ] Review it: `/check review SCP-0027 Membuat layanan sampai pratinjau dampak`
- [ ] Document it: `/document SCP-0027 Membuat layanan sampai pratinjau dampak`

<a id="scp-0028"></a>

### 28. Membuktikan rilis HTTPS yang sama di dua antarmuka · in-progress

Mencocokkan riwayat, slot dan rute dengan respons dari luar.

**Done when:** CLI dan Console membuktikan HTTPS dua slot dalam 15 menit. Untuk 100 permintaan lab, hitungan per revisi sama dengan hasil klien. Keduanya membedakan nol dari data usang.

`SCP-0028` · M2 · P0 · Dependensi [SCP-0026](../mandor-cli/scope.md#scp-0026), [SCP-0027](scope.md#scp-0027) · PRD 01, 03, 20, 21, US-01, UI-03, UI-04, UI-05, CLI-06, DX-01, OBS-04, REL-04, REL-05 · Area sasaran `apps/mandor-console/`, `tests/e2e/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0028 Membuktikan rilis HTTPS yang sama di dua antarmuka` · [docs/specs/mandor-console/0003-linimasa-https.md](../../specs/mandor-console/0003-linimasa-https.md)
- [ ] Build it: `/develop SCP-0028 Membuktikan rilis HTTPS yang sama di dua antarmuka`
  - [ ] Linimasa per ID rilis dengan usia dan cakupan data sesudah resync (AC-1)
  - [ ] Dua transkrip dengan digest, audit dan durasi (AC-2)
  - [ ] Rekonsiliasi per revisi dan laporan M2 (AC-3)
- [ ] Verify it: `/check verify SCP-0028 Membuktikan rilis HTTPS yang sama di dua antarmuka`
- [ ] Test it: `/test SCP-0028 Membuktikan rilis HTTPS yang sama di dua antarmuka`
- [ ] Review it: `/check review SCP-0028 Membuktikan rilis HTTPS yang sama di dua antarmuka`
- [ ] Document it: `/document SCP-0028 Membuktikan rilis HTTPS yang sama di dua antarmuka`


## M3

<a id="scp-0034"></a>

### 34. Mendiagnosis rilis dan menjalankan perawatan melalui Console · in-progress

Menyatukan bukti gangguan, tindakan rilis, host dan trafik.

**Done when:** Operator mengenali revisi, menjelaskan bukti dan memilih tindakan aman tanpa SSH. T29 menguji enam KPI operator pada kedua klien. Log tersaring dan pratinjau drain tetap tersedia.

`SCP-0034` · M3 · P0 · Dependensi [SCP-0032](../mandor-manager/scope.md#scp-0032), [SCP-0033](../mandor-manager/scope.md#scp-0033) · PRD 03, 20, 25, US-02, US-03, UI-03, UI-05, OBS-02, DX-01, OBS-04, REL-04, REL-05 · Area sasaran `apps/mandor-console/`, `packages/mandor-sdk/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0034 Mendiagnosis rilis dan menjalankan perawatan melalui Console` · [docs/specs/mandor-console/0004-operasi-dan-trafik.md](../../specs/mandor-console/0004-operasi-dan-trafik.md)
- [ ] Build it: `/develop SCP-0034 Mendiagnosis rilis dan menjalankan perawatan melalui Console`
  - [ ] Diagnosis dan tindakan berizin dengan akses log serta pratinjau drain (AC-1)
  - [ ] Hasil konflik, fokus dan penolakan (AC-2)
  - [ ] Panduan operator dan formulir enam KPI (AC-3)
- [ ] Verify it: `/check verify SCP-0034 Mendiagnosis rilis dan menjalankan perawatan melalui Console`
- [ ] Test it: `/test SCP-0034 Mendiagnosis rilis dan menjalankan perawatan melalui Console`
- [ ] Review it: `/check review SCP-0034 Mendiagnosis rilis dan menjalankan perawatan melalui Console`
- [ ] Document it: `/document SCP-0034 Mendiagnosis rilis dan menjalankan perawatan melalui Console`

<a id="scp-0036"></a>

### 36. Mengelola izin dan mengekspor audit tersaring · in-progress

Memisahkan hak admin, pengelola proyek dan auditor di layar pengaturan.

**Done when:** Auditor dapat mencocokkan hasil filter dan ekspor tersanitasi. Pencabutan izin menghentikan akses dan penolakan mutasi tercatat.

`SCP-0036` · M3 · P0 · Dependensi [SCP-0034](scope.md#scp-0034), [SCP-0035](../_root/operasi.md#scp-0035) · PRD 03, 18, 20, IAM-01, IAM-04, UI-03, UI-05 · Area sasaran `apps/mandor-console/`, `crates/mandor-manager/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0036 Mengelola izin dan mengekspor audit tersaring` · [docs/specs/mandor-console/0005-administrasi-instalasi.md](../../specs/mandor-console/0005-administrasi-instalasi.md)
- [ ] Build it: `/develop SCP-0036 Mengelola izin dan mengekspor audit tersaring`
  - [ ] Status backup, batas izin dan kecocokan ekspor dengan daftar audit (AC-1)
  - [ ] Penolakan terverifikasi (AC-2)
  - [ ] Panduan audit dengan bukti hasil dan penolakan (AC-3)
- [ ] Verify it: `/check verify SCP-0036 Mengelola izin dan mengekspor audit tersaring`
- [ ] Test it: `/test SCP-0036 Mengelola izin dan mengekspor audit tersaring`
- [ ] Review it: `/check review SCP-0036 Mengelola izin dan mengekspor audit tersaring`
- [ ] Document it: `/document SCP-0036 Mengelola izin dan mengekspor audit tersaring`


## M4

<a id="scp-0048"></a>

### 48. Memeriksa build dan menyetujui promosi dari Console · in-progress

Menghubungkan sumber, persetujuan, jaringan dan kesehatan produksi dalam satu riwayat.

**Done when:** Dua aktor menelusuri asal dan keputusan promosi. Perubahan bukti pemulihan menahan persetujuan lama dan Console menunjukkan alasannya tanpa menampilkan kredensial.

`SCP-0048` · M4 · P1 · Dependensi [SCP-0042](../mandor-build/scope.md#scp-0042), [SCP-0043](../mandor-manager/scope.md#scp-0043), [SCP-0045](../mandor-manager/scope.md#scp-0045), [SCP-0046](../mandor-manager/scope.md#scp-0046), [SCP-0047](../_root/operasi.md#scp-0047) · PRD 19, 20, 25, UI-03, UI-05, BLD-03, IAM-03, OBS-01, DX-01, OBS-04, REL-05 · Area sasaran `apps/mandor-console/`, `packages/mandor-sdk/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0048 Memeriksa build dan menyetujui promosi dari Console` · [docs/specs/mandor-console/0006-integrasi-produksi.md](../../specs/mandor-console/0006-integrasi-produksi.md)
- [ ] Build it: `/develop SCP-0048 Memeriksa build dan menyetujui promosi dari Console`
  - [ ] Riwayat dari commit ke persetujuan, bukti pemulihan dan insiden (AC-1)
  - [ ] Konflik terlihat di tiga lebar dan ditolak Manager (AC-2)
  - [ ] Panduan pemeriksa beserta bukti penahanan (AC-3)
- [ ] Verify it: `/check verify SCP-0048 Memeriksa build dan menyetujui promosi dari Console`
- [ ] Test it: `/test SCP-0048 Memeriksa build dan menyetujui promosi dari Console`
- [ ] Review it: `/check review SCP-0048 Memeriksa build dan menyetujui promosi dari Console`
- [ ] Document it: `/document SCP-0048 Memeriksa build dan menyetujui promosi dari Console`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
