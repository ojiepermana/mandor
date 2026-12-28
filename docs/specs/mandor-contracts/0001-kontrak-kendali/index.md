# 0001. Menyamakan kontrak klien dan node

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mencegah perbedaan arti antara penerimaan perintah dan hasil aktual. Kontrak berversi dan binding hasil generator menjadi pendekatan yang diusulkan. Satu bentuk operasi dapat dibandingkan lintas bahasa.

[SCP-0008](../../../scope/mandor-contracts/scope.md#scp-0008) · M1 · P0 · mandor-contracts · CROSS-CUTTING · GA · Tracer Bullet<br>
[PRD v1.2](../../../prd.md) · 04, 11, 21, 22, 25, API-01, API-02, CLI-06, RPC-01, RPC-02, RPC-03, DX-01, DX-02, OBS-04, REL-05<br>
Prasyarat teknis · [SCP-0006](../../mandor-core/0001-identitas-manifest.md).<br>
Area sasaran · `crates/mandor-contracts/`, `contracts/openapi/`, `contracts/proto/`, `packages/mandor-sdk/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Requirements

**User stories**

Sebagai operator, saya ingin menyamakan kontrak klien dan node. Tujuan saya adalah mencegah perbedaan arti antara penerimaan perintah dan hasil aktual.

**Acceptance criteria**

- **AC-1**: Generator menghasilkan ulang tipe REST dan pesan node tanpa diff. Versi berjalan dan satu sebelumnya lolos negosiasi. Kedua bentuk preview valid sendiri dan ditolak bila bercampur.
- **AC-2**: Replay dan reconnect tidak menduplikasi perubahan. Epoch asing, urutan usang dan perintah lewat deadline ditolak.
- **AC-3**: Dua versi protokol dapat berdampingan. Setelah reconnect, kedua klien membaca satu deployment dengan digest, trafik per revisi, diagnosis dan kelayakan rollback yang sama tanpa event ganda.

## Decision

**Chosen option**: Option 1, Kontrak berversi dan binding hasil generator. (basis: PRD 04, 21, 22, API-01)

OpenAPI 3.x di contracts/openapi mendefinisikan operasi Manager. contracts/proto memuat sesi node. contracts/schema menjadi satu sumber manifest. mandor-contracts mengekspor binding tanpa impor proses. packages/mandor-sdk hanya untuk Console. Tiap operationId stabil dan nama field protobuf terhapus dicadangkan bersama nomornya. Uji versi sekarang dan satu sebelumnya. Tambahan tabel operasi di bawah adalah kontrak target. Pemilik fitur mengaktifkan implementasi menurut fase.

## Rationale

[Konteks, opsi dan dasar keputusan](rationale.md).

## Standard definition

**Canonical pattern** · POST /api/v1/services/{id}/deployments → 202 dengan deployment_id dan status_url → GET status → SSE. Tipe masukan dan keluaran berasal dari satu operationId.

**Replaces** · Bentuk respons khusus tiap klien dan tipe salinan. **Enforcement** · CI membandingkan keluaran `bun run generate:sdk`, binding Rust dan kompatibilitas protobuf. **Rollout** · Sejak operasi pertama. **Exceptions** · Bantuan serta mode proses lokal CLI tidak memanggil API.

### Kontrak HTTP

Semua path REST relatif terhadap `/api/v1`. ID internal bertipe UUIDv7, waktu UTC. Masukan wajib kecuali bertanda opsional. Daftar berisi items dan next_cursor opsional, dengan limit maksimal 100. Operasi baca membutuhkan izin lihat atas resource. Operasi tulis memeriksa matriks IAM, MFA produksi dan persetujuan P1. Setiap job memakai Idempotency-Key selama 24 jam menurut aktor, operasi dan resource. Cek otorisasi, replay, lalu If-Match terhadap ETag. Hash meliputi isi permintaan kanonik. Replay sah mendapat hasil pertama termasuk saat versi berubah. Payload berbeda menghasilkan 409.

| Operasi | Masukan utama | Hasil | Izin |
| --- | --- | --- | --- |
| GET dan POST /projects | cursor opsional atau nama dan slug | 200 daftar atau 201 project_id | Baca atau buat proyek |
| GET /services/{id} | service_id | revisi, status, slot, rute, ETag, traffic, diagnosis, rollback | Baca service |
| POST /services/{id}/drafts | manifest | 201 draft_id, draft_version, ETag | Draft |
| GET /services/{id}/release-checks | service_id | 200 versi uji, bukti skema tersaring, ETag | Baca service sesuai scope |
| PUT /services/{id}/release-checks | If-Match, versi uji baca, bukti skema atau pencabutan | 200 versi baru, evidence_id bila ada dan ETag | Pemilik ERP dengan izin eksplisit pada environment |
| POST /services/{id}/preview | draft_id dan draft_version, atau manifest lengkap | 200 preview_id, expires_at, digest, diff, placement, rollback | Draft |
| POST /services/{id}/deployments | preview_id, alasan | 202 deployment_id, status_url | Deploy |
| POST /services/{id}/scale | replicas absolut, konfirmasi nol | 202 deployment_id | Scale |
| GET /deployments/{id} | deployment_id | generation, tahap, waktu, probe, slot, ACK, uji bisnis, aksi, traffic, diagnosis, rollback | Baca rilis |
| POST /deployments/{id}/rollback | target_revision_id, alasan | 202 deployment_id baru | Rollback |
| POST /deployments/{id}/cancel | alasan | 202 operasi atau kompensasi | Kendali rilis |
| GET /nodes dan /nodes/{id} | cursor atau node_id | heartbeat, kapasitas, inventaris | Baca infrastruktur |
| POST /node-tokens | role, name, batas IP | token sekali, expires_at | Admin |
| POST /nodes/{id}/cordon atau /uncordon | node_id dan alasan | kondisi node | Infrastruktur |
| POST /nodes/{id}/drain | mode, konfirmasi bila eksekusi | 200 dampak atau 202 job_id | Drain |
| GET /services/{id}/logs | tail, follow, cursor opsional | baris tersaring atau Gap | Baca log |
| GET /events | scope dan Last-Event-ID opsional | event_seq, perubahan atau resync | Sesuai scope |

Error memuat code, message, request_id, field_errors dan retryable. 401 tanpa sesi, 403 tanpa hak, 404 tidak terlihat, 409 konflik, 412 edit usang, 422 bidang salah, 429 batas laju, 503 layanan tidak siap. Retry-After untuk pembatasan sementara. Klien dapat membaca ulang setelah resync. Mutasi tidak dicoba dengan kunci baru tanpa tindakan pengguna.

### Preview dan bukti yang dibaca klien

Gunakan `oneOf` pada preview. Tolak bentuk campuran, pasangan tidak lengkap dan masukan kosong dengan 422. Validasi manifest langsung dengan Core tanpa menulis draft pengguna. Kedua bentuk menghasilkan preview tetap selama lima menit. Tag yang berpindah setelah preview tidak mengubah digest yang ditinjau. `mandor deploy --preview-id ID_PREVIEW --wait` menggunakan hasil tersebut. `deploy -f` tanpa dry run meminta preview baru. Jika digest awal tidak dapat diambil, tahan eksekusi dan beri alasan.

Pada GET service dan deployment, baca tiga kelompok data berikut dengan batas izin resource yang sama. Gunakan waktu UTC dan tandai informasi yang belum tersedia. Kontrak M1 memakai contoh sintetis, kemudian konsumen nyata menguji ulang sesuai fase.

| Kelompok | Arti |
| --- | --- |
| `traffic` | Agregat per layanan, revisi, slot dan kelas `user`, `synthetic` atau `probe` selama lima menit. Sertakan `forwarded`, `responses`, `app_5xx`, `gateway_errors`, `last_response_at`, `observed_at` serta penanda kelengkapan. Waktu respons terakhir boleh kosong. |
| `diagnosis` | `code`, `evidence`, `next_action`, `observed_at`. Pisahkan hasil probe, ACK, uji baca dan trafik. Jika data kurang, jelaskan bukti yang hilang serta pemeriksaan aman berikutnya. |
| `rollback` | `mode` bernilai `automatic`, `manual` atau `blocked`. Tampilkan `target_revision_id`, `reasons` dan `evidence_id`. Jika target atau bukti belum ada, pakai null beserta alasan. Manager memeriksa ulang kelayakan dan izin sebelum menulis. |

`mandor doctor` tanpa opsi hanya menjalankan pemeriksaan lokal baca saja, termasuk saat Manager mati. Dengan `--online` tambahkan pemeriksaan baca Manager sesuai izin. Kegagalan akses tidak menghapus hasil lokal. Pertahankan kode keluar CLI-05 dan redaksi dalam keluaran teks dan JSON.

### Sesi node

tonic memakai mTLS dengan CA yang ditetapkan per instalasi. Satu stream dua arah keluar per identitas. Manager memagari sesi lama memakai session_id dan token sesi baru. Tanda terima Accepted hanya setelah penyimpanan lokal. Result memerlukan bukti aktual. Reconnect dengan jeda eksponensial dan jitter sampai 30 detik, pertukaran watermark dan inventaris penuh. Perubahan epoch hanya melalui pemulihan admin dengan snapshot penuh sah.

| Pesan | Makna menurut PRD bagian 22 |
| --- | --- |
| Hello / Welcome | node_id, role, agent_version, protocol_min/max, capabilities, session_id, server_epoch dan interval heartbeat. |
| Heartbeat / Inventory | Nomor urut, boot_id, kapasitas, runtime_version, port, assignment dan generasi aktual. Bedakan delta dan inventaris penuh. |
| Command / Accepted | command_id, epoch, generation, assignment_id, step, deadline dan spec_hash. Accepted berarti sudah dicatat secara lokal. |
| Progress / Result | Nomor event, status, error_code, retryable, ID container dan bukti pemeriksaan. Result baru final setelah kondisi aktual diperiksa. |
| RouteSnapshot / Applied | Group, epoch, version, checksum, endpoint siap dan versi sertifikat aktif. Rejected memuat alasan yang telah disanitasi. |
| Laporan trafik | Gateway, epoch, identitas proses, seq, jendela UTC, waktu observasi dan penghitung per layanan, revisi, slot serta kelas. Laporkan kegagalan sebelum pemilihan pada tingkat rute. Terpisah dari Applied. |
| LogChunk / Gap | stream_id, seq, timestamp, sumber, payload terbatas dan jumlah baris terlewat. |

Antrean prioritas terpisah dan terbatas untuk heartbeat, command, Result dan ACK. Telemetri berlebih menghasilkan Gap. Saat kendali penuh, tahan pengirim dan sinkronkan ulang. Jangan membuang kendali. Salinan command lama hanya mengembalikan hasil tersimpan setelah pemeriksaan identitas dan epoch.

**Pengamatan setiap lima detik.** Kaitkan snapshot, assignment_id, revision_id dan slot saat memilih tujuan. Gunakan identitas itu sampai respons selesai. Deduplikasi laporan per Gateway, epoch, proses dan seq. Gunakan laporan lengkap terkini tiap Gateway untuk jendela yang sama, hindari menjumlahkan jendela bertumpang tindih. Laporan hilang atau umur lebih dari 15 detik menandai bukti sebagai usang. Nyatakan cakupan parsial jika node lama belum mampu melapor. Tampilkan waktu terakhir. Hanya data lengkap dan segar boleh menyatakan nol trafik pengguna.

**Cursor pada B04.** Untuk satu instalasi dan epoch, Manager mengalokasikan event_seq bigint melalui baris penghitung yang dikunci hingga commit outbox. Cursor berbentuk epoch:event_seq dalam desimal. event_id SSE, id pada wire dan Last-Event-ID memakai string yang sama. Snapshot REST membaca keadaan dan watermark pada snapshot transaksi yang sama. Setelah resync, buka SSE sesudah watermark, filter izin lagi dan buang duplikat. Cursor lama atau epoch berubah memaksa resync. Uji commit tepat di antara respons REST dan pembukaan SSE.

### Bukti lintas versi dan pengiriman ulang

Applied dan laporan sinkronisasi penuh menyertakan identitas Gateway, grup, epoch, version, checksum, versi sertifikat aktif per domain dan hasil probe. Bandingkan dengan daftar anggota wajib yang dibekukan saat terbit. Jika kemampuan versi lama belum cukup untuk membuktikan aktivasi, tahan alih trafik. Perubahan server_epoch membatalkan sesi lama. Wajibkan sinkronisasi penuh dan penyelesaian konflik menurut [SCP-0035](../../_root/0004-backup-dan-upgrade/index.md) sebelum menerima perintah.

Pratinjau drain mengembalikan versi inventaris dan dampak termasuk reservasi tertunda. Eksekusi mengirim versi yang dikonfirmasi dan dapat menerima 409. Untuk jadwal P1, tampilkan batas UTC, status klaim dan langkah terakhir. Pada persetujuan, kirim jenis asal, identitas Git bila ada, pengusul manusia, status pemeriksaan sumber dan tindakan yang diizinkan. Pengusul dan asal diambil Manager dari data tepercaya.

**Data model sketch** dan **State transitions**

UUIDv7 sebagai string pada REST. Timestamp UTC, event_seq terpisah. Satu sesi per node, satu nomor urut per stream. Hello → Welcome → inventory → aktif → reconnect.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/events | GET | scope, Last-Event-ID opsional | event_id, resource_id, state atau resync | Aktor terautentikasi dibatasi izin aktual. Node terikat mTLS dan role. Stream berakhir saat izin dicabut. | Cursor hilang meminta resync REST. Protokol tanpa irisan menahan perintah dan mengirim petunjuk upgrade. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /api/v1/events | event_id, resource_id, state atau resync | Urutan outbox tersimpan, scope dari sesi, kondisi dari proyeksi Manager |
| Verifikasi | matriks klien, protokol, diagnosis dan doctor | Bukti B01, B02, B03, B04 dan bukti lokal terkait T12, T22, T23, T24, T27, T29, T30. Saat penerimaan, catat candidate_id, kasus, putaran, inventaris sebelum dan sesudah serta hasil klien tersanitasi. |

**Key invariants** · Replay dan reconnect tidak menduplikasi perubahan. Epoch asing, urutan usang dan perintah lewat deadline ditolak.

**Security model** · Aktor terautentikasi dibatasi izin aktual. Node terikat mTLS dan role. Stream berakhir saat izin dicabut.

**Failure modes** · Cursor hilang meminta resync REST. Protokol tanpa irisan menahan perintah dan mengirim petunjuk upgrade.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan event_id, resource_id, state atau resync sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Validasi dua bentuk preview dan tiga bentuk tidak sah. Periksa hasil regenerasi dari checkout bersih, negosiasi dua versi dan contoh keluaran diagnosis dengan bukti usang.
- AC-2 · Sisipkan commit di antara REST dan SSE, putuskan stream, kirim ulang event dan laporan trafik. Pastikan ID unik, penghitung tetap, log padat tidak menunda ACK dan epoch lama meminta resync.
- AC-3 · T12, T22, T23, T24, T27, T29 dan T30 · Pindahkan tag sesudah preview, hilangkan 202 lalu ulangi kunci. Bandingkan satu ID, digest awal serta bukti kedua klien ketika data segar nol, usang dan rollback diblokir. Periksa doctor saat Manager mati dan saat izin baca ditolak. Gunakan contoh kontrak di M1 dan ulangi di tiap fase integrasi.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-contracts/0001-kontrak-kendali/index.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0006 | Bakukan preview, diagnosis dan kontrak pemulihan | OpenAPI dua bentuk input dan contoh bukti per revisi | AC-1 | 3 |
| B02 | B01 | Tetapkan pesan, versi dan deduplikasi laporan trafik | kontrak dua versi dan kasus laporan hilang | AC-1 | 3 |
| B03 | B02 | Buat binding dan regenerasi SDK | dua konsumen terkompilasi | AC-1 | 2 |
| B04 | B03 | Uji replay, Gap dan kompatibilitas | rekaman resync tanpa duplikasi | AC-2 | 2 |
| B05 | B04 | Bandingkan hasil dua konsumen pada contoh insiden | matriks klien, protokol, diagnosis dan doctor | AC-3 | 1 |

## Consequences

**Positive** · Satu bentuk operasi dapat dibandingkan lintas bahasa.

**Negative / tradeoffs** · Perubahan kecil memerlukan regenerasi dan pemeriksaan.

**Neutral** · Backend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan matriks klien dan protokol dalam tinjauan GA dan catatan rilis.
