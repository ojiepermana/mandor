# 0001. Memulihkan job tanpa mengulangi efek

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menghindari rilis ganda saat respons hilang atau pemilik tugas mati. Outbox transaksional dan sewa dengan token percobaan menjadi pendekatan yang diusulkan. Efek dapat dipulihkan setelah hasil jaringan hilang.

[SCP-0020](../../scope/mandor-jobs/scope.md#scp-0020) · M2 · P0 · mandor-jobs · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 10, 21, 22, 23, REC-01, REC-02, REC-03, API-02, DATA-02<br>
Prasyarat teknis · [SCP-0018](../mandor-manager/0003-draft-dan-preview.md).<br>
Area sasaran · `crates/mandor-jobs/`, `crates/mandor-manager/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Backend menangani bagian ini di `mandor-jobs`. Menghindari rilis ganda saat respons hilang atau pemilik tugas mati.

Target M2 memerlukan bukti pada batas komponen ini. Seratus replay sesudah respons 202 hilang memberi satu deployment dan satu efek per langkah. Klaim lama tertolak dan retry manual meninggalkan jejak audit.

## Requirements

**User stories**

Sebagai operator, saya ingin memulihkan job tanpa mengulangi efek. Tujuan saya adalah menghindari rilis ganda saat respons hilang atau pemilik tugas mati.

**Acceptance criteria**

- **AC-1**: Seratus replay identik dan koneksi hilang tepat setelah 202 menghasilkan satu deployment dan satu efek per langkah.
- **AC-2**: Payload berbeda dengan kunci sama menghasilkan 409. Sewa lama tidak dapat menulis hasil baru dan kegagalan permanen tidak diulang.
- **AC-3**: Seratus replay sesudah respons 202 hilang memberi satu deployment dan satu efek per langkah. Klaim lama tertolak dan retry manual meninggalkan jejak audit.

## Options considered

### Option 1: Outbox transaksional dan sewa dengan token percobaan

**Pros**: Efek dapat dipulihkan setelah hasil jaringan hilang. (basis: PRD 10, 21, 22, 23)

**Cons**: Penyapu dan pengukuran antrean tetap dibutuhkan.

### Option 2: Kirim langsung setelah perubahan

**Pros**: Jalur normal lebih pendek. (basis: perbandingan terhadap PRD 10)

**Cons**: Crash antara commit dan pengiriman menghilangkan pekerjaan.

## Decision

**Chosen option**: Option 1, Outbox transaksional dan sewa dengan token percobaan. (basis: PRD 10, 21, 22, 23)

Kunci service, otorisasi, validasi replay lalu versi. Commit target, revisi, deployment, job, outbox dan audit secara atomik. Ambil job jatuh tempo dengan FOR UPDATE SKIP LOCKED. Simpan pemilik, token baru dan lease 60 detik, perbarui setiap 20 detik. Lepas lock sebelum jaringan. Hanya pemegang token terkini yang sewanya masih berlaku dapat menyelesaikan. Error sementara diulang setelah 2, 4, 8, 16 dan 32 detik ditambah jitter. Setelah lima retry masuk antrean gagal. Validasi langsung gagal. Retry manual tercatat. Rekonsiliasi pada perubahan, setiap 60 detik dan sesudah reconnect.

## Rationale

Efek dapat dipulihkan setelah hasil jaringan hilang. Pilihan ini penting pada M2 karena menghindari rilis ganda saat respons hilang atau pemilik tugas mati. Kirim langsung setelah perubahan juga layak dipertimbangkan. Crash antara commit dan pengiriman menghilangkan pekerjaan.

## Feature design

### Batas pengulangan untuk operasi eksternal

Untuk pengiriman snapshot, catat versi tujuan dan anggota wajib bersama outbox sebelum pengiriman. ACK hilang tidak mengizinkan penerbitan ulang isi lama dengan nomor lebih tinggi. Cocokkan versi grup terkini dan pertahankan perubahan layanan lain sesuai [SCP-0023](../mandor-gateway/0002-snapshot-dan-rute.md). Respons hilang memerlukan pembandingan status aktif menurut [SCP-0029](../mandor-manager/0006-pemulihan-rilis.md). Untuk order ACME dengan hasil belum pasti, hanya rekonsiliasi [SCP-0045](../mandor-manager/0011-pembaruan-sertifikat.md) yang boleh dijadwalkan kembali. Untuk drain, klaim job harus tunduk pada versi jadwal dan batas jendela [SCP-0046](../mandor-manager/0012-operasi-terjadwal.md). Pergantian pemilik lease tidak memperpanjang jendela.

**Data model sketch** dan **State transitions**

jobs memiliki next_run_at, attempt, lease_until dan attempt_token. Pending → leased → selesai, dijadwalkan ulang atau gagal. Kunci efek assignment_id, generation, action dan step tetap meski token sewa berubah.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Klaim job jatuh tempo | Lokal atau integrasi | job_id, owner, waktu | attempt_token, command_id, hasil atau retry | Pekerja internal berizin. Replay API terikat aktor, resource dan operasi selama 24 jam. Audit kegagalan wajib. | Pemilik lama ditolak. Jika ACK hilang, kirim command sama. Putus database membekukan mutasi sampai sinkronisasi. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Klaim job jatuh tempo | attempt_token, command_id, hasil atau retry | Manager membuat token per klaim dan menyimpan command_id per langkah. Result berasal dari jurnal serta inspect Agent |
| Verifikasi | kunci efek tetap dan jejak aktor retry manual | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T05, T12, T23. Saat penerimaan, catat candidate_id, kasus, putaran, inventaris sebelum dan sesudah serta hasil klien tersanitasi. |

**Key invariants** · Payload berbeda dengan kunci sama menghasilkan 409. Sewa lama tidak dapat menulis hasil baru dan kegagalan permanen tidak diulang.

**Security model** · Pekerja internal berizin. Replay API terikat aktor, resource dan operasi selama 24 jam. Audit kegagalan wajib.

**Failure modes** · Pemilik lama ditolak. Jika ACK hilang, kirim command sama. Putus database membekukan mutasi sampai sinkronisasi.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan nomor percobaan, command_id, hasil atau retry sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Hilangkan respons 202 lalu ulangi 100 permintaan identik. Bandingkan deployment_id, job, outbox dan hasil inspect agar setiap langkah hanya menghasilkan satu efek.
- AC-2 · Matikan pemilik sesudah commit dan sebelum ACK. Ambil alih sewa lalu kirim hasil lama. Periksa penolakan pemilik lama, 409 untuk payload berbeda dan tidak ada retry untuk kegagalan permanen.
- AC-3 · T05, T12 dan T23 · Putuskan pemantauan lalu sambung kembali dari klien kedua. Dalam putaran terpisah, habiskan lima retry sementara sebelum mencoba ulang secara manual. Cocokkan satu kunci efek, satu hasil aktual serta aktor dan alasan retry manual dalam audit.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-jobs/0001-antrean-dan-replay.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0018 | Migrasikan indeks dan kunci idempotensi | antrean jatuh tempo terindeks | AC-1 | 1 |
| B02 | B01 | Satukan replay dengan commit service | respons awal dapat diputar ulang | AC-1 | 2 |
| B03 | B02 | Klaim dan perbarui lease | hanya token terbaru berlaku | AC-1 | 2 |
| B04 | B03 | Hubungkan outbox ke jurnal | command tetap lintas percobaan | AC-1 | 2 |
| B05 | B04 | Uji seratus replay dan lima retry | jumlah efek dan jadwal terbukti | AC-2 | 2 |
| B06 | B05 | Ulangi job gagal secara manual dan periksa audit | kunci efek tetap dan jejak aktor retry manual | AC-3 | 1 |

## Consequences

**Positive** · Efek dapat dipulihkan setelah hasil jaringan hilang.

**Negative / tradeoffs** · Penyapu dan pengukuran antrean tetap dibutuhkan.

**Neutral** · Backend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan prosedur retry manual teraudit dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 10, 21, 22, 23, REC-01, REC-02, REC-03, API-02, DATA-02 dan [SCP-0020](../../scope/mandor-jobs/scope.md#scp-0020).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [SQLx dan driver](https://docs.rs/sqlx/latest/sqlx/database/index.html). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
