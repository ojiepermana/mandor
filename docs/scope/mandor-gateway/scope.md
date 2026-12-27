# Scope: mandor-gateway

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 2 | Mengganti sertifikat satu dari dua domain saat trafik aktif · `SCP-0002` | M0 · P0 | in-progress |
| 23 | Mengaktifkan rute privat dan publik secara atomik · `SCP-0023` | M2 · P0 | in-progress |
| 24 | Melayani HTTPS dengan sertifikat impor · `SCP-0024` | M2 · P0 | in-progress |
| 44 | Melayani koneksi panjang melalui dua Gateway · `SCP-0044` | M4 · P1 | in-progress |

## M0

<a id="scp-0002"></a>

### 2. Mengganti sertifikat satu dari dua domain saat trafik aktif · in-progress

Menguji isolasi domain serta kesinambungan koneksi.

**Done when:** Rotasi tidak memutus koneksi yang sudah terbentuk, domain kedua tetap sama dan kunci salah ditolak.

`SCP-0002` · M0 · P0 · Dependensi tanpa pendahulu · PRD 14, 15, 32, GW-01, TLS-01 · Area sasaran `crates/mandor-gateway/`, `tests/contract/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0002 Mengganti sertifikat satu dari dua domain saat trafik aktif` · [docs/specs/mandor-gateway/0001-rotasi-dua-domain.md](../../specs/mandor-gateway/0001-rotasi-dua-domain.md)
- [ ] Build it: `/develop SCP-0002 Mengganti sertifikat satu dari dua domain saat trafik aktif`
  - [ ] Dua respons dengan identitas pembeda serta jejak handshake serta kontinuitas A dan B (AC-1)
  - [ ] Matriks penolakan TLS serta catatan pemilihan versi terakhir (AC-2)
  - [ ] Batas dukungan dan prosedur rotasi (AC-3)
- [ ] Verify it: `/check verify SCP-0002 Mengganti sertifikat satu dari dua domain saat trafik aktif`
- [ ] Test it: `/test SCP-0002 Mengganti sertifikat satu dari dua domain saat trafik aktif`
- [ ] Review it: `/check review SCP-0002 Mengganti sertifikat satu dari dua domain saat trafik aktif`
- [ ] Document it: `/document SCP-0002 Mengganti sertifikat satu dari dua domain saat trafik aktif`


## M2

<a id="scp-0023"></a>

### 23. Mengaktifkan rute privat dan publik secara atomik · in-progress

Menjaga permintaan tetap pada konfigurasi sah saat versi berganti.

**Done when:** Snapshot rusak ditolak, host privat di listener publik memberi 404 dan tujuan tidak sehat tidak dipilih.

`SCP-0023` · M2 · P0 · Dependensi [SCP-0018](../mandor-manager/scope.md#scp-0018) · PRD 13, 14, 15, NET-06, GW-01, GW-02, GW-03 · Area sasaran `crates/mandor-gateway/`, `crates/mandor-manager/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0023 Mengaktifkan rute privat dan publik secara atomik` · [docs/specs/mandor-gateway/0002-snapshot-dan-rute.md](../../specs/mandor-gateway/0002-snapshot-dan-rute.md)
- [ ] Build it: `/develop SCP-0023 Mengaktifkan rute privat dan publik secara atomik`
  - [ ] Tujuan kanonik unik serta respons host dan prefix benar (AC-1)
  - [ ] Konfigurasi lama tetap sah (AC-2)
  - [ ] Matriks respons proxy (AC-3)
- [ ] Verify it: `/check verify SCP-0023 Mengaktifkan rute privat dan publik secara atomik`
- [ ] Test it: `/test SCP-0023 Mengaktifkan rute privat dan publik secara atomik`
- [ ] Review it: `/check review SCP-0023 Mengaktifkan rute privat dan publik secara atomik`
- [ ] Document it: `/document SCP-0023 Mengaktifkan rute privat dan publik secara atomik`

<a id="scp-0024"></a>

### 24. Melayani HTTPS dengan sertifikat impor · in-progress

Mengikat domain terverifikasi ke sertifikat yang dapat diganti tanpa mengganggu domain lain.

**Done when:** Nama asing dan sertifikat kedaluwarsa ditolak, rotasi yang sah mempertahankan koneksi aktif.

`SCP-0024` · M2 · P0 · Dependensi [SCP-0019](../mandor-manager/scope.md#scp-0019), [SCP-0023](scope.md#scp-0023) · PRD 15, TLS-01, GW-02 · Area sasaran `crates/mandor-gateway/`, `crates/mandor-manager/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0024 Melayani HTTPS dengan sertifikat impor` · [docs/specs/mandor-gateway/0003-domain-dan-tls.md](../../specs/mandor-gateway/0003-domain-dan-tls.md)
- [ ] Build it: `/develop SCP-0024 Melayani HTTPS dengan sertifikat impor`
  - [ ] Kepemilikan domain tersimpan serta dua handshake sah (AC-1)
  - [ ] Penolakan tanpa salah sertifikat (AC-2)
  - [ ] Panduan dan jejak aktivasi (AC-3)
- [ ] Verify it: `/check verify SCP-0024 Melayani HTTPS dengan sertifikat impor`
- [ ] Test it: `/test SCP-0024 Melayani HTTPS dengan sertifikat impor`
- [ ] Review it: `/check review SCP-0024 Melayani HTTPS dengan sertifikat impor`
- [ ] Document it: `/document SCP-0024 Melayani HTTPS dengan sertifikat impor`


## M4

<a id="scp-0044"></a>

### 44. Melayani koneksi panjang melalui dua Gateway · in-progress

Memastikan seluruh jalur trafik berpindah bersama atau berhenti dengan aman.

**Done when:** Konfirmasi yang hilang membekukan drain, koneksi panjang dapat tersambung lagi dan port lama tetap terlindungi.

`SCP-0044` · M4 · P1 · Dependensi [SCP-0041](../_root/operasi.md#scp-0041) · PRD 05, 13, 14, 15, NET-03, NET-05, GW-01, GW-02 · Area sasaran `crates/mandor-gateway/`, `crates/mandor-manager/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0044 Melayani koneksi panjang melalui dua Gateway` · [docs/specs/mandor-gateway/0004-dua-gateway.md](../../specs/mandor-gateway/0004-dua-gateway.md)
- [ ] Build it: `/develop SCP-0044 Melayani koneksi panjang melalui dua Gateway`
  - [ ] Daftar wajib per snapshot serta klien SSE dan WebSocket pulih (AC-1)
  - [ ] Rekaman ACK serta putus paksa (AC-2)
  - [ ] Panduan kembali ke kelompok (AC-3)
- [ ] Verify it: `/check verify SCP-0044 Melayani koneksi panjang melalui dua Gateway`
- [ ] Test it: `/test SCP-0044 Melayani koneksi panjang melalui dua Gateway`
- [ ] Review it: `/check review SCP-0044 Melayani koneksi panjang melalui dua Gateway`
- [ ] Document it: `/document SCP-0044 Melayani koneksi panjang melalui dua Gateway`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
