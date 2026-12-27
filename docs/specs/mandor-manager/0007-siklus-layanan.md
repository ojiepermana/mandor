# 0007. Mempromosikan digest, mengubah skala dan menghapus layanan

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Melindungi konfigurasi tujuan dan mempertahankan audit saat layanan dihentikan. Promosi digest dengan konfigurasi tujuan menjadi pendekatan yang diusulkan. Kredensial tidak berpindah antarlingkungan.

[SCP-0030](../../scope/mandor-manager/scope.md#scp-0030) · M3 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 08, 11, APP-02, APP-03, REL-03, CLI-03  
Prasyarat teknis · [SCP-0029](0006-pemulihan-rilis.md).  
Area sasaran · `crates/mandor-manager/`, `crates/mandor-cli/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Backend menangani bagian ini di `mandor-manager`. Melindungi konfigurasi tujuan dan mempertahankan audit saat layanan dihentikan.

Target M3 memerlukan bukti pada batas komponen ini. Promosi tanpa secret tujuan tertolak, skala nol menunggu drain dan hapus menunggu bukti pembersihan.

## Requirements

**User stories**

Sebagai operator, saya ingin mempromosikan digest, mengubah skala dan menghapus layanan. Tujuan saya adalah melindungi konfigurasi tujuan dan mempertahankan audit saat layanan dihentikan.

**Acceptance criteria**

- **AC-1**: Promosi memakai digest sama dan hanya referensi tujuan. Scale tiga lalu nol menjaga konfigurasi setelah drain.
- **AC-2**: Slug salah atau tanpa konfirmasi menghentikan aksi. Audit tetap dapat dibaca setelah penghapusan.
- **AC-3**: Promosi tanpa secret tujuan tertolak, skala nol menunggu drain dan hapus menunggu bukti pembersihan.

## Options considered

### Option 1: Promosi digest dengan konfigurasi tujuan

**Pros**: Kredensial tidak berpindah antarlingkungan. (basis: PRD 08, 11, APP-02, APP-03)

**Cons**: Target harus lengkap sebelum promosi.

### Option 2: Menyalin seluruh draft sumber

**Pros**: Memudahkan penyiapan awal. (basis: perbandingan terhadap PRD 08)

**Cons**: Konfigurasi sumber dapat terbawa ke produksi.

## Decision

**Chosen option**: Option 1, Promosi digest dengan konfigurasi tujuan. (basis: PRD 08, 11, APP-02, APP-03)

POST /services/{id}/promotions menerima source_revision_id. Salin digest saja, resolusi domain, variabel, registry, versi secret, kuota dan placement dari tujuan. Scale APP --replicas N menetapkan jumlah absolut. Kenaikan membuat slot hilang, penurunan memensiunkan slot bernomor terbesar secara aman. Nol memerlukan pengakuan downtime dan tetap menyimpan konfigurasi. DELETE /services/{id} membutuhkan slug, alasan dan pemeriksaan dependensi. Arsip proyek menunggu semua beban dan rute tertangani.

## Rationale

Kredensial tidak berpindah antarlingkungan. Pilihan ini penting pada M3 karena melindungi konfigurasi tujuan dan mempertahankan audit saat layanan dihentikan. Menyalin seluruh draft sumber juga layak dipertimbangkan. Konfigurasi sumber dapat terbawa ke produksi.

## Feature design

### Asal image ketika persetujuan P1 berlaku

Salin hanya digest sebagai isi aplikasi. Pertahankan kaitan baca ke sumber revisi dan build terverifikasi untuk audit dan pemeriksaan [SCP-0043](0010-persetujuan-produksi.md). Untuk sumber Git, tampilkan kembali repository, branch, SHA dan build_id pada usulan tujuan. Jangan mengubah asal menjadi OCI langsung karena promosi memakai digest. Buat preview serta permintaan untuk tujuan dengan versi secret tujuan. Uji perubahan SHA dengan digest tetap sebelum konsumsi.

**Data model sketch** dan **State transitions**

Service aktif → berhenti atau Deleting → terhapus terkonfirmasi. Deployment scale dan stop menaikkan generation. Audit terpisah.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/services/{id}/scale | POST | replicas, konfirmasi, versi | target, slot dan deployment_id | Promosi oleh pemilik proyek, scale oleh operator, penghapusan terbatas pengelola dengan cakupan tujuan. | Secret tujuan hilang memberi 422 per bidang. Dependensi aktif memberi 409. ACK hilang mempertahankan Deleting dan lease. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/services/{id}/scale | target, slot dan deployment_id | Nilai absolut pengguna, reservasi scheduler dan langkah drain terdahulu |
| Verifikasi | panduan promosi, stop dan hapus | Bukti B01, B02, B03, B04 dan bukti lokal terkait T03, T24 |

**Key invariants** · Slug salah atau tanpa konfirmasi menghentikan aksi. Audit tetap dapat dibaca setelah penghapusan.

**Security model** · Promosi oleh pemilik proyek, scale oleh operator, penghapusan terbatas pengelola dengan cakupan tujuan.

**Failure modes** · Secret tujuan hilang memberi 422 per bidang. Dependensi aktif memberi 409. ACK hilang mempertahankan Deleting dan lease.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan target, slot dan deployment_id sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Bangun preview promosi dari tujuan. Periksa diff tujuan tanpa secret sumber.
- AC-2 · Hilangkan secret produksi, ulangi dengan referensi sah dan coba hapus sebelum rute ditarik.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T03, T24. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0007-siklus-layanan.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0029 | Bangun preview promosi dari tujuan | diff tujuan tanpa secret sumber | AC-1 | 1 |
| B02 | B01 | Hubungkan skala absolut dan CLI | tiga slot lalu nol terkonfirmasi | AC-1 | 2 |
| B03 | B02 | Tambahkan penghapusan bertahap | pembersihan dapat dilanjutkan | AC-1 | 2 |
| B04 | B03 | Uji tabrakan dan dependensi aktif | penolakan dan audit tersimpan | AC-2 | 1 |
| B05 | B04 | Catat prosedur pemulihan layanan | panduan promosi, stop dan hapus | AC-3 | 1 |

## Consequences

**Positive** · Kredensial tidak berpindah antarlingkungan.

**Negative / tradeoffs** · Target harus lengkap sebelum promosi.

**Neutral** · Backend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan promosi, stop dan hapus dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 08, 11, APP-02, APP-03, REL-03, CLI-03 dan [SCP-0030](../../scope/mandor-manager/scope.md#scp-0030).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
