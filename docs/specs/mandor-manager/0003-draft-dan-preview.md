# 0003. Mengunci digest dari draft proyek

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Memberi pengguna kesempatan meninjau tujuan dan perbedaan konfigurasi. Preview tetap per versi draft menjadi pendekatan yang diusulkan. Persetujuan merujuk isi yang sepenuhnya ditinjau.

[SCP-0018](../../scope/mandor-manager/scope.md#scp-0018) · M2 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 08, 16, 21, 24, APP-01, APP-02, BLD-01, SPEC-02, API-01  
Prasyarat teknis · [SCP-0015](../mandor-console/0001-status-pertama.md).  
Area sasaran · `crates/mandor-manager/`, `crates/mandor-core/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Backend menangani bagian ini di `mandor-manager`. Memberi pengguna kesempatan meninjau tujuan dan perbedaan konfigurasi.

Target M2 memerlukan bukti pada batas komponen ini. Preview tanpa mutasi kedaluwarsa setelah lima menit dan perubahan tag tidak mengganti digest yang ditinjau.

## Requirements

**User stories**

Sebagai operator, saya ingin mengunci digest dari draft proyek. Saya perlu memberi pengguna kesempatan meninjau tujuan dan perbedaan konfigurasi.

**Acceptance criteria**

- **AC-1**: Preview menampilkan digest dan kapasitas puncak tanpa deployment dan tetap menunjuk image semula ketika tag dipindahkan.
- **AC-2**: Perubahan draft dari tab lama, referensi lintas environment dan platform tak cocok tertolak.
- **AC-3**: Preview tanpa mutasi kedaluwarsa setelah lima menit dan perubahan tag tidak mengganti digest yang ditinjau.

## Options considered

### Option 1: Preview tetap per versi draft

**Pros**: Persetujuan merujuk isi yang sepenuhnya ditinjau. (basis: PRD 08, 16, 21, 24)

**Cons**: Draft dan preview perlu dibersihkan terpisah.

### Option 2: Resolusi tag saat eksekusi

**Pros**: Mengurangi penyimpanan sementara. (basis: perbandingan terhadap PRD 08)

**Cons**: Perubahan tag dapat mengganti isi setelah ditinjau.

## Decision

**Chosen option**: Option 1, Preview tetap per versi draft. (basis: PRD 08, 16, 21, 24)

Pemilik membuat proyek, environment, aplikasi dan service. POST /projects/{id}/environments serta /projects/{id}/applications menerima slug dan nama. POST /services memeriksa pasangan dalam proyek. PUT /services/{id}/drafts/{draft_id} memakai If-Match dan menyimpan YAML tervalidasi. Preview memeriksa registry publik atau privat, namespace, platform, kuota, CPU, RAM, label, port dan surge dengan simulasi penempatan yang diperbarui di SCP-0021. Pembuatan preview tidak memesan kapasitas. Tag dicatat untuk informasi, deployment memakai digest tersimpan.

## Rationale

Persetujuan merujuk isi yang sepenuhnya ditinjau. Pilihan ini penting pada M2 karena memberi pengguna kesempatan meninjau tujuan dan perbedaan konfigurasi. Resolusi tag saat eksekusi juga layak dipertimbangkan. Perubahan tag dapat mengganti isi setelah ditinjau.

## Feature design

**Sumber preview.** POST /api/v1/services/{id}/drafts dengan manifest dan izin draft mengembalikan 201, draft_id, draft_version dan ETag. Preview menerima tepat satu bentuk, yaitu pasangan draft_id dan draft_version atau manifest lokal lengkap. Bentuk kedua memvalidasi dengan Core lalu menyimpan preview tetap tanpa menulis draft pengguna. Uji kesetaraan kedua jalur dan penolakan bila bentuk bercampur.

**Data model sketch** dan **State transitions**

Draft berversi → preview tetap → terpakai atau kedaluwarsa. previews memiliki actor_id, service_id, draft_version, expires_at, registry, namespace, tag opsional, digest, platform, resolved_at, diff_hash dan versi konfigurasi.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/services/{id}/preview | POST | draft_id, draft_version | preview_id, digest, diff, kapasitas dan waktu habis | Developer sesuai proyek. Pull privat hanya baca repository diizinkan memakai referensi credential proyek yang dipisahkan per environment. | 422 platform atau bidang salah, 409 target berubah, 412 edit usang. Registry tidak tersedia menahan preview. Coba ulang tanpa mengubah service aktif. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/services/{id}/preview | preview_id, digest, diff, kapasitas dan waktu habis | Manager membentuk UUIDv7 dan tenggat UTC tambah lima menit. Digest dari registry. Diff terhadap revisi aktif. Kebutuhan dari manifest dan reservasi. |
| Verifikasi | contoh input dan diff aman | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T03, T22 |

**Key invariants** · Perubahan draft dari tab lama, referensi lintas environment dan platform tak cocok tertolak.

**Security model** · Developer sesuai proyek. Pull privat hanya baca repository diizinkan memakai referensi credential proyek yang dipisahkan per environment.

**Failure modes** · 422 platform atau bidang salah, 409 target berubah, 412 edit usang. Registry tidak tersedia menahan preview. Coba ulang tanpa mengubah service aktif.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan preview_id, digest, diff, kapasitas dan waktu habis sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Migrasikan draft dan preview. Periksa versi draft per service.
- AC-2 · Geser tag lalu bandingkan digest preview dengan target deploy, ulangi setelah lima menit.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T03, T22. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0003-draft-dan-preview.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0015 | Migrasikan draft dan preview | versi draft per service | AC-1 | 1 |
| B02 | B01 | Hubungkan proyek hingga draft dengan ETag | struktur environment terisolasi | AC-1 | 2 |
| B03 | B02 | Resolusi registry dan validasi platform | digest serta metadata tetap | AC-1 | 2 |
| B04 | B03 | Hitung diff dan kebutuhan puncak | pratinjau tanpa reservasi | AC-1 | 2 |
| B05 | B04 | Uji dua tab dan tag berubah | konflik serta expiry teramati | AC-2 | 1 |
| B06 | B05 | Dokumentasikan kontrak preview | contoh input dan diff aman | AC-3 | 1 |

## Consequences

**Positive** · Persetujuan merujuk isi yang sepenuhnya ditinjau.

**Negative / tradeoffs** · Draft dan preview perlu dibersihkan terpisah.

**Neutral** · Backend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan contoh input dan diff aman dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 08, 16, 21, 24, APP-01, APP-02, BLD-01, SPEC-02, API-01 dan [SCP-0018](../../scope/mandor-manager/scope.md#scp-0018).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
