# 0003. Membuktikan rilis HTTPS yang sama di dua antarmuka

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mencocokkan riwayat, slot dan rute dengan respons dari luar. Linimasa tunggal berbasis ID Manager menjadi pendekatan yang diusulkan. Terminal dan browser dapat mengamati operasi yang sama.

[SCP-0028](../../scope/mandor-console/scope.md#scp-0028) · M2 · P0 · mandor-console · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 01, 03, 20, 21, US-01, UI-03, UI-04, UI-05, CLI-06, DX-01, OBS-04, REL-04, REL-05<br>
Prasyarat teknis · [SCP-0026](../mandor-cli/0002-deploy-terminal.md), [SCP-0027](0002-proyek-dan-layanan.md).<br>
Area sasaran · `apps/mandor-console/`, `tests/e2e/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Frontend menangani bagian ini di `mandor-console`. Mencocokkan riwayat, slot dan rute dengan respons dari luar.

Target M2 memerlukan bukti pada batas komponen ini. CLI dan Console membuktikan HTTPS dua slot dalam 15 menit. Untuk 100 permintaan lab, hitungan per revisi sama dengan hasil klien. Keduanya membedakan nol dari data usang.

## Requirements

**User stories**

Sebagai operator, saya perlu membedakan revisi yang siap dari revisi yang benar-benar menjawab pengguna, meski rute berubah saat permintaan masih berjalan.

**Acceptance criteria**

- **AC-1**: Masing-masing klien merilis dua replica sehat dengan HTTPS pertama dalam 15 menit sejak Worker dan image siap, di luar propagasi DNS. Linimasa memisahkan readiness, rute aktif, respons pengguna dan uji baca.
- **AC-2**: ID, digest yang ditinjau, slot dan audit sama di CLI dan Console walau tag berpindah. Submit ganda menghasilkan satu job.
- **AC-3**: CLI dan Console membuktikan HTTPS dua slot dalam 15 menit. Untuk 100 permintaan lab, hitungan per revisi sama dengan hasil klien. Keduanya membedakan nol dari data usang.

## Options considered

### Option 1: Linimasa tunggal berbasis ID Manager

**Pros**: Terminal dan browser dapat mengamati operasi yang sama. (basis: PRD 01, 03, 20, 21)

**Cons**: Klien perlu menyelaraskan snapshot dan stream.

### Option 2: Membangun riwayat dari log klien

**Pros**: Murah untuk demo lokal. (basis: perbandingan terhadap PRD 01)

**Cons**: Perubahan dari klien lain tidak terlihat.

## Decision

**Chosen option**: Option 1, Linimasa tunggal berbasis ID Manager. (basis: PRD 01, 03, 20, 21)

Deploy dari wizard mengirim satu kunci per tindakan yang dipertahankan selama hasil belum pasti. /deployments menampilkan tahap, waktu, diff, revisi sasaran dan aktual per slot, bukti probe, ACK serta kegagalan. /traffic menautkan host, listener, prefix, TLS, upstream dan versi Gateway. Baca keadaan awal dan watermark bersama, lalu SSE sesuai SCP-0008. Konfirmasi HTTPS menggunakan klien di luar jalur admin dengan alamat tujuan siap tanpa menunggu DNS.

## Rationale

Terminal dan browser dapat mengamati operasi yang sama. Pilihan ini penting pada M2 karena mencocokkan riwayat, slot dan rute dengan respons dari luar. Membangun riwayat dari log klien juga layak dipertimbangkan. Perubahan dari klien lain tidak terlihat.

## Feature design

### Interaksi dan aksesibilitas

Acuan [desain bersama SCP-0009](../brand/0001-bahasa-tampilan/index.md). ShellApp, Page, tabel, tombol dan dialog dari subpath publik. Saat memuat, pertahankan judul dan target. Bedakan daftar kosong, 403 dan banner Terputus dengan waktu terakhir. Konflik 409 atau 412 memperlihatkan diff dan pilihan muat ulang. Simpan draft nonrahasia saja. Uji keyboard, fokus kembali, label pembaca layar, kontras AA, teks status dan tabel bergulir pada 390, 768 serta 1440 px di kedua tema.

**Replay B02 dan pengujian kehilangan respons.** Sebelum submit, klien menyimpan rekaman lokal terlindung per aktor dan instalasi berisi target, preview_id, If-Match, alasan tersanitasi yang sama dengan kiriman dan Idempotency-Key. Tanpa nilai secret atau token akses. Setelah restart CLI atau muat ulang browser, pastikan aktor sama dan kirim ulang permintaan identik tanpa preview baru. Manager memeriksa hak saat ini lalu hasil idempotensi sebelum expiry preview dan versi. Selama 24 jam hasil commit lama tetap berlaku. Jika tidak ada bukti dan preview habis, minta preview serta konfirmasi baru. Hapus rekaman setelah ID tersimpan atau batas replay berlalu.

### Bukti yang dilihat operator

Buka satu halaman untuk melihat layanan, environment, revisi sasaran, slot dan revisi yang menjawab dalam lima menit terakhir. Gunakan GET layanan atau deployment menurut [SCP-0008](../mandor-contracts/0001-kontrak-kendali/index.md). Muat ulang dari Manager setelah resync. Pertahankan izin tampilan saat memilih detail. Tampilkan tiga kelompok bukti.

| Data Manager | Tampilan dan keputusan |
| --- | --- |
| `traffic` | Untuk tiap revisi dan slot, tampilkan `forwarded`, `responses`, `app_5xx`, `gateway_errors`, `last_response_at` dan `observed_at`. Gunakan identitas saat Gateway memilih upstream. Pisahkan `user`, `synthetic` dan `probe`. Kegagalan sebelum pemilihan tetap di tingkat rute. |
| `diagnosis` | Tampilkan tahap, `code`, `evidence`, `observed_at` dan `next_action`. Bedakan proses hidup, probe lokal, probe Gateway, ACK rute, hasil fungsi bisnis dan respons aplikasi. Jelaskan bukti yang kurang bila hasil belum pasti. |
| `rollback` | Sajikan `mode`, `target_revision_id`, `reasons` dan `evidence_id` menurut [preview](0002-proyek-dan-layanan.md). Bila target atau bukti null, tampilkan alasannya. Hanya tawarkan tindakan yang diizinkan Manager. |

Gateway mengirim laporan setiap lima detik. Saat laporan lengkap dan segar, bedakan “Rute aktif, belum ada trafik pengguna” dari “Permintaan diteruskan, belum ada respons aplikasi”. Sembunyikan rasio bila penyebut nol. Jika laporan hilang, parsial atau berumur lebih dari 15 detik, tampilkan cakupan serta waktu terakhir dan tandai usang meski SSE masih terhubung. Ketiadaan pengguna tidak menghambat rilis teknis.

Perlihatkan hasil uji baca terdaftar selama observasi tiap slot 30 detik dan observasi akhir 60 detik. Uji wajib yang gagal atau belum tersedia menahan langkah berikutnya. Tampilkan versi yang dilindungi dan alasan dari Manager. Satu respons pengguna gagal saja tidak memicu rollback. T29 mengukur waktu operator menyebut seluruh revisi yang menjawab sejak halaman dibuka sesuai §01.

**Data model sketch** dan **State transitions**

Timeline per deployment_id dan cursor. Menunggu → diterima → berjalan → berhasil atau gagal. Jendela baru membaca status yang sama.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/deployments/{id} | GET | deployment_id dan cursor | langkah, slot, status rute, aktor, durasi, traffic, diagnosis dan rollback | Alamat upstream disamarkan menurut izin. Hak aksi berasal dari Manager, sumber audit console atau cli. | Koneksi terputus menampilkan waktu terakhir, baca ulang sesudah resync. Klik ulang mempertahankan kunci asli. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /api/v1/deployments/{id} | langkah, slot, status rute, aktor, durasi, traffic, diagnosis dan rollback | Proyeksi deployment, langkah, ACK, audit, agregat Gateway, hasil uji baca dan keputusan pemulihan dari Manager. Durasi sejak Worker siap dan image tersedia sampai respons HTTPS klien |
| Verifikasi | rekonsiliasi per revisi dan laporan M2 | Bukti B01–B05 untuk T06, T12, T22, T29. Saat penerimaan, sertakan candidate_id, kasus, putaran dan hasil klien serta inventaris sebelum dan sesudah yang telah disaring. |

**Key invariants** · ID, digest yang ditinjau, slot dan audit sama di CLI dan Console walau tag berpindah. Submit ganda menghasilkan satu job.

**Security model** · Alamat upstream disamarkan menurut izin. Hak aksi berasal dari Manager, sumber audit console atau cli.

**Failure modes** · Koneksi terputus menampilkan waktu terakhir, baca ulang sesudah resync. Klik ulang mempertahankan kunci asli.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan langkah, slot, status rute, aktor dan durasi sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Gunakan dua lingkungan setara dan ukur HTTPS dari klien eksternal. Saat kedua probe memberi 200, gagalkan uji baca revisi baru. Pastikan linimasa menampilkan alasan pergantian tertahan.
- AC-2 · Reset sesi saat SSE aktif dan ulangi submit. Pindahkan tag setelah preview CLI, terapkan ID semula dan periksa digest, satu job, aktor, slot dan audit di kedua klien.
- AC-3 · T22 · Kirim 100 permintaan lab selama dua revisi aktif. Selesaikan sebagian sesudah rute berubah dan cocokkan agregat dengan identitas revisi pada respons lab. Ulangi hanya dengan probe, lalu hentikan laporan selama lebih dari 15 detik. Periksa label nol, data usang dan pemulihan tanpa hitung ganda di kedua klien.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-console/0003-linimasa-https.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0026, SCP-0027 | Hubungkan aksi deploy dan status awal | satu ID terlihat di browser | AC-1 | 1 |
| B02 | B01 | Pisahkan readiness, rute, uji baca dan respons per revisi | linimasa dengan usia serta cakupan data | AC-1 | 3 |
| B03 | B02 | Pulihkan stream, konflik dan laporan terlambat | status sinkron sesudah resync | AC-1 | 2 |
| B04 | B03 | Uji tag berpindah, replay dan HTTPS dari dua klien | dua transkrip dengan digest, audit dan durasi | AC-2 | 2 |
| B05 | B04 | Bandingkan 100 respons, trafik sepi dan data usang | rekonsiliasi per revisi dan laporan M2 | AC-3 | 2 |

## Consequences

**Positive** · Terminal dan browser dapat mengamati operasi yang sama.

**Negative / tradeoffs** · Klien perlu menyelaraskan snapshot dan stream.

**Neutral** · Frontend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan rekonsiliasi per revisi dan laporan M2 dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 01, 03, 20, 21, US-01, UI-03, UI-04, UI-05, CLI-06, DX-01, OBS-04, REL-04, REL-05 dan [SCP-0028](../../scope/mandor-console/scope.md#scp-0028).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
