# 0006. Mengembalikan revisi sehat setelah kegagalan sebagian

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menjaga layanan ketika slot kedua gagal dan mendukung cancel serta rollback lewat terminal. Kompensasi sebagai deployment baru menjadi pendekatan yang diusulkan. Riwayat versi campuran tetap dapat dijelaskan.

[SCP-0029](../../scope/mandor-manager/scope.md#scp-0029) · M3 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 01, 03, 11, US-02, REL-01, REL-02, REL-03, CLI-03  
Prasyarat teknis · [SCP-0028](../mandor-console/0003-linimasa-https.md).  
Area sasaran · `crates/mandor-manager/`, `crates/mandor-jobs/`, `crates/mandor-cli/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Backend menangani bagian ini di `mandor-manager`. Menjaga layanan ketika slot kedua gagal dan mendukung cancel serta rollback lewat terminal.

Target M3 memerlukan bukti pada batas komponen ini. Rollback lokal selesai dalam lima menit. ACK yang hilang tidak melepas slot. Jika rollback gagal, versi sehat tetap tersedia dan status menjadi NeedsIntervention.

## Requirements

**User stories**

Sebagai operator, saya ingin mengembalikan revisi sehat setelah kegagalan sebagian. Tujuan saya adalah menjaga layanan ketika slot kedua gagal dan mendukung cancel serta rollback lewat terminal.

**Acceptance criteria**

- **AC-1**: Gagal readiness slot kedua memperlihatkan versi campuran lalu semua rute sehat kembali dalam lima menit dengan image lokal.
- **AC-2**: Pembatalan sebelum alih menjaga versi aktif. Saat ACK hilang, kedua slot tetap terlindungi sampai versi aktif terbukti dan rute aman diakui. Rollback gagal menyisakan endpoint sehat dan menghasilkan NeedsIntervention.
- **AC-3**: Rollback lokal selesai dalam lima menit. ACK yang hilang tidak melepas slot. Jika rollback gagal, versi sehat tetap tersedia dan status menjadi NeedsIntervention.

## Options considered

### Option 1: Kompensasi sebagai deployment baru

**Pros**: Riwayat versi campuran tetap dapat dijelaskan. (basis: PRD 01, 03, 11, US-02)

**Cons**: Slot yang sudah dilepas mungkin perlu dibuat ulang.

### Option 2: Memutar balik langkah yang sudah selesai

**Pros**: Sedikit catatan tambahan. (basis: perbandingan terhadap PRD 01)

**Cons**: Perintah lama dapat mengalahkan keputusan pemulihan.

## Decision

**Chosen option**: Option 1, Kompensasi sebagai deployment baru. (basis: PRD 01, 03, 11, US-02)

Jika belum ada pengiriman yang dapat mengalihkan trafik, deployment cancel menarik rute kandidat, menunggu ACK kemudian membersihkan. Setelah ada pergeseran, tandai upaya lama terminal dan buat kompensasi lebih tinggi dalam transaksi yang sama. Pilih revisi sukses terakhir dengan bukti observasi lengkap sebelum rilis bermasalah. rollback APP --revision ID menerima UUIDv7 atau nomor unik dalam service. Periksa digest, izin, konfigurasi, versi secret dan kompatibilitas skema. Pulihkan slot lama hangat atau buat ulang slot yang sudah dilepas. Migrasi database aplikasi tidak dibalik oleh Mandor. Perubahan skema tidak kompatibel ditandai manual-only. P1 memakai rencana pemulihan yang termasuk dalam persetujuan.

## Rationale

Riwayat versi campuran tetap dapat dijelaskan. Pilihan ini penting pada M3 karena menjaga layanan ketika slot kedua gagal dan mendukung cancel serta rollback lewat terminal. Memutar balik langkah yang sudah selesai juga layak dipertimbangkan. Perintah lama dapat mengalahkan keputusan pemulihan.

## Feature design

### Pembatalan ketika ACK hilang

Manager menyimpan identitas snapshot pemindahan dan daftar anggota wajib sesuai [SCP-0023](../mandor-gateway/0002-snapshot-dan-rute.md) dan [SCP-0025](0005-rilis-dua-slot/index.md) dalam transaksi penerbitan sebelum mengirim apa pun. Setelah pengiriman, ketiadaan ACK berarti hasil belum diketahui. Pertahankan kedua slot, lease dan reservasi. Jangan menyimpulkan bahwa trafik belum beralih dari timeout atau dari kiriman yang belum tercatat selesai.

Saat Cancel, ambil bukti versi aktif dari tiap Gateway. Jika semua masih memakai versi lama dan tidak ada pemindahan yang dapat tiba terlambat, tarik kandidat melalui snapshot baru. Jika salah satu sudah beralih atau hasilnya meragukan, pulihkan target sehat melalui snapshot kompensasi bernomor lebih tinggi. Ikuti aturan generation dan izin rollback. Tunggu ACK yang cocok dari seluruh anggota wajib atau bukti isolasi sesuai kebijakan, lalu drain dan periksa penghentian sebelum membersihkan. Bukti tidak lengkap mempertahankan karantina. Bila tidak ada target aman, tampilkan NeedsIntervention.

**Data model sketch** dan **State transitions**

Deployment lama → Cancelled atau Failed dengan rollback_of pada deployment pemulihan → Succeeded atau NeedsIntervention. Satu operasi aktif per service.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/deployments/{id}/rollback | POST | target_revision_id, alasan, kunci | deployment_id baru, generation, hasil per slot | Operator berizin. Otomatis hanya menuju revisi sehat kompatibel yang terikat pada rilis asal. | Target hilang, skema manual atau secret dicabut menghentikan otomatisasi. Pertahankan slot sehat dan tampilkan penyebab intervensi. --wait pada rilis asal keluar 6 bila dipulihkan otomatis. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/deployments/{id}/rollback | deployment_id baru, generation, hasil per slot | Revision dari services dan riwayat Succeeded, snapshot aktif dan probe. Durasi sejak persetujuan sampai ACK sehat terakhir |
| Batalkan pemindahan | Status per Gateway dan hak melepas slot | Snapshot pemindahan tersimpan, daftar anggota saat terbit, versi aktif beserta epoch, checksum dan identitas sertifikat pada Applied. Koneksi tersisa dari Gateway dan hasil stop dari Agent. |
| Verifikasi | panduan rollback dan intervensi | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T06, T24 |

**Key invariants** · Pembatalan sebelum alih menjaga versi aktif. Saat ACK hilang, kedua slot tetap terlindungi sampai versi aktif terbukti dan rute aman diakui. Rollback gagal menyisakan endpoint sehat dan menghasilkan NeedsIntervention.

**Security model** · Operator berizin. Otomatis hanya menuju revisi sehat kompatibel yang terikat pada rilis asal.

**Failure modes** · Target hilang, skema manual atau secret dicabut menghentikan otomatisasi. Pertahankan slot sehat dan tampilkan penyebab intervensi. --wait pada rilis asal keluar 6 bila dipulihkan otomatis.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan deployment_id baru, generation, hasil per slot sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Tautkan deployment asal dan kompensasi. Periksa generation baru tanpa dua operasi aktif.
- AC-2 · Hilangkan ACK sesudah aktivasi, hentikan Manager, lalu batalkan saat tersambung kembali. Tahan port sampai seluruh bukti kompensasi cocok. Ulangi sebelum alih, setelah slot lama berhenti, serta dengan secret dicabut.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T06, T24. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0006-pemulihan-rilis.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0028 | Tautkan deployment asal dan kompensasi | generation baru tanpa dua operasi aktif | AC-1 | 1 |
| B02 | B01 | Rekonsiliasi versi aktif sebelum memproses cancel | kedua slot ditahan saat hasil belum pasti | AC-1 | 3 |
| B03 | B02 | Pulihkan revisi sehat lewat snapshot kompensasi | versi lebih tinggi diakui sebelum cleanup | AC-1 | 2 |
| B04 | B03 | Hubungkan CLI cancel dan rollback | hasil terminal sesuai CLI-05 | AC-1 | 2 |
| B05 | B04 | Uji batas lima menit, ACK hilang dan rollback gagal | jejak ACK, lease dan NeedsIntervention | AC-2 | 2 |
| B06 | B05 | Susun prosedur skema manual | panduan rollback dan intervensi | AC-3 | 1 |

## Consequences

**Positive** · Riwayat versi campuran tetap dapat dijelaskan.

**Negative / tradeoffs** · Slot yang sudah dilepas mungkin perlu dibuat ulang.

**Neutral** · Backend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan rollback dan intervensi dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 01, 03, 11, US-02, REL-01, REL-02, REL-03, CLI-03 dan [SCP-0029](../../scope/mandor-manager/scope.md#scp-0029).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
