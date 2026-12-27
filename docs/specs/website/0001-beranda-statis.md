# 0001. Membuka beranda dan tautan instalasi secara statis

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menjelaskan manfaat dan batas produk dengan contoh sintetis. Beranda prerender dengan tautan versi stabil menjadi pendekatan yang diusulkan. Panduan dapat dicapai tanpa menunggu JavaScript.

[SCP-0016](../../scope/website/scope.md#scp-0016) · M1 · P0 · website · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 19, UI-00, WEB-01, WEB-02  
Prasyarat teknis · [SCP-0009](../brand/0001-bahasa-tampilan/index.md).  
Area sasaran · `apps/website/`, `packages/web-shared/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Frontend menangani bagian ini di `website`. Menjelaskan manfaat dan batas produk dengan contoh sintetis.

Target M1 memerlukan bukti pada batas komponen ini. Konten utama dan kedua tautan panduan terbaca tanpa skrip atau Manager.

## Requirements

**User stories**

Sebagai pengunjung, saya ingin membuka beranda dan tautan instalasi secara statis. Tujuan saya adalah menjelaskan manfaat dan batas produk dengan contoh sintetis.

**Acceptance criteria**

- **AC-1**: Konten, tautan dan contoh dapat dibaca tanpa JavaScript serta tanpa Manager, dengan judul dan canonical unik.
- **AC-2**: Tidak ada panggilan API admin. URL salah menjawab 404, bukan beranda berkode 200.
- **AC-3**: Konten utama dan kedua tautan panduan terbaca tanpa skrip atau Manager.

## Options considered

### Option 1: Beranda prerender dengan tautan versi stabil

**Pros**: Panduan dapat dicapai tanpa menunggu JavaScript. (basis: PRD 19, UI-00, WEB-01, WEB-02)

**Cons**: Pergantian rilis memerlukan render ulang.

### Option 2: Konten dibaca saat browser aktif

**Pros**: Rilis terbaru langsung terlihat. (basis: perbandingan terhadap PRD 19)

**Cons**: Halaman bergantung pada skrip klien.

## Decision

**Chosen option**: Option 1, Beranda prerender dengan tautan versi stabil. (basis: PRD 19, UI-00, WEB-01, WEB-02)

Rute / memuat judul, masalah pengguna, alur OCI ke Gateway, manfaat, batas kesiapan, contoh Console sintetis, Mulai instalasi dan Baca dokumentasi. Kedua aksi memakai origin dan base path Docs dari konfigurasi publik. Target quickstart satu klik ke rilis stabil. Sebelum stabil tersedia, tandai panduan evaluasi secara eksplisit. Diagram memiliki padanan teks. Tidak ada klaim benchmark tanpa pengukuran.

## Rationale

Panduan dapat dicapai tanpa menunggu JavaScript. Pilihan ini penting pada M1 karena menjelaskan manfaat dan batas produk dengan contoh sintetis. Konten dibaca saat browser aktif juga layak dipertimbangkan. Halaman bergantung pada skrip klien.

## Feature design

### Interaksi dan aksesibilitas

Acuan [desain bersama SCP-0009](../brand/0001-bahasa-tampilan/index.md). ShellWeb dan navigasi publik bila tersedia. Konten utama berupa HTML statis. Pemuatan hanya untuk fitur tambahan. Jika data kosong, jelaskan ketersediaan. Saat gagal, sediakan tautan kembali atau coba lagi. Gunakan judul unik, deskripsi, canonical, Open Graph, sitemap, robots dan respons 404 yang benar. Uji keyboard, fokus kembali, label pembaca layar, kontras AA, teks status dan tabel bergulir pada 390, 768 serta 1440 px di kedua tema.

**Data model sketch** dan **State transitions**

Metadata publik per locale dan versi. Build → prerender → distribusi statis.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| / | GET | origin dan path publik | judul, ringkasan, tautan | Pengunjung anonim. Tanpa data organisasi atau SDK Console. | Manifest kosong menampilkan belum tersedia. Jika target panduan hilang, tahan publikasi dan pertahankan halaman lama. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET / | judul, ringkasan, tautan | Konten produk, konfigurasi Docs dan manifest rilis publik terverifikasi |
| Verifikasi | laporan navigasi beranda | Bukti B01, B02, B03 dan bukti lokal terkait T25 |

**Key invariants** · Tidak ada panggilan API admin. URL salah menjawab 404, bukan beranda berkode 200.

**Security model** · Pengunjung anonim. Tanpa data organisasi atau SDK Console.

**Failure modes** · Manifest kosong menampilkan belum tersedia. Jika target panduan hilang, tahan publikasi dan pertahankan halaman lama.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan judul, ringkasan, tautan sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Rangkai beranda dan contoh sintetis. Periksa konten utama statis.
- AC-2 · Buka dengan skrip mati dan origin admin tidak tersedia lalu periksa teks utama dan tautan.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T25. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/website/0001-beranda-statis.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0009 | Rangkai beranda dan contoh sintetis | konten utama statis | AC-1 | 1 |
| B02 | B01 | Hubungkan tindakan dan metadata | tautan instalasi satu langkah | AC-1 | 1 |
| B03 | B02 | Uji prerender dan halaman hilang | HTML mandiri serta 404 benar | AC-2 | 1 |
| B04 | B03 | Periksa aksesibilitas dan tulis panduan publikasi | laporan navigasi beranda | AC-3 | 1 |

## Consequences

**Positive** · Panduan dapat dicapai tanpa menunggu JavaScript.

**Negative / tradeoffs** · Pergantian rilis memerlukan render ulang.

**Neutral** · Frontend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan laporan navigasi beranda dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 19, UI-00, WEB-01, WEB-02 dan [SCP-0016](../../scope/website/scope.md#scp-0016).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
