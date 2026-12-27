# 0004. Memasang versi secret khusus assignment

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Membatasi pemakaian nilai terlindungi pada beban yang berhak. Versi terenkripsi terikat assignment menjadi pendekatan yang diusulkan. Rollback dapat memeriksa material yang diperlukan.

[SCP-0019](../../scope/mandor-manager/scope.md#scp-0019) · M2 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 17, SEC-01, SEC-02, SEC-03  
Prasyarat teknis · [SCP-0018](0003-draft-dan-preview.md).  
Area sasaran · `crates/mandor-manager/`, `crates/mandor-agent/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Keamanan menangani bagian ini di `mandor-manager`. Membatasi pemakaian nilai terlindungi pada beban yang berhak.

Target M2 memerlukan bukti pada batas komponen ini. Versi lama tetap terikat hingga dicabut, nilai sintetis tidak bocor dan host tanpa sumber resmi menunggu.

## Requirements

**User stories**

Sebagai pengelola akses, saya ingin memasang versi secret khusus assignment. Tujuan saya adalah membatasi pemakaian nilai terlindungi pada beban yang berhak.

**Acceptance criteria**

- **AC-1**: Rotasi menghasilkan versi baru. Revisi sebelumnya tetap menunjuk versi semula sampai pencabutan.
- **AC-2**: Tidak ada nilai sintetis di SQLite, database terbuka, log, error, event, audit, snapshot, cache atau ekspor.
- **AC-3**: Versi lama tetap terikat hingga dicabut, nilai sintetis tidak bocor dan host tanpa sumber resmi menunggu.

## Options considered

### Option 1: Versi terenkripsi terikat assignment

**Pros**: Rollback dapat memeriksa material yang diperlukan. (basis: PRD 17, SEC-01, SEC-02, SEC-03)

**Cons**: Kehilangan penyimpan kunci menahan start baru.

### Option 2: Satu nilai aktif per nama

**Pros**: Rotasi lebih ringan. (basis: perbandingan terhadap PRD 17)

**Cons**: Revisi lama dapat menerima nilai berbeda.

## Decision

**Chosen option**: Option 1, Versi terenkripsi terikat assignment. (basis: PRD 17, SEC-01, SEC-02, SEC-03)

Manager menerima nilai melalui HTTPS, memakai envelope encryption dari pustaka teruji dan referensi kunci eksternal terikat environment, nama dan versi. POST /secrets/{id}/versions menyimpan ciphertext. GET hanya metadata. POST /secret-versions/{id}/revoke memblokir penggunaan, memicu rotasi di sumber oleh pemilik dan daftar node yang belum membersihkan. Distribusi mTLS terpisah hanya untuk assignment sah. Berkas baca saja di tmpfs khusus dengan izin minimum, tanpa fallback variabel. Preview versi baru sebelum rollout. Pakai pengguna nonroot bila didukung dan cek larangan host di dua sisi.

## Rationale

Rollback dapat memeriksa material yang diperlukan. Pilihan ini penting pada M2 karena membatasi pemakaian nilai terlindungi pada beban yang berhak. Satu nilai aktif per nama juga layak dipertimbangkan. Revisi lama dapat menerima nilai berbeda.

## Feature design

**Data model sketch** dan **State transitions**

secrets unik per environment dan nama. secret_versions immutable dengan key_ref, ciphertext dan revoked_at opsional. Revision mengikat ID versi melalui relasi tetap.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/secrets | POST | environment_id, nama, tujuan, nilai | secret_id, versi, metadata | Pemilik proyek pada lingkungan yang diberi hak. Hak deploy memberi akses efektif, sehingga audit dan pembatasan image wajib. | Akses kunci gagal membiarkan beban sah berjalan. Reboot tanpa tmpfs menunggu sumber resmi. Mount gagal menahan start, rollback memakai versi dicabut ditolak. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/secrets | secret_id, versi, metadata | Manager menetapkan ID dan nomor berikutnya di bawah lock secret. Key_ref dari penyimpan eksternal |
| Verifikasi | panduan pemulihan kunci | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T03, T11 |

**Key invariants** · Tidak ada nilai sintetis di SQLite, database terbuka, log, error, event, audit, snapshot, cache atau ekspor.

**Security model** · Pemilik proyek pada lingkungan yang diberi hak. Hak deploy memberi akses efektif, sehingga audit dan pembatasan image wajib.

**Failure modes** · Akses kunci gagal membiarkan beban sah berjalan. Reboot tanpa tmpfs menunggu sumber resmi. Mount gagal menahan start, rollback memakai versi dicabut ditolak.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan secret_id, versi, metadata sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Migrasikan secret dan referensi revisi. Periksa versi immutable terlindungi.
- AC-2 · Matikan akses kunci saat restart, cabut versi lama, periksa penolakan dan daftar konfirmasi pembersihan.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T03, T11. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0004-versi-secret.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0018 | Migrasikan secret dan referensi revisi | versi immutable terlindungi | AC-1 | 1 |
| B02 | B01 | Hubungkan simpan dan baca metadata | hasil tanpa plaintext | AC-1 | 2 |
| B03 | B02 | Pasang berkas lewat assignment aktif | mount terbatas dan terverifikasi | AC-1 | 2 |
| B04 | B03 | Uji rotasi, cabut dan hilang kunci | bukti pemblokiran dan cleanup | AC-2 | 2 |
| B05 | B04 | Periksa jejak nilai sintetis | laporan redaksi semua kanal | AC-2 | 1 |
| B06 | B05 | Tulis prosedur kehilangan akses | panduan pemulihan kunci | AC-3 | 1 |

## Consequences

**Positive** · Rollback dapat memeriksa material yang diperlukan.

**Negative / tradeoffs** · Kehilangan penyimpan kunci menahan start baru.

**Neutral** · Keamanan menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan pemulihan kunci dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 17, SEC-01, SEC-02, SEC-03 dan [SCP-0019](../../scope/mandor-manager/scope.md#scp-0019).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
