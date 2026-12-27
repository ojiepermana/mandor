# 0002. Menampilkan fitur, arsitektur, unduhan dan riwayat versi

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Membantu pengunjung membedakan kemampuan teruji dan rencana. Manifest publik terverifikasi sebelum menampilkan unduhan menjadi pendekatan yang diusulkan. Pengunjung hanya melihat paket yang tersedia.

[SCP-0038](../../scope/website/scope.md#scp-0038) · M3 · P0 · website · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 19, 31, WEB-01, WEB-02  
Prasyarat teknis · [SCP-0028](../mandor-console/0003-linimasa-https.md), [SCP-0016](0001-beranda-statis.md).  
Area sasaran · `apps/website/`, `content/releases/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Frontend menangani bagian ini di `website`. Membantu pengunjung membedakan kemampuan teruji dan rencana.

Target M3 memerlukan bukti pada batas komponen ini. Lima halaman dapat dibaca tanpa skrip dan unduhan hanya muncul dengan manifest rilis terverifikasi.

## Requirements

**User stories**

Sebagai pengunjung, saya ingin menampilkan fitur, arsitektur, unduhan dan riwayat versi. Tujuan saya adalah membantu pengunjung membedakan kemampuan teruji dan rencana.

**Acceptance criteria**

- **AC-1**: Lima halaman berfungsi tanpa skrip dan setiap rilis menunjuk panduan versi yang benar.
- **AC-2**: Arsip belum tersedia, hash berbeda atau host asing tidak menghasilkan tombol unduh aktif.
- **AC-3**: Lima halaman dapat dibaca tanpa skrip dan unduhan hanya muncul dengan manifest rilis terverifikasi.

## Options considered

### Option 1: Manifest publik terverifikasi sebelum menampilkan unduhan

**Pros**: Pengunjung hanya melihat paket yang tersedia. (basis: PRD 19, 31, WEB-01, WEB-02)

**Cons**: Penerbitan tergantung integritas manifest.

### Option 2: Daftar unduhan ditulis manual

**Pros**: Konten dapat disiapkan lebih awal. (basis: perbandingan terhadap PRD 19)

**Cons**: Link arsip berisiko mendahului checksum.

## Decision

**Chosen option**: Option 1, Manifest publik terverifikasi sebelum menampilkan unduhan. (basis: PRD 19, 31, WEB-01, WEB-02)

/features menjelaskan deployment, rollback, Worker, proxy dan audit menurut status tersedia, eksperimental atau rencana. /architecture menampilkan kontrol dan trafik, standalone dan banyak host, batas stateful serta tautan per peran. /download memuat OS, arsitektur, arsip, checksum dan petunjuk verifikasi. /releases mengacu pada catatan versi, perubahan yang memutus kompatibilitas, upgrade dan Docs versi itu. Gunakan fixture publik sebelum pipeline SCP-0039 tersedia.

## Rationale

Pengunjung hanya melihat paket yang tersedia. Pilihan ini penting pada M3 karena membantu pengunjung membedakan kemampuan teruji dan rencana. Daftar unduhan ditulis manual juga layak dipertimbangkan. Link arsip berisiko mendahului checksum.

## Feature design

### Interaksi dan aksesibilitas

Acuan [desain bersama SCP-0009](../brand/0001-bahasa-tampilan/index.md). ShellWeb dan navigasi publik bila tersedia. Konten utama berupa HTML statis. Pemuatan hanya untuk fitur tambahan. Jika data kosong, jelaskan ketersediaan. Saat gagal, sediakan tautan kembali atau coba lagi. Gunakan judul unik, deskripsi, canonical, Open Graph, sitemap, robots dan respons 404 yang benar. Uji keyboard, fokus kembali, label pembaca layar, kontras AA, teks status dan tabel bergulir pada 390, 768 serta 1440 px di kedua tema.

**Data model sketch** dan **State transitions**

Catatan unik per versi, OS dan arsitektur. Kandidat → manifest tervalidasi → terbit.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /download | GET | manifest rilis publik | tautan, checksum, versi dan status | Konten sintetis saja. Host arsip berada dalam daftar tujuan publik yang diizinkan. | Manifest kosong atau tidak sah meniadakan tautan unduh dan memberi penjelasan. Pertahankan situs valid sebelumnya bila build gagal. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /download | tautan, checksum, versi dan status | content/releases serta manifest berisi artefak dan checksum yang lolos validasi pipeline |
| Verifikasi | lima halaman terverifikasi | Bukti B01, B02, B03 dan bukti lokal terkait T25 |

**Key invariants** · Arsip belum tersedia, hash berbeda atau host asing tidak menghasilkan tombol unduh aktif.

**Security model** · Konten sintetis saja. Host arsip berada dalam daftar tujuan publik yang diizinkan.

**Failure modes** · Manifest kosong atau tidak sah meniadakan tautan unduh dan memberi penjelasan. Pertahankan situs valid sebelumnya bila build gagal.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan tautan, checksum, versi dan status sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Tambahkan fitur dan diagram arsitektur. Periksa status kemampuan dan tautan peran.
- AC-2 · Render tanpa Manager dan JavaScript dengan manifest kosong, salah dan sah.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T25. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/website/0002-fitur-dan-unduhan.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0028, SCP-0016 | Tambahkan fitur dan diagram arsitektur | status kemampuan dan tautan peran | AC-1 | 1 |
| B02 | B01 | Rangkai katalog dan riwayat | unduhan sesuai OS dan versi | AC-1 | 2 |
| B03 | B02 | Uji manifest dan SEO | tautan salah diblokir | AC-2 | 1 |
| B04 | B03 | Tinjau navigasi dan tulis proses pembaruan | lima halaman terverifikasi | AC-3 | 1 |

## Consequences

**Positive** · Pengunjung hanya melihat paket yang tersedia.

**Negative / tradeoffs** · Penerbitan tergantung integritas manifest.

**Neutral** · Frontend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan lima halaman terverifikasi dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 19, 31, WEB-01, WEB-02 dan [SCP-0038](../../scope/website/scope.md#scp-0038).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
