# 0003. Menyediakan panduan operasi produksi dan salinan tertutup

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Membantu operator menangani kegagalan otomasi dengan panduan yang cocok. Panduan produksi berpasangan dengan kegagalan nyata menjadi pendekatan yang diusulkan. Operator dapat menguji prosedur di jaringan tertutup.

[SCP-0049](../../scope/docs/scope.md#scp-0049) · M4 · P1 · docs · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 19, 31, DOC-01, DOC-03, DOC-04, REPO-04  
Prasyarat teknis · [SCP-0048](../mandor-console/0006-integrasi-produksi.md).  
Area sasaran · `apps/docs/`, `content/docs/`, `content/releases/`.

Tambahan produksi sesudah pilot. Semua syarat P0 tetap berlaku.

## Context

Tim Konten menangani bagian ini di `docs`. Membantu operator menangani kegagalan otomasi dengan panduan yang cocok.

Target M4 memerlukan bukti pada batas komponen ini. Panduan versi kandidat lulus pemeriksaan perintah dan dapat diikuti saat akses internet dimatikan.

## Requirements

**User stories**

Sebagai pembaca panduan, saya ingin menyediakan panduan operasi produksi dan salinan tertutup. Tujuan saya adalah membantu operator menangani kegagalan otomasi dengan panduan yang cocok.

**Acceptance criteria**

- **AC-1**: Seluruh panduan produksi dapat dicari dan diikuti tanpa internet dari salinan statis sesuai versi.
- **AC-2**: Bantuan tidak menyertakan ID privat. Perubahan panduan saja tidak memicu perubahan cluster.
- **AC-3**: Panduan versi kandidat lulus pemeriksaan perintah dan dapat diikuti saat akses internet dimatikan.

## Options considered

### Option 1: Panduan produksi berpasangan dengan kegagalan nyata

**Pros**: Operator dapat menguji prosedur di jaringan tertutup. (basis: PRD 19, 31, DOC-01, DOC-03)

**Cons**: Perubahan perilaku perlu memperbarui beberapa panduan.

### Option 2: Catatan perubahan saja

**Pros**: Lebih cepat diterbitkan. (basis: perbandingan terhadap PRD 19)

**Cons**: Tidak menunjukkan langkah pemulihan per kasus.

## Decision

**Chosen option**: Option 1, Panduan produksi berpasangan dengan kegagalan nyata. (basis: PRD 19, 31, DOC-01, DOC-03)

Tambahkan panduan GitHub, Build, rotasi kredensial, persetujuan, ACME, dua Gateway, drain terjadwal, notifikasi, WAL dan restore. Setiap topik memuat kondisi awal, langkah, hasil, pengecekan, gejala gagal dan pemulihan. Perbarui referensi CLI termasuk build join dan build start. Kaitkan catatan breaking changes, kompatibilitas dan upgrade ke paket kandidat. Alias latest berpindah hanya setelah keputusan rilis.

## Rationale

Operator dapat menguji prosedur di jaringan tertutup. Pilihan ini penting pada M4 karena membantu operator menangani kegagalan otomasi dengan panduan yang cocok. Catatan perubahan saja juga layak dipertimbangkan. Tidak menunjukkan langkah pemulihan per kasus.

## Feature design

### Interaksi dan aksesibilitas

Acuan [desain bersama SCP-0009](../brand/0001-bahasa-tampilan/index.md). ShellWeb dan navigasi publik bila tersedia. Konten utama berupa HTML statis. Pemuatan hanya untuk fitur tambahan. Jika data kosong, jelaskan ketersediaan. Saat gagal, sediakan tautan kembali atau coba lagi. Gunakan judul unik, deskripsi, canonical, Open Graph, sitemap, robots dan respons 404 yang benar. Uji keyboard, fokus kembali, label pembaca layar, kontras AA, teks status dan tabel bergulir pada 390, 768 serta 1440 px di kedua tema.

### Bukti untuk panduan insiden

Perlihatkan cara mengenali commit usang walaupun digest sama, menelusuri pemilik token tanpa menampilkan kredensial dan meminta pemeriksa berbeda. Latih rekonsiliasi order Unknown tanpa membuat pesanan kedua, pemisahan CA staging dan produksi, serta jadwal Paused yang memerlukan jendela baru. Sertakan pengukuran RPO dari penanda yang pulih dan isolasi sebelum penerbitan epoch.

**Data model sketch** dan **State transitions**

Kandidat dokumentasi → paket versi → verifikasi tertutup → publikasi terpisah. Konten berdasarkan locale dan versi produk.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Paket Docs P1 | Lokal atau integrasi | versi, metadata CLI, skema dan contoh | artikel, hasil pencarian, tautan bantuan | Konten tersanitasi untuk pengunjung publik dan mirror internal tanpa data instalasi. | Tautan hilang atau versi CLI tak cocok menahan publikasi. Pertahankan paket stabil sebelumnya. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Paket Docs P1 | artikel, hasil pencarian, tautan bantuan | content/docs dan content/releases, spesifikasi CLI serta catatan operasi kandidat |
| Verifikasi | paket Docs sesuai versi | Bukti B01, B02, B03 dan bukti lokal terkait T26, T28 |

**Key invariants** · Bantuan tidak menyertakan ID privat. Perubahan panduan saja tidak memicu perubahan cluster.

**Security model** · Konten tersanitasi untuk pengunjung publik dan mirror internal tanpa data instalasi.

**Failure modes** · Tautan hilang atau versi CLI tak cocok menahan publikasi. Pertahankan paket stabil sebelumnya.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan artikel, hasil pencarian, tautan bantuan sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Dokumentasikan HEAD, promosi dan pemilik token. Periksa prosedur build dan persetujuan dua orang.
- AC-2 · Ikuti diagnosis approval usang serta kegagalan ACME pada salinan offline.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T26, T28. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/docs/0003-panduan-produksi.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0048 | Dokumentasikan HEAD, promosi dan pemilik token | prosedur build dan persetujuan dua orang | AC-1 | 1 |
| B02 | B01 | Lengkapi panduan order tak pasti, drain dan restore | panduan insiden produksi | AC-1 | 2 |
| B03 | B02 | Validasi perintah dan tautan | referensi kandidat cocok | AC-2 | 1 |
| B04 | B03 | Uji salinan tertutup dan tinjau rilis | paket Docs sesuai versi | AC-3 | 1 |

## Consequences

**Positive** · Operator dapat menguji prosedur di jaringan tertutup.

**Negative / tradeoffs** · Perubahan perilaku perlu memperbarui beberapa panduan.

**Neutral** · Konten menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan paket Docs sesuai versi dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 19, 31, DOC-01, DOC-03, DOC-04, REPO-04 dan [SCP-0049](../../scope/docs/scope.md#scp-0049).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
