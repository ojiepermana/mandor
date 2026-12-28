# 0007. Mempromosikan digest, mengubah skala dan menghapus layanan

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Melindungi konfigurasi tujuan dan mempertahankan audit saat layanan dihentikan. Promosi digest dengan konfigurasi tujuan menjadi pendekatan yang diusulkan. Kredensial tidak berpindah antarlingkungan.

[SCP-0030](../../scope/mandor-manager/scope.md#scp-0030) · M3 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 08, 11, APP-02, APP-03, REL-03, CLI-03, REL-05<br>
Prasyarat teknis · [SCP-0029](0006-pemulihan-rilis.md).<br>
Area sasaran · `crates/mandor-manager/`, `crates/mandor-cli/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Backend menangani bagian ini di `mandor-manager`. Melindungi konfigurasi tujuan dan mempertahankan audit saat layanan dihentikan.

Target M3 memerlukan bukti pada batas komponen ini. Penghapusan tetap Deleting sampai rute ditarik, koneksi selesai dan proses berhenti. Saat dilanjutkan, satu penghapusan tuntas dengan jejak audit yang tetap dapat dibaca.

## Requirements

**User stories**

Sebagai operator, saya ingin mempromosikan digest, mengubah skala dan menghapus layanan. Tujuan saya adalah melindungi konfigurasi tujuan dan mempertahankan audit saat layanan dihentikan.

**Acceptance criteria**

- **AC-1**: Promosi mempertahankan digest dan menghitung ulang kelayakan rollback dari lingkungan tujuan. Scale tiga lalu nol mempertahankan konfigurasi setelah drain.
- **AC-2**: Secret tujuan yang hilang, slug yang salah dan konfirmasi wajib yang tidak ada menahan tindakan. Riwayat audit tetap tersedia setelah penghapusan.
- **AC-3**: Penghapusan tetap Deleting sampai rute ditarik, koneksi selesai dan proses berhenti. Saat dilanjutkan, satu penghapusan tuntas dengan jejak audit yang tetap dapat dibaca.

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

### Bukti tujuan sebelum promosi

Buat penilaian REL-05 dengan revisi sehat, image, versi secret, kapasitas dan bukti pemilik ERP milik environment tujuan. Jangan menyalin izin, bukti skema atau kelayakan rollback dari sumber. Periksa lagi saat promosi dikonsumsi. Jika penilaian berubah, tampilkan alasan dan minta tinjauan ulang sesuai [SCP-0018](0003-draft-dan-preview.md).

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
| Verifikasi | pembersihan tunggal dan audit terjaga | Bukti B01, B02, B03, B04 dan bukti lokal terkait T03, T24 |

**Key invariants** · Secret tujuan yang hilang, slug yang salah dan konfirmasi wajib yang tidak ada menahan tindakan. Riwayat audit tetap tersedia setelah penghapusan.

**Security model** · Promosi oleh pemilik proyek, scale oleh operator, penghapusan terbatas pengelola dengan cakupan tujuan.

**Failure modes** · Secret tujuan hilang memberi 422 per bidang. Dependensi aktif memberi 409. ACK hilang mempertahankan Deleting dan lease.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan target, slot dan deployment_id sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Promosikan digest yang sama ke dua environment dengan versi skema berbeda. Pastikan bukti asal tidak mengesahkan rollback tujuan. Naikkan skala ke tiga lalu nol dan periksa konfigurasi yang disimpan.
- AC-2 · Cabut secret tujuan sesudah preview, lalu uji slug salah dan konfirmasi kosong saat penghapusan. Pastikan versi dan rute aktif terjaga serta penolakan tercatat.
- AC-3 · T03, T24 · Tahan ACK penarikan rute saat hapus, mulai ulang Manager dan ulangi permintaan identik. Periksa status Deleting dan lease. Lengkapi ACK, drain serta bukti stop, kemudian baca audit pascapenghapusan.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0007-siklus-layanan.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0029 | Bangun preview dan validasi ulang bukti tujuan | digest tetap dan kelayakan khusus tujuan | AC-1 | 2 |
| B02 | B01 | Hubungkan skala absolut dan CLI | tiga slot lalu nol terkonfirmasi | AC-1 | 2 |
| B03 | B02 | Tambahkan penghapusan bertahap | pembersihan dapat dilanjutkan | AC-1 | 2 |
| B04 | B03 | Uji tabrakan dan dependensi aktif | penolakan dan audit tersimpan | AC-2 | 1 |
| B05 | B04 | Latih pelanjutan penghapusan dan tulis panduan | pembersihan tunggal dan audit terjaga | AC-3 | 1 |

## Consequences

**Positive** · Kredensial tidak berpindah antarlingkungan.

**Negative / tradeoffs** · Target harus lengkap sebelum promosi.

**Neutral** · Backend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan pembersihan tunggal dan audit terjaga dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 08, 11, APP-02, APP-03, REL-03, CLI-03, REL-05 dan [SCP-0030](../../scope/mandor-manager/scope.md#scp-0030).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
