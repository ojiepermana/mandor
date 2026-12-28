# 0004. Memasang versi secret khusus assignment

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Membatasi pemakaian nilai terlindungi pada beban yang berhak. Versi terenkripsi terikat assignment menjadi pendekatan yang diusulkan. Rollback dapat memeriksa material yang diperlukan.

[SCP-0019](../../scope/mandor-manager/scope.md#scp-0019) · M2 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 17, SEC-01, SEC-02, SEC-03<br>
Prasyarat teknis · [SCP-0018](0003-draft-dan-preview.md).<br>
Area sasaran · `crates/mandor-manager/`, `crates/mandor-agent/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Keamanan menangani bagian ini di `mandor-manager`. Membatasi pemakaian nilai terlindungi pada beban yang berhak.

Target M2 memerlukan bukti pada batas komponen ini. Setelah reboot tanpa tmpfs, proses yang memerlukan secret tetap tertahan. Ketika sumber resmi pulih, satu proses mulai dengan versi yang sah dan menunggu probe baru sebelum melayani trafik.

## Requirements

**User stories**

Sebagai pengelola akses, saya ingin memasang versi secret khusus assignment. Tujuan saya adalah membatasi pemakaian nilai terlindungi pada beban yang berhak.

**Acceptance criteria**

- **AC-1**: Rotasi menghasilkan versi baru. Revisi sebelumnya tetap menunjuk versi semula sampai pencabutan. Pencabutan membatalkan kelayakan rollback yang bergantung padanya.
- **AC-2**: Tidak ada nilai sintetis di SQLite, database terbuka, log, error, event, audit, snapshot, cache atau ekspor.
- **AC-3**: Setelah reboot tanpa tmpfs, proses yang memerlukan secret tetap tertahan. Ketika sumber resmi pulih, satu proses mulai dengan versi yang sah dan menunggu probe baru sebelum melayani trafik.

## Options considered

### Option 1: Versi terenkripsi terikat assignment

**Pros**: Rollback dapat memeriksa material yang diperlukan. (basis: PRD 17, SEC-01, SEC-02, SEC-03)

**Cons**: Kehilangan penyimpan kunci menahan start baru.

### Option 2: Satu nilai aktif per nama

**Pros**: Rotasi lebih ringan. (basis: perbandingan terhadap PRD 17)

**Cons**: Revisi lama dapat menerima nilai berbeda.

## Decision

**Chosen option**: Option 1, Versi terenkripsi terikat assignment. (basis: PRD 17, SEC-01, SEC-02, SEC-03)

Manager menerima nilai melalui HTTPS, memakai envelope encryption dari pustaka teruji dan referensi kunci eksternal terikat environment, nama dan versi. POST /secrets/{id}/versions menyimpan ciphertext. GET hanya metadata. POST /secret-versions/{id}/revoke memblokir penggunaan, memicu rotasi di sumber oleh pemilik dan daftar node yang belum membersihkan. Distribusi mTLS terpisah hanya untuk assignment sah. Berkas baca saja di tmpfs khusus dengan izin minimum, tanpa fallback variabel. Preview versi baru sebelum rollout. Pakai pengguna nonroot bila didukung dan cek larangan host di dua sisi.

## Rationale

Rollback dapat memeriksa material yang diperlukan. Pilihan ini penting pada M2 karena membatasi pemakaian nilai terlindungi pada beban yang berhak. Satu nilai aktif per nama juga layak dipertimbangkan. Revisi lama dapat menerima nilai berbeda.

## Feature design

### Urutan setelah reboot Worker

Ulangi hasil [SCP-0001](../mandor-runtime-kiri/0001-pemulihan-linux.md) pada integrasi Manager dan Agent. Untuk assignment yang membutuhkan berkas, kebijakan restart Kiri harus menjamin proses tidak mendahului pemasangan tmpfs. Tahan penggunaan profil yang belum membuktikan urutan ini. Saat sumber resmi tidak tersedia, laporkan penyebab dan waktu pemeriksaan tanpa memulai proses atau mengaktifkan endpoint.

Setelah sumber pulih, cek assignment dan versi yang masih sah. Pasang berkas, verifikasi mount, cocokkan jurnal dengan inventaris, lalu izinkan satu proses berjalan. Agent dan Gateway harus memperoleh hasil probe baru sebelum mengarahkan trafik. Uji terpisah proses yang sudah berjalan dengan material sah saat penyimpan kunci terputus.

**Data model sketch** dan **State transitions**

secrets unik per environment dan nama. secret_versions immutable dengan key_ref, ciphertext dan revoked_at opsional. Revision mengikat ID versi melalui relasi tetap.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/secrets | POST | environment_id, nama, tujuan, nilai | secret_id, versi, metadata | Pemilik proyek pada lingkungan yang diberi hak. Hak deploy memberi akses efektif, sehingga audit dan pembatasan image wajib. | Akses kunci gagal membiarkan beban sah berjalan. Reboot tanpa tmpfs menunggu sumber resmi. Mount gagal menahan start, rollback memakai versi dicabut ditolak. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/secrets | secret_id, versi, metadata | Manager menetapkan ID dan nomor berikutnya di bawah lock secret. Key_ref dari penyimpan eksternal |
| Verifikasi | satu proses dengan mount sah dan probe baru | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T02, T03, T11, T24 |

**Key invariants** · Tidak ada nilai sintetis di SQLite, database terbuka, log, error, event, audit, snapshot, cache atau ekspor.

**Security model** · Pemilik proyek pada lingkungan yang diberi hak. Hak deploy memberi akses efektif, sehingga audit dan pembatasan image wajib.

**Failure modes** · Akses kunci gagal membiarkan beban sah berjalan. Reboot tanpa tmpfs menunggu sumber resmi. Mount gagal menahan start, rollback memakai versi dicabut ditolak.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan secret_id, versi, metadata sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Putar versi, cocokkan referensi kedua revisi, lalu cabut versi lama setelah preview. Pastikan pemulihan yang memerlukannya tertahan dan pemilik melihat daftar pembersihan.
- AC-2 · Gunakan nilai sintetis yang dapat dikenali. Periksa setiap media simpan dan keluaran saat mount gagal, rotasi, pencabutan dan pembersihan.
- AC-3 · T02, T03, T11, T24 · Reboot Worker dengan sumber resmi terputus. Buktikan dari inventaris Kiri bahwa proses belum dimulai, lalu pulihkan sumber dan ulangi perintah. Verifikasi satu proses, berkas baca saja dan nol trafik sebelum probe baru berhasil.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0004-versi-secret.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0018 | Migrasikan secret dan referensi revisi | versi immutable terlindungi | AC-1 | 1 |
| B02 | B01 | Hubungkan simpan dan baca metadata | hasil tanpa plaintext | AC-1 | 2 |
| B03 | B02 | Pasang berkas lewat assignment aktif | mount terbatas dan terverifikasi | AC-1 | 2 |
| B04 | B03 | Uji reboot tanpa tmpfs, rotasi dan pencabutan | start tertahan, rollback diblokir dan pembersihan terlacak | AC-2 | 3 |
| B05 | B04 | Periksa jejak nilai sintetis | laporan redaksi semua kanal | AC-2 | 1 |
| B06 | B05 | Latih pemulihan sumber dan dokumentasikan urutannya | satu proses dengan mount sah dan probe baru | AC-3 | 1 |

## Consequences

**Positive** · Rollback dapat memeriksa material yang diperlukan.

**Negative / tradeoffs** · Kehilangan penyimpan kunci menahan start baru.

**Neutral** · Keamanan menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan satu proses dengan mount sah dan probe baru dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 17, SEC-01, SEC-02, SEC-03 dan [SCP-0019](../../scope/mandor-manager/scope.md#scp-0019).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
