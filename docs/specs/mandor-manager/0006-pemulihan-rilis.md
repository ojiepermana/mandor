# 0006. Mengembalikan revisi sehat setelah kegagalan sebagian

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menjaga layanan ketika slot kedua gagal dan mendukung cancel serta rollback lewat terminal. Kompensasi sebagai deployment baru menjadi pendekatan yang diusulkan. Riwayat versi campuran tetap dapat dijelaskan.

[SCP-0029](../../scope/mandor-manager/scope.md#scp-0029) · M3 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 01, 03, 11, 14, US-02, REL-01, REL-02, REL-03, CLI-03, DX-01, REL-04, REL-05, GW-04<br>
Prasyarat teknis · [SCP-0028](../mandor-console/0003-linimasa-https.md).<br>
Area sasaran · `crates/mandor-manager/`, `crates/mandor-jobs/`, `crates/mandor-cli/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Backend menangani bagian ini di `mandor-manager`. Menjaga layanan ketika slot kedua gagal dan mendukung cancel serta rollback lewat terminal.

Target M3 memerlukan bukti pada batas komponen ini. Perubahan skema ERP atau pencabutan secret setelah preview menghentikan otomasi yang tidak lagi layak. Kedua klien menampilkan mode, alasan, bukti dan tindakan aman.

## Requirements

**User stories**

Sebagai operator, saya ingin mengembalikan revisi sehat setelah kegagalan sebagian. Tujuan saya adalah menjaga layanan ketika slot kedua gagal dan mendukung cancel serta rollback lewat terminal.

**Acceptance criteria**

- **AC-1**: Jika slot kedua gagal, tampilkan versi campuran dan pulihkan rute sehat dengan image lokal dalam lima menit sejak persetujuan. Kompensasi A mempertahankan rute B yang lebih baru.
- **AC-2**: Cancel sebelum alih menjaga versi lama. Jika ACK hilang atau uji baca gagal, lindungi slot yang masih diperlukan. Saat pemulihan gagal, pertahankan endpoint sehat dan tampilkan NeedsIntervention.
- **AC-3**: Perubahan skema ERP atau pencabutan secret setelah preview menghentikan otomasi yang tidak lagi layak. Kedua klien menampilkan mode, alasan, bukti dan tindakan aman.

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

### Penilaian ulang dan pemulihan lintas layanan

Baca ulang bukti [SCP-0018](0003-draft-dan-preview.md) sebelum mengirim perintah pemulihan. Periksa revisi atau digest asal dan tujuan, environment, versi skema ERP, masa berlaku dan pencabutan bukti pemilik, ketersediaan image, konfigurasi, versi secret, izin dan kapasitas. Cocokkan keadaan yang diperiksa dengan versi tersimpan dalam transaksi. Jika penilaian berubah, hentikan otomasi dan jelaskan perubahan. Pada P1 periksa juga rencana yang disetujui. Pada mode `manual`, pemilik harus mengikuti prosedur skema sebelum evaluasi ulang. Mode `blocked` memerlukan pemenuhan prasyarat, misalnya penggantian secret yang dicabut melalui revisi sah. Otomasi hanya boleh berlanjut pada mode `automatic`. Tanpa target layak, pertahankan versi sehat dan arahkan operator ke prosedur intervensi yang berlaku.

Untuk A dan B yang berbagi grup, baca snapshot penuh terbaru di bawah kunci grup dan epoch menurut [SCP-0025](0005-rilis-dua-slot/index.md). Susun ulang bila versi dasar telah berubah. Ubah hanya rute A yang dipulihkan, termasuk ketika ACK lama A tiba setelah B berhasil. Simpan snapshot bernomor lebih tinggi beserta outbox dan anggota wajib. Konfirmasikan bahwa trafik B tetap di revisi barunya. Periksa bukti aktivasi, drain dan stop sebelum melepaskan reservasi atau port A.

### Waktu yang dilihat operator

Catat saat gejala pertama terlihat, diagnosis benar, permintaan pemulihan, persetujuan atau pemicu otomatis, ACK sehat terakhir dan konfirmasi klien. Pisahkan durasi diagnosis, menunggu persetujuan dan eksekusi. Untuk otomasi, tandai tahap persetujuan yang tidak berlaku. Laporkan durasi dari gejala sampai layanan terbukti pulih di sisi klien di samping KPI lima menit dari persetujuan sampai ACK sehat terakhir dengan image lokal. Tandai durasi yang tidak dapat dihitung bila bukti waktunya hilang.

**Data model sketch** dan **State transitions**

Deployment lama → Cancelled atau Failed dengan rollback_of pada deployment pemulihan → Succeeded atau NeedsIntervention. Satu operasi aktif per service.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/deployments/{id}/rollback | POST | target_revision_id, alasan, kunci | deployment_id baru, generation, hasil per slot | Operator berizin. Otomatis hanya menuju revisi sehat kompatibel yang terikat pada rilis asal. | Target hilang, skema manual atau secret dicabut menghentikan otomatisasi. Pertahankan slot sehat dan tampilkan penyebab intervensi. --wait pada rilis asal keluar 6 bila dipulihkan otomatis. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/deployments/{id}/rollback | deployment_id baru, generation, hasil per slot | Riwayat Succeeded, snapshot aktif, probe, hasil baca ERP dan bukti REL-05. Durasi sejak persetujuan sampai ACK sehat terakhir |
| Batalkan pemindahan | Status per Gateway dan hak melepas slot | Snapshot pemindahan tersimpan, daftar anggota saat terbit, versi aktif beserta epoch, checksum dan identitas sertifikat pada Applied. Koneksi tersisa dari Gateway dan hasil stop dari Agent. |
| Verifikasi | mode, alasan dan prosedur manual di dua klien | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T06, T09, T24, T29 |

**Key invariants** · Cancel sebelum alih menjaga versi lama. Jika ACK hilang atau uji baca gagal, lindungi slot yang masih diperlukan. Saat pemulihan gagal, pertahankan endpoint sehat dan tampilkan NeedsIntervention.

**Security model** · Operator berizin. Otomatis hanya menuju revisi sehat kompatibel yang terikat pada rilis asal.

**Failure modes** · Target hilang, skema manual atau secret dicabut menghentikan otomatisasi. Pertahankan slot sehat dan tampilkan penyebab intervensi. --wait pada rilis asal keluar 6 bila dipulihkan otomatis.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan deployment_id baru, generation, hasil per slot sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Di grup bersama, tunda ACK A sesudah aktivasi, selesaikan B dan mulai ulang Manager. Gagalkan slot kedua A, pulihkan A dan cocokkan respons kedua layanan dari luar. Ukur durasi sejak persetujuan hingga ACK sehat terakhir.
- AC-2 · Batalkan sebelum alih, sesudah aktivasi tanpa ACK dan setelah slot lama berhenti. Bandingkan lease, rute dan bukti stop. Ulangi dengan /ready 200 tetapi uji baca kandidat gagal. Jika kompensasi gagal, periksa NeedsIntervention dan jangkau endpoint sehat.
- AC-3 · T06, T09, T24, T29 · Setelah preview, ubah versi skema ERP. Pada putaran lain cabut secret revisi target. Coba rollback, bandingkan alasan serta panduan di CLI dan Console dan verifikasi tidak ada perintah pemulihan otomatis. Ulangi setelah bukti sah diperbarui.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0006-pemulihan-rilis.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0028 | Tautkan deployment asal dan kompensasi | generation baru tanpa dua operasi aktif | AC-1 | 1 |
| B02 | B01 | Rekonsiliasi versi aktif sebelum memproses cancel | kedua slot ditahan saat hasil belum pasti | AC-1 | 3 |
| B03 | B02 | Pulihkan hanya rute A di atas versi grup terkini | A pulih, B tetap baru dan ACK cocok | AC-1 | 3 |
| B04 | B03 | Hubungkan CLI cancel dan rollback | hasil terminal sesuai CLI-05 | AC-1 | 2 |
| B05 | B04 | Uji lima menit, kehilangan ACK dan gagal fungsi | waktu pemulihan, lease aman dan intervensi | AC-2 | 3 |
| B06 | B05 | Uji perubahan skema dan secret lalu tulis panduan | mode, alasan dan prosedur manual di dua klien | AC-3 | 2 |

## Consequences

**Positive** · Riwayat versi campuran tetap dapat dijelaskan.

**Negative / tradeoffs** · Slot yang sudah dilepas mungkin perlu dibuat ulang.

**Neutral** · Backend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan mode, alasan dan prosedur manual di dua klien dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 01, 03, 11, 14, US-02, REL-01, REL-02, REL-03, CLI-03, DX-01, REL-04, REL-05, GW-04 dan [SCP-0029](../../scope/mandor-manager/scope.md#scp-0029).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
