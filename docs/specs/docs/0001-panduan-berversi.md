# 0001. Membuka panduan awal sesuai versi

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Memisahkan panduan berbahasa Indonesia dari catatan internal. Panduan Markdown berversi yang dirender statis menjadi pendekatan yang diusulkan. Artikel dapat dibaca di jaringan tertutup.

[SCP-0017](../../scope/docs/scope.md#scp-0017) · M1 · P0 · docs · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 19, DOC-01, DOC-02, DOC-03  
Prasyarat teknis · [SCP-0009](../brand/0001-bahasa-tampilan/index.md).  
Area sasaran · `apps/docs/`, `content/docs/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Konten menangani bagian ini di `docs`. Memisahkan panduan berbahasa Indonesia dari catatan internal.

Target M1 memerlukan bukti pada batas komponen ini. Quickstart memiliki alamat stabil, versi lama bertanda dan versi pratinjau tidak masuk indeks publik.

## Requirements

**User stories**

Sebagai pembaca panduan, saya ingin membuka panduan awal sesuai versi. Tujuan saya adalah memisahkan panduan berbahasa Indonesia dari catatan internal.

**Acceptance criteria**

- **AC-1**: Satu quickstart dapat dibaca tanpa Manager. Alias memilih rilis stabil dan preview tidak muncul di pencarian.
- **AC-2**: Duplikasi, HTML tidak aman dan sumber di luar content/docs tidak masuk hasil publik.
- **AC-3**: Quickstart memiliki alamat stabil, versi lama bertanda dan versi pratinjau tidak masuk indeks publik.

## Options considered

### Option 1: Panduan Markdown berversi yang dirender statis

**Pros**: Artikel dapat dibaca di jaringan tertutup. (basis: PRD 19, DOC-01, DOC-02, DOC-03)

**Cons**: Indeks perlu dibangun ulang per versi.

### Option 2: Dokumen bergantung pada server konten

**Pros**: Koreksi langsung tersedia. (basis: perbandingan terhadap PRD 19)

**Cons**: Instalasi terisolasi membutuhkan layanan tambahan.

## Decision

**Chosen option**: Option 1, Panduan Markdown berversi yang dirender statis. (basis: PRD 19, DOC-01, DOC-02, DOC-03)

content/docs memasok title, description, slug, order, version dan locale=id. Render /id/{versi}/{slug} dan /id/latest/ berdasarkan rilis stabil. Pratinjau terpisah tanpa indeks. Quickstart mencakup Linux, Kiri, PostgreSQL, DNS, port, OIDC, standalone dan pemeriksaan pertama. Tiap panduan tugas menyatakan prasyarat, langkah, hasil, verifikasi dan cara membatalkan risiko. Sidebar, daftar isi dan sebelumnya atau berikutnya mengikuti metadata.

## Rationale

Artikel dapat dibaca di jaringan tertutup. Pilihan ini penting pada M1 karena memisahkan panduan berbahasa Indonesia dari catatan internal. Dokumen bergantung pada server konten juga layak dipertimbangkan. Instalasi terisolasi membutuhkan layanan tambahan.

## Feature design

### Interaksi dan aksesibilitas

Acuan [desain bersama SCP-0009](../brand/0001-bahasa-tampilan/index.md). ShellWeb dan navigasi publik bila tersedia. Konten utama berupa HTML statis. Pemuatan hanya untuk fitur tambahan. Jika data kosong, jelaskan ketersediaan. Saat gagal, sediakan tautan kembali atau coba lagi. Gunakan judul unik, deskripsi, canonical, Open Graph, sitemap, robots dan respons 404 yang benar. Uji keyboard, fokus kembali, label pembaca layar, kontras AA, teks status dan tabel bergulir pada 390, 768 serta 1440 px di kedua tema.

**Data model sketch** dan **State transitions**

Artikel unik menurut locale, version dan slug. Draft → preview → stabil atau arsip.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /id/{versi}/{slug} | GET | locale, versi, slug | artikel, tautan induk, status versi | Sumber publik yang diizinkan saja. Sanitasi HTML, tanpa eksekusi konten dan tanpa direktori internal. | Slug ganda menggagalkan build. Artikel hilang menampilkan induk versi terpilih dan versi lama memberi peringatan. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /id/{versi}/{slug} | artikel, tautan induk, status versi | Metadata tervalidasi dan peta versi publik saat build |
| Verifikasi | panduan awal berversi | Bukti B01, B02, B03 dan bukti lokal terkait T26 |

**Key invariants** · Duplikasi, HTML tidak aman dan sumber di luar content/docs tidak masuk hasil publik.

**Security model** · Sumber publik yang diizinkan saja. Sanitasi HTML, tanpa eksekusi konten dan tanpa direktori internal.

**Failure modes** · Slug ganda menggagalkan build. Artikel hilang menampilkan induk versi terpilih dan versi lama memberi peringatan.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan artikel, tautan induk, status versi sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Validasi metadata dan render artikel. Periksa quickstart dari Markdown.
- AC-2 · Ganti versi ke artikel yang belum tersedia dan periksa pilihan induk serta status 404.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T26. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/docs/0001-panduan-berversi.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0009 | Validasi metadata dan render artikel | quickstart dari Markdown | AC-1 | 1 |
| B02 | B01 | Rangkai navigasi dan alias versi | tautan berurutan dengan versi stabil | AC-1 | 2 |
| B03 | B02 | Uji duplikasi dan sanitasi | laporan penolakan konten | AC-2 | 1 |
| B04 | B03 | Tinjau petunjuk serta fallback | panduan awal berversi | AC-3 | 1 |

## Consequences

**Positive** · Artikel dapat dibaca di jaringan tertutup.

**Negative / tradeoffs** · Indeks perlu dibangun ulang per versi.

**Neutral** · Konten menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan awal berversi dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 19, DOC-01, DOC-02, DOC-03 dan [SCP-0017](../../scope/docs/scope.md#scp-0017).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
