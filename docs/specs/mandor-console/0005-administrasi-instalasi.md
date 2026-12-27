# 0005. Mengelola izin dan mengekspor audit tersaring

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Memisahkan hak admin, pengelola proyek dan auditor di layar pengaturan. Pengaturan terpisah menurut lingkup menjadi pendekatan yang diusulkan. Auditor dapat mengekspor jejak tanpa izin mutasi.

[SCP-0036](../../scope/mandor-console/scope.md#scp-0036) · M3 · P0 · mandor-console · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 03, 18, 20, IAM-01, IAM-04, UI-03, UI-05  
Prasyarat teknis · [SCP-0034](0004-operasi-dan-trafik.md), [SCP-0035](../_root/0004-backup-dan-upgrade/index.md).  
Area sasaran · `apps/mandor-console/`, `crates/mandor-manager/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Frontend menangani bagian ini di `mandor-console`. Memisahkan hak admin, pengelola proyek dan auditor di layar pengaturan.

Target M3 memerlukan bukti pada batas komponen ini. Auditor dapat mengekspor peristiwa sesuai izin dan tidak dapat memulai mutasi atau membaca nilai rahasia.

## Requirements

**User stories**

Sebagai operator, saya ingin mengelola izin dan mengekspor audit tersaring. Tujuan saya adalah memisahkan hak admin, pengelola proyek dan auditor di layar pengaturan.

**Acceptance criteria**

- **AC-1**: Hasil filter dan ekspor konsisten di dua proyek dan dua environment dengan waktu UTC yang tepat.
- **AC-2**: Auditor tidak dapat memulai operasi. Nilai mentah, log privat dan proyek lain tidak hadir dalam hasil.
- **AC-3**: Auditor dapat mengekspor peristiwa sesuai izin dan tidak dapat memulai mutasi atau membaca nilai rahasia.

## Options considered

### Option 1: Pengaturan terpisah menurut lingkup

**Pros**: Auditor dapat mengekspor jejak tanpa izin mutasi. (basis: PRD 03, 18, 20, IAM-01)

**Cons**: Filter dan kolom perlu diuji lintas peran.

### Option 2: Memberi akses baca langsung ke penyimpanan

**Pros**: Fleksibel untuk pelaporan internal. (basis: perbandingan terhadap PRD 03)

**Cons**: Melewati sanitasi dan kebijakan Manager.

## Decision

**Chosen option**: Option 1, Pengaturan terpisah menurut lingkup. (basis: PRD 03, 18, 20, IAM-01)

/settings menampilkan anggota, peran, scope, kebijakan, audit, backup dan preflight. Perubahan membership memakai If-Match, alasan dan dialog target. GET /audit-events menerima actor_id, rentang UTC, project_id, hasil dan cursor. GET /audit-events/export memakai filter identik dan mengekspor data tersanitasi. Backup menunjukkan waktu dan status pemeriksaan terakhir. Format lokal memberi label zona waktu.

## Rationale

Auditor dapat mengekspor jejak tanpa izin mutasi. Pilihan ini penting pada M3 karena memisahkan hak admin, pengelola proyek dan auditor di layar pengaturan. Memberi akses baca langsung ke penyimpanan juga layak dipertimbangkan. Melewati sanitasi dan kebijakan Manager.

## Feature design

### Interaksi dan aksesibilitas

Acuan [desain bersama SCP-0009](../brand/0001-bahasa-tampilan/index.md). ShellApp, Page, tabel, tombol dan dialog dari subpath publik. Saat memuat, pertahankan judul dan target. Bedakan daftar kosong, 403 dan banner Terputus dengan waktu terakhir. Konflik 409 atau 412 memperlihatkan diff dan pilihan muat ulang. Simpan draft nonrahasia saja. Uji keyboard, fokus kembali, label pembaca layar, kontras AA, teks status dan tabel bergulir pada 390, 768 serta 1440 px di kedua tema.

### Bukti yang terlihat oleh auditor

Untuk pemulihan [SCP-0035](../_root/0004-backup-dan-upgrade/index.md), tampilkan epoch sebelum dan sesudah, hasil isolasi node dan aktor yang mengesahkan. Di P1, catat pengusul manusia dan pemeriksa sebagai dua peran berbeda menurut [SCP-0043](../mandor-manager/0010-persetujuan-produksi.md). Ekspor hanya referensi token yang tidak rahasia bila izin audit mengizinkan. Filter pengusul harus menemukan permintaan yang diajukan melalui token miliknya.

**Data model sketch** dan **State transitions**

Filter → daftar berhalaman → ekspor. Peran berubah memutus sesi lama. Riwayat bersifat append only.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/audit-events | GET | aktor, proyek, waktu, hasil | event, diff tersaring, status dan cursor | Auditor baca dan ekspor. Admin platform tidak memperoleh hak proyek otomatis. Pemilik hanya mengelola anggota proyek sendiri. | 403 menutup akses, 412 menawarkan muat ulang. Pencegahan hapus admin terakhir dilakukan oleh Manager. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /api/v1/audit-events | event, diff tersaring, status dan cursor | audit_events berdasarkan scope, memberships serta bukti restore SCP-0035 |
| Verifikasi | panduan ekspor sesuai peran | Bukti B01, B02, B03, B04 dan bukti lokal terkait T11, T12, T13 |

**Key invariants** · Auditor tidak dapat memulai operasi. Nilai mentah, log privat dan proyek lain tidak hadir dalam hasil.

**Security model** · Auditor baca dan ekspor. Admin platform tidak memperoleh hak proyek otomatis. Pemilik hanya mengelola anggota proyek sendiri.

**Failure modes** · 403 menutup akses, 412 menawarkan muat ulang. Pencegahan hapus admin terakhir dilakukan oleh Manager.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan event, diff tersaring, status dan cursor sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Hubungkan pengaturan dan pemeriksaan instalasi. Periksa status backup dan preflight.
- AC-2 · Bandingkan ekspor dan tabel lalu cabut izin ketika halaman kedua diminta.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T11, T12, T13. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-console/0005-administrasi-instalasi.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0034, SCP-0035 | Hubungkan pengaturan dan pemeriksaan instalasi | status backup dan preflight | AC-1 | 1 |
| B02 | B01 | Ubah anggota melalui pemeriksaan izin | peran dibatasi scope | AC-1 | 2 |
| B03 | B02 | Tambahkan filter dan ekspor | baris audit tersanitasi | AC-1 | 2 |
| B04 | B03 | Uji pencabutan dan admin terakhir | penolakan terverifikasi | AC-2 | 1 |
| B05 | B04 | Tulis petunjuk audit | panduan ekspor sesuai peran | AC-3 | 1 |

## Consequences

**Positive** · Auditor dapat mengekspor jejak tanpa izin mutasi.

**Negative / tradeoffs** · Filter dan kolom perlu diuji lintas peran.

**Neutral** · Frontend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan ekspor sesuai peran dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 03, 18, 20, IAM-01, IAM-04, UI-03, UI-05 dan [SCP-0036](../../scope/mandor-console/scope.md#scp-0036).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
