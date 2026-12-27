# 0001. Memvalidasi satu manifest layanan bersama

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Memberi pengguna hasil validasi yang sama di semua antarmuka. Model domain bertipe dengan satu skema manifest menjadi pendekatan yang diusulkan. Kesalahan bidang dapat dijelaskan sama di CLI dan Console.

[SCP-0006](../../scope/mandor-core/scope.md#scp-0006) · M1 · P0 · mandor-core · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 08, 23, 24, APP-01, SPEC-01, SPEC-02  
Prasyarat teknis · [SCP-0005](../_root/0003-standar-perubahan.md).  
Area sasaran · `crates/mandor-core/`, `contracts/schema/`, `examples/approval-api/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Backend menangani bagian ini di `mandor-core`. Memberi pengguna hasil validasi yang sama di semua antarmuka.

Target M1 memerlukan bukti pada batas komponen ini. Contoh dua slot dan satu cadangan lolos, kunci ganda dan nilai tidak sah menunjuk bidang yang tepat.

## Requirements

**User stories**

Sebagai operator, saya ingin memvalidasi satu manifest layanan bersama. Saya perlu memberi pengguna hasil validasi yang sama di semua antarmuka.

**Acceptance criteria**

- **AC-1**: Fixture menghasilkan dua slot aktif, satu sementara, 1500 mCPU dan 1536 MiB pada puncak dengan tiga slot 256 PID.
- **AC-2**: Kunci ganda, port 65536, CPU nol, timeout berlebih dan strategi buntu ditolak tanpa menyimpan draft sebagai revisi.
- **AC-3**: Contoh dua slot dan satu cadangan lolos, kunci ganda dan nilai tidak sah menunjuk bidang yang tepat.

## Options considered

### Option 1: Model domain bertipe dengan satu skema manifest

**Pros**: Kesalahan bidang dapat dijelaskan sama di CLI dan Console. (basis: PRD 08, 23, 24, APP-01)

**Cons**: Perubahan skema memerlukan regenerasi konsumen.

### Option 2: Parser per antarmuka

**Pros**: Tiap tim dapat bereksperimen sendiri. (basis: perbandingan terhadap PRD 08)

**Cons**: Aturan validasi mudah berbeda.

## Decision

**Chosen option**: Option 1, Model domain bertipe dengan satu skema manifest. (basis: PRD 08, 23, 24, APP-01)

Mandor Core adalah pustaka murni. Model mandor/v1 Service mengikuti seluruh bidang contoh bagian 24. Baca YAML dengan deteksi kunci ganda sebelum konversi. Kontrak JSON Schema menolak bidang asing. Cocokkan metadata.project, environment dan name sebelum validasi domain. replicas bilangan bulat minimal nol, default duplicateSafe false. Port 1 sampai 65535, CPU, memoryMiB dan pids positif. Konversi MiB menjadi byte dengan pemeriksaan overflow. Timeout probe tidak melebihi interval. Tolak rolling yang tidak dapat maju. Periksa kebijakan host, label, registry, issuer dan versi secret melalui konteks dari Manager. Simpan contoh identik di examples/approval-api/mandor.yaml hanya saat implementasi.

## Rationale

Kesalahan bidang dapat dijelaskan sama di CLI dan Console. Pilihan ini penting pada M1 karena memberi pengguna hasil validasi yang sama di semua antarmuka. Parser per antarmuka juga layak dipertimbangkan. Aturan validasi mudah berbeda.

## Feature design

**Profil YAML pada B02 dan B03.** Tepat satu dokumen UTF 8 berisi mapping dengan kunci string unik. Tolak alias, anchor, tag eksplisit, merge key, dokumen tambahan, angka selain desimal serta tipe yang membutuhkan konversi implisit di luar tipe JSON. Boolean hanya true atau false. Korpus yang sama diuji di Core, CLI dan Console melalui validasi Manager.

**Data model sketch** dan **State transitions**

Project → Application dan Environment → Service → Revision. Model masukan wajib sesuai skema, rute dan probe HTTP khusus aplikasi web, secret berupa referensi. Validasi sintaks → domain → kebijakan.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Validasi manifest | Lokal atau integrasi | YAML, konteks kebijakan | spec efektif, daftar bidang bermasalah, kebutuhan surge | Core tidak membaca socket atau nilai secret. Manager mengulangi pengecekan izin. | Dokumen ambigu ditolak sebelum resolusi image. Klien menerima 422 dan lokasi bidang, memperbaiki lalu mengulang preview. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Validasi manifest | spec efektif, daftar bidang bermasalah, kebutuhan surge | Metadata dan spec tervalidasi. Kebutuhan puncak berasal dari replicas ditambah maxSurge |
| Verifikasi | laporan validasi dan panduan skema | Bukti B01, B02, B03, B04 dan bukti lokal terkait T22, T27 |

**Key invariants** · Kunci ganda, port 65536, CPU nol, timeout berlebih dan strategi buntu ditolak tanpa menyimpan draft sebagai revisi.

**Security model** · Core tidak membaca socket atau nilai secret. Manager mengulangi pengecekan izin.

**Failure modes** · Dokumen ambigu ditolak sebelum resolusi image. Klien menerima 422 dan lokasi bidang, memperbaiki lalu mengulang preview.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan spec efektif, daftar bidang bermasalah, kebutuhan surge sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Definisikan nilai dan identitas domain. Periksa tipe service dan revisi tanpa dependensi proses.
- AC-2 · Bandingkan hasil fixture dengan varian tak sah serta ekspor yang memuat referensi tanpa nilai.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T22, T27. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-core/0001-identitas-manifest.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0005 | Definisikan nilai dan identitas domain | tipe service dan revisi tanpa dependensi proses | AC-1 | 1 |
| B02 | B01 | Validasi contoh melalui schema dan Core | fixture bersama dan tiga slot terhitung | AC-1 | 2 |
| B03 | B02 | Tolak duplikasi serta kombinasi buntu | korpus kesalahan per bidang | AC-2 | 1 |
| B04 | B03 | Periksa kebijakan dan ekspor | contoh keluaran tersanitasi | AC-2 | 1 |
| B05 | B04 | Uji kompatibilitas konsumen dan tulis referensi | laporan validasi dan panduan skema | AC-3 | 1 |

## Consequences

**Positive** · Kesalahan bidang dapat dijelaskan sama di CLI dan Console.

**Negative / tradeoffs** · Perubahan skema memerlukan regenerasi konsumen.

**Neutral** · Backend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan laporan validasi dan panduan skema dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 08, 23, 24, APP-01, SPEC-01, SPEC-02 dan [SCP-0006](../../scope/mandor-core/scope.md#scp-0006).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
