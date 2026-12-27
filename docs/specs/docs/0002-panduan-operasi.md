# 0002. Menemukan dan mengikuti panduan pemulihan dari Console

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menyediakan pencarian lokal, referensi tervalidasi dan bantuan sesuai versi. Indeks lokal per bahasa dan versi menjadi pendekatan yang diusulkan. Panduan dapat dicari tanpa akses keluar.

[SCP-0037](../../scope/docs/scope.md#scp-0037) · M3 · P0 · docs · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 19, 24, DOC-01, DOC-02, DOC-03, DOC-04, CLI-04, REPO-04  
Prasyarat teknis · [SCP-0034](../mandor-console/0004-operasi-dan-trafik.md), [SCP-0035](../_root/0004-backup-dan-upgrade/index.md), [SCP-0017](0001-panduan-berversi.md).  
Area sasaran · `apps/docs/`, `content/docs/`, `apps/mandor-console/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Konten menangani bagian ini di `docs`. Menyediakan pencarian lokal, referensi tervalidasi dan bantuan sesuai versi.

Target M3 memerlukan bukti pada batas komponen ini. Pengguna dapat mencari rollback pada salinan statis tertutup, menyalin perintah sah dan berpindah versi tanpa parameter privat.

## Requirements

**User stories**

Sebagai pembaca panduan, saya ingin menemukan dan mengikuti panduan pemulihan dari Console. Tujuan saya adalah menyediakan pencarian lokal, referensi tervalidasi dan bantuan sesuai versi.

**Acceptance criteria**

- **AC-1**: Cari rollback, ganti versi, salin perintah dan buka bantuan melalui salinan offline tanpa akses Manager.
- **AC-2**: CI menolak tautan, anchor, YAML atau opsi salah. Artikel internal dan parameter privat tidak bocor.
- **AC-3**: Pengguna dapat mencari rollback pada salinan statis tertutup, menyalin perintah sah dan berpindah versi tanpa parameter privat.

## Options considered

### Option 1: Indeks lokal per bahasa dan versi

**Pros**: Panduan dapat dicari tanpa akses keluar. (basis: PRD 19, 24, DOC-01, DOC-02)

**Cons**: Setiap versi memiliki artefak indeks sendiri.

### Option 2: Pencarian di layanan pusat

**Pros**: Satu indeks mudah diperbarui. (basis: perbandingan terhadap PRD 19)

**Cons**: Instalasi tertutup kehilangan pencarian.

## Decision

**Chosen option**: Option 1, Indeks lokal per bahasa dan versi. (basis: PRD 19, 24, DOC-01, DOC-02)

Panduan multi server meliputi join, CA, firewall, label dan drain. Deploy membahas registry, manifest, secret, probe, TLS, skala serta rollback dari dua klien. Operasi mencakup Worker offline, kesiapan gagal, rute tertunda, sertifikat, upgrade, backup, restore dan migrasi. Referensi opsi serta exit code dihasilkan dari metadata CLI. Skema, API publik, contoh error dan matriks versi mengikuti kontrak. Bantuan Console memetakan kode seperti PendingCapacity ke slug tetap dan versi Manager. Base URL dapat diganti salinan internal atau dinonaktifkan.

## Rationale

Panduan dapat dicari tanpa akses keluar. Pilihan ini penting pada M3 karena menyediakan pencarian lokal, referensi tervalidasi dan bantuan sesuai versi. Pencarian di layanan pusat juga layak dipertimbangkan. Instalasi tertutup kehilangan pencarian.

## Feature design

### Interaksi dan aksesibilitas

Acuan [desain bersama SCP-0009](../brand/0001-bahasa-tampilan/index.md). ShellWeb dan navigasi publik bila tersedia. Konten utama berupa HTML statis. Pemuatan hanya untuk fitur tambahan. Jika data kosong, jelaskan ketersediaan. Saat gagal, sediakan tautan kembali atau coba lagi. Gunakan judul unik, deskripsi, canonical, Open Graph, sitemap, robots dan respons 404 yang benar. Uji keyboard, fokus kembali, label pembaca layar, kontras AA, teks status dan tabel bergulir pada 390, 768 serta 1440 px di kedua tema.

### Latihan yang harus dapat diikuti operator

Gunakan data buatan untuk melatih pembatalan setelah ACK hilang, reservasi saat cordon dan restore tanpa satu node. Sertakan pemeriksaan sumber epoch independen serta syarat keluar dari karantina. Pada panduan [SCP-0040](../_root/0006-migrasi-percontohan.md), demonstrasikan penghentian konsumen di kedua arah, rasio 5xx terpisah, periode minimum 24 jam dan satu TTL serta perbedaan bukti lab dan pilot.

**Data model sketch** dan **State transitions**

Indeks unik locale dan version, berisi slug, judul dan teks publik. Kueri kosong → saran → hasil atau tanpa hasil.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /id/{versi}/{slug} | GET | versi Manager, kode bantuan | artikel, hasil pencarian dan perintah salin | Hanya konten publik. Jangan sertakan ID proyek, parameter sensitif, referrer privat atau token pada tautan. | Jika versi tidak memiliki artikel, tawarkan induk yang sesuai. Kegagalan clipboard tetap menampilkan perintah yang bisa dipilih. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /id/{versi}/{slug} | artikel, hasil pencarian dan perintah salin | Peta kode ke slug, heading Markdown, metadata CLI dan fixture dari examples |
| Verifikasi | salinan statis P0 siap diuji | Bukti B01, B02, B03, B04 dan bukti lokal terkait T26, T27 |

**Key invariants** · CI menolak tautan, anchor, YAML atau opsi salah. Artikel internal dan parameter privat tidak bocor.

**Security model** · Hanya konten publik. Jangan sertakan ID proyek, parameter sensitif, referrer privat atau token pada tautan.

**Failure modes** · Jika versi tidak memiliki artikel, tawarkan induk yang sesuai. Kegagalan clipboard tetap menampilkan perintah yang bisa dipilih.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan artikel, hasil pencarian dan perintah salin sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Tulis panduan deployment dan host. Periksa langkah dua klien dan prosedur batal.
- AC-2 · Nonaktifkan akses eksternal lalu ikuti panduan dari Console sampai pembatalan tindakan.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T26, T27. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/docs/0002-panduan-operasi.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0034, SCP-0035, SCP-0017 | Tulis panduan deployment dan host | langkah dua klien dan prosedur batal | AC-1 | 1 |
| B02 | B01 | Hasilkan referensi dan validasi contoh | opsi CLI dan YAML cocok | AC-1 | 2 |
| B03 | B02 | Buat indeks dan interaksi pencarian | pencarian lokal per versi | AC-1 | 2 |
| B04 | B03 | Integrasikan Bantuan Console | tautan tersanitasi dan dapat dimatikan | AC-2 | 1 |
| B05 | B04 | Uji paket tertutup serta koreksi panduan | salinan statis P0 siap diuji | AC-3 | 2 |

## Consequences

**Positive** · Panduan dapat dicari tanpa akses keluar.

**Negative / tradeoffs** · Setiap versi memiliki artefak indeks sendiri.

**Neutral** · Konten menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan salinan statis P0 siap diuji dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 19, 24, DOC-01, DOC-02, DOC-03, DOC-04, CLI-04, REPO-04 dan [SCP-0037](../../scope/docs/scope.md#scp-0037).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
