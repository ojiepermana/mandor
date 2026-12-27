# 0005. Menerbitkan artefak sesuai dampak perubahan

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mencegah perubahan konten mengubah instalasi privat. Graf dampak dengan publikasi terpisah menjadi pendekatan yang diusulkan. Artikel dapat terbit tanpa rilis binary.

[SCP-0039](../../scope/_root/operasi.md#scp-0039) · M3 · P0 · _root · CROSS-CUTTING · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 19, 31, REPO-02, REPO-03, REPO-04, UI-00A  
Prasyarat teknis · [SCP-0036](../mandor-console/0005-administrasi-instalasi.md), [SCP-0037](../docs/0002-panduan-operasi.md), [SCP-0038](../website/0002-fitur-dan-unduhan.md).  
Area sasaran · `.github/workflows/`, `scripts/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Platform menangani bagian ini di `_root`. Mencegah perubahan konten mengubah instalasi privat.

Target M3 memerlukan bukti pada batas komponen ini. Perubahan artikel hanya menerbitkan Docs dan perubahan skema menguji semua konsumen terkait.

## Requirements

**User stories**

Sebagai pengelola platform, saya ingin menerbitkan artefak sesuai dampak perubahan. Tujuan saya adalah mencegah perubahan konten mengubah instalasi privat.

**Acceptance criteria**

- **AC-1**: Checkout bersih meregenerasi SDK, membangun binary dan tiga aplikasi tanpa perubahan lockfile atau dependensi privat bocor.
- **AC-2**: Artikel saja hanya menerbitkan Docs. Skema manifest bersama menguji semua konsumen tanpa deployment otomatis.
- **AC-3**: Perubahan artikel hanya menerbitkan Docs dan perubahan skema menguji semua konsumen terkait.

## Options considered

### Option 1: Graf dampak dengan publikasi terpisah

**Pros**: Artikel dapat terbit tanpa rilis binary. (basis: PRD 19, 31, REPO-02, REPO-03)

**Cons**: Peta dependensi harus mengikuti perubahan struktur.

### Option 2: Menjalankan seluruh pipeline untuk tiap perubahan

**Pros**: Sedikit aturan klasifikasi. (basis: perbandingan terhadap PRD 19)

**Cons**: Perubahan kecil menghabiskan runner Linux khusus.

## Decision

**Chosen option**: Option 1, Graf dampak dengan publikasi terpisah. (basis: PRD 19, 31, REPO-02, REPO-03)

CI membedakan validasi dan publikasi. Perubahan tak dikenal menjalankan semua pemeriksaan tanpa deploy. Website menguji prerender, SEO, aksesibilitas dan integritas unduhan. Docs memakai bun run check:docs, tautan, contoh dan pencarian. Console serta SDK menguji RBAC, REST, SSE, navigasi dan bundle dengan Manager versi sama. Perubahan tema, peer atau lock web memicu tiga build dan pemeriksaan ukuran. Kontrak bersama melibatkan generator, kompatibilitas dua versi, CLI, SDK, Docs dan Linux. Binary, runtime atau migrasi memerlukan uji upgrade, rollback dan gangguan.

## Rationale

Artikel dapat terbit tanpa rilis binary. Pilihan ini penting pada M3 karena mencegah perubahan konten mengubah instalasi privat. Menjalankan seluruh pipeline untuk tiap perubahan juga layak dipertimbangkan. Perubahan kecil menghabiskan runner Linux khusus.

## Standard definition

**Canonical pattern** · Artikel Docs → validasi konten → paket Docs saja. **Replaces** · Publikasi cluster otomatis akibat perubahan situs. **Enforcement** · Aturan wajib di `.github/workflows/` dan uji graf dampak. **Rollout** · Berlaku pada kandidat pilot pertama dan berikutnya. **Exceptions** · Tidak ada jalur langsung dari CI konten ke cluster.

Keluaran binary berisi unit systemd, konfigurasi contoh tanpa secret, checksum, SBOM dan catatan rilis. Perubahan memiliki uji penerimaan, dampak migrasi, bukti otorisasi, telemetri dan panduan pemulihan.

**Data model sketch** dan **State transitions**

Satu commit → himpunan target → artefak tervalidasi → publikasi sesuai izin. Versi produk menyatukan binary, Console dan Docs. Website memakai commit.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| CI dan pipeline rilis | Lokal atau integrasi | commit, diff, versi dan arsitektur | target, arsip, checksum, SBOM dan manifest | Runner publikasi terpisah, perubahan konten tanpa akses mutasi cluster. Tidak ada kredensial pada paket. | Drift generator, lock berubah atau checksum gagal menahan rilis. Kembali ke manifest sah sebelumnya. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| CI dan pipeline rilis | target, arsip, checksum, SBOM dan manifest | Graf dampak dari path, hasil uji dan hash berkas final. Manifest hanya merujuk arsip yang sudah tersedia |
| Verifikasi | prosedur penerbitan dan pembatalan | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T27, T28 |

**Key invariants** · Artikel saja hanya menerbitkan Docs. Skema manifest bersama menguji semua konsumen tanpa deployment otomatis.

**Security model** · Runner publikasi terpisah, perubahan konten tanpa akses mutasi cluster. Tidak ada kredensial pada paket.

**Failure modes** · Drift generator, lock berubah atau checksum gagal menahan rilis. Kembali ke manifest sah sebelumnya.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan target, arsip, checksum, SBOM dan manifest sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Klasifikasikan perubahan dan konsumen. Periksa matriks pemicu per path.
- AC-2 · Bandingkan dua perubahan T28 dan simulasikan arsip belum tersedia ketika manifest dibentuk.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T27, T28. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/_root/0005-artefak-terpisah.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0036, SCP-0037, SCP-0038 | Klasifikasikan perubahan dan konsumen | matriks pemicu per path | AC-1 | 1 |
| B02 | B01 | Rangkai build terkunci dan pemeriksaan drift | checkout bersih dapat diulang | AC-1 | 2 |
| B03 | B02 | Kemas binary, Console, unit dan konfigurasi | arsip per arsitektur serta SBOM | AC-1 | 2 |
| B04 | B03 | Pisahkan publikasi dua situs | manifest setelah checksum tersedia | AC-1 | 2 |
| B05 | B04 | Uji dua perubahan dan kegagalan publikasi | jejak T27 dan T28 | AC-2 | 1 |
| B06 | B05 | Tinjau daftar selesai serta catatan versi | prosedur penerbitan dan pembatalan | AC-3 | 1 |

## Consequences

**Positive** · Artikel dapat terbit tanpa rilis binary.

**Negative / tradeoffs** · Peta dependensi harus mengikuti perubahan struktur.

**Neutral** · Platform menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan prosedur penerbitan dan pembatalan dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 19, 31, REPO-02, REPO-03, REPO-04, UI-00A dan [SCP-0039](../../scope/_root/operasi.md#scp-0039).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
