# 0001. Menjaga satu tujuan dan bukti lokal yang tahan restart

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menautkan proyek, layanan, operasi dan keadaan aktual secara konsisten. Migrasi aditif dengan batas integritas di dua penyimpanan menjadi pendekatan yang diusulkan. Penulisan bersamaan dilindungi oleh kendala yang dapat diuji.

[SCP-0007](../../../scope/mandor-store/scope.md#scp-0007) · M1 · P0 · mandor-store · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../../prd.md) · 23, DATA-01, DATA-02, DATA-03  
Prasyarat teknis · [SCP-0006](../../mandor-core/0001-identitas-manifest.md).  
Area sasaran · `crates/mandor-store/`, `migrations/postgres/`, `migrations/sqlite/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Requirements

**User stories**

Sebagai pengelola data, saya ingin menjaga satu tujuan dan bukti lokal yang tahan restart. Tujuan saya adalah menautkan proyek, layanan, operasi dan keadaan aktual secara konsisten.

**Acceptance criteria**

- **AC-1**: Migrasi dua kali menghasilkan skema sama. Dua transaksi pada generation sama hanya mengesahkan satu deployment.
- **AC-2**: Kegagalan di setiap titik sebelum commit tidak meninggalkan perubahan parsial, jurnal lokal mendahului Accepted.
- **AC-3**: Migrasi bisa diulang, penulisan parsial batal dan dua operasi aktif untuk layanan yang sama ditolak.

## Decision

**Chosen option**: Option 1, Migrasi aditif dengan batas integritas di dua penyimpanan. (basis: PRD 23, DATA-01, DATA-02, DATA-03)

PostgreSQL menyimpan keputusan, SQLite menyimpan bukti Worker. Migrasi M1 membentuk identitas, sesi, proyek, service, revisi, deployment, audit, satu assignment dan jurnal minimum. Pemilik fitur menambah tabel sesuai tahap pada peta di bawah. Setiap migrasi bernomor dicatat dengan checksum dan waktu UTC, diuji dari kosong dan versi sebelumnya, dengan satu pelaksana migrasi. Bila gagal, hentikan writer dan pulihkan transaksi atau backup terisolasi. Gunakan pola tambah, pindahkan, lalu hapus hanya setelah jendela rollback. Database tidak menyimpan plaintext.

## Rationale

[Konteks, opsi dan dasar keputusan](rationale.md).

## Feature design

SQLx memakai driver bertipe per mesin. Tabel ini menyatakan target. Nama kolom lokal mengikuti relasi yang disebutkan.

| Entitas | PK atau identitas | FK dan sumber | Kardinalitas |
| --- | --- | --- | --- |
| Instalasi dan subjek | installation_id, actor_id | issuer dan sub unik, identitas lokal dari OIDC | Satu instalasi memiliki banyak aktor. Satu aktor memiliki banyak sesi. |
| Proyek dan akses | project_id, environment_id, application_id | installation_id, project_id, actor_id | Proyek memiliki banyak environment dan aplikasi. Aktor dan proyek terhubung melalui membership dengan izin per environment. |
| Service | service_id | application_id dan environment_id dari proyek yang sama | Satu pasangan hanya memiliki satu service. Service memiliki banyak draft dan revisi. |
| Draft dan preview | draft_id, preview_id | service_id, actor_id, draft_version | Satu draft berversi memiliki banyak preview tetap dengan digest, diff_hash dan expires_at. |
| Revisi dan deployment | revision_id, deployment_id, step_id | service_id, target_revision_id, actor_id, rollback_of opsional | Nomor revisi unik per service. Satu deployment per generation untuk perubahan. Maksimal satu aktif. |
| Node dan sesi | node_id, session_id | installation_id, node_id, boot_id | Satu identitas mempunyai satu sesi aktif, banyak inventaris dan reservasi. |
| Slot dan endpoint | assignment_id, endpoint_id, lease_id | service_id, node_id, revision_id, slot, generation | Satu slot dapat memiliki penempatan aktif dan kandidat. Satu lease hidup per node, IP, port dan protokol. |
| Rute dan snapshot | route_id, snapshot_id | environment_id, gateway_group, epoch, version, checksum | Banyak rute per snapshot. Daftar Gateway wajib dibekukan, ACK unik per pasangan. |
| Job dan outbox | job_id, event_id | resource_id, operation, generation, attempt_token | Aktor, resource, operasi dan kunci unik selama 24 jam. Hash membedakan replay dari konflik. |
| Secret dan sertifikat | secret_id, secret_version_id, certificate_id | environment_id, key_ref, version | Revisi memakai banyak versi lewat relasi tetap. Rute hanya menyimpan referensi sertifikat. |
| Bukti dan audit | audit_id | actor_id, request_id, resource_id | Banyak bukti per resource. Audit hanya bertambah. |
| Worker lokal | assignment_id, command_id, event_seq | service_id, generation, action, step | Jurnal, watermark dan spool dalam transaksi lokal. Urutan tidak bergantung pada waktu. |
| Permintaan P1 | approval_id | proposer_id, reviewer_id opsional, target, hash | Satu pengusul, maksimal satu keputusan final oleh pemeriksa berbeda. |
| Build dan jadwal P1 | build_id, schedule_id | delivery_id unik, node_id, scheduled_at | Satu commit dapat dibangun beberapa kali. Satu job per jadwal dan waktu UTC. |

**Integritas transaksi.** Kunci proyek dan service menurut urutan ID yang konsisten. Periksa izin terkini, kunci idempotensi, kemudian versi. Tulis desired state, revision bila baru, deployment, job, outbox dan audit sekaligus. I/O node sesudah commit. Kompensasi memiliki deployment baru dan rollback_of. FK pasangan project_id pada aplikasi dan environment mencegah silang proyek. Slug unik per induk. Nomor revisi positif dibentuk di bawah lock service. Generation bertipe bigint dan tidak menurun.

**Tahapan migrasi.** SCP-0007 membuat inti di atas. SCP-0011 menambah sesi pengguna dan membership, SCP-0013 token dan sesi node, SCP-0014 spool, SCP-0018 draft serta preview, SCP-0019 versi secret, SCP-0020 job dan outbox lengkap, SCP-0021 reservasi dan lease, SCP-0023 rute dan snapshot, SCP-0024 sertifikat. SCP-0033 mengatur retensi. SCP-0042 sampai SCP-0046 memiliki tabel otomasi sendiri. Pengujian transaksi inti memakai skema minimum sebelum kolom lanjutan.

**Indeks.** Unik service dan generation, satu deployment aktif per service, satu assignment per service, slot dan peran aktif atau kandidat, satu port nonbebas per node, IP, port dan protokol. Listener, host dan prefix kanonik unik. Indeks parsial jobs pada next_run_at, outbox belum terkirim serta audit per scope dan waktu. SQLite memiliki indeks unik command_id dan kunci langkah. Tidak ada hapus fisik untuk versi yang masih dirujuk.

**Pemulihan SQLite pada B05.** Sebelum membuka mutasi, cocokkan label inventaris dengan assignment Manager, hasil langkah dengan command_journal dan bukti inspect, watermark per service dengan generation terakhir, serta semua lease termasuk karantina dengan snapshot dan ACK. Bangun ulang jurnal dari bukti yang lengkap, lalu sinkronisasi penuh dan konfirmasi operator. Jika ada hasil yang tidak dapat dibuktikan, pertahankan pembekuan dan karantina port.

### Bukti yang ikut dimigrasikan

[SCP-0025](../../mandor-manager/0005-rilis-dua-slot/index.md) mengikat deployment dan langkah ke snapshot tujuan beserta anggota wajib dalam transaksi outbox. [SCP-0032](../../mandor-manager/0008-drain-worker.md) menyimpan versi inventaris, himpunan assignment dan reservasi saat cordon. Untuk pemulihan [SCP-0035](../../_root/0004-backup-dan-upgrade/index.md), database menyimpan jejak epoch dan daftar isolasi. Penghitung otoritatif terpisah dari backup dan tidak pernah diinisialisasi ulang dari hasil restore.

Di M4, [SCP-0042](../../mandor-build/0001-build-terisolasi.md) menambah sumber Git dan observasi HEAD berversi. [SCP-0043](../../mandor-manager/0010-persetujuan-produksi.md) menyimpan jenis asal, identitas build serta proposer_id dari manusia pemilik token bila memakai otomasi. Simpan token_id secara terpisah untuk audit dan cegah reviewer_id yang sama dengan proposer_id. [SCP-0045](../../mandor-manager/0011-pembaruan-sertifikat.md) membatasi satu order nonterminal per domain termasuk Unknown, dengan profil CA wajib dan order_url opsional. [SCP-0046](../../mandor-manager/0012-operasi-terjadwal.md) mengunci versi jadwal pada klaim dan menyimpan batas UTC serta progres saat jeda.

**Data model sketch** dan **State transitions**

PK UUIDv7 kecuali identitas eksternal dan nomor urut. Kolom wajib kecuali dinyatakan opsional. FK lingkup dijaga secara komposit. Jam UTC, tampilan zona lokal, CPU millicore dan ukuran byte.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Transaksi layanan | Lokal atau integrasi | service_id, versi, target, actor_id | generation, deployment_id, hasil commit | Pisahkan akun migrasi, operasi dan backup. Aplikasi hanya menambah audit. File lokal khusus Agent. | Konflik versi 412, konflik unik 409. Kegagalan audit membatalkan seluruh transaksi. SQLite rusak membekukan mutasi sampai inventaris cocok. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Transaksi layanan | generation, deployment_id, hasil commit | Manager membuat UUIDv7, menaikkan generation dari services yang dikunci dan membaca ulang deployments |
| Verifikasi | laporan migrasi dua mesin | Bukti B01, B02, B03, B04 dan bukti lokal terkait T04, T05, T16 |

**Key invariants** · Kegagalan di setiap titik sebelum commit tidak meninggalkan perubahan parsial, jurnal lokal mendahului Accepted.

**Security model** · Pisahkan akun migrasi, operasi dan backup. Aplikasi hanya menambah audit. File lokal khusus Agent.

**Failure modes** · Konflik versi 412, konflik unik 409. Kegagalan audit membatalkan seluruh transaksi. SQLite rusak membekukan mutasi sampai inventaris cocok.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan generation, deployment_id, hasil commit sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Tetapkan urutan migrasi dan tipe kunci. Periksa peta tabel dengan pemilik tiap fase.
- AC-2 · Batalkan penulisan audit, paksa konflik FK antarproyek dan ulangi migrasi dari snapshot versi sebelumnya.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T04, T05, T16. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-store/0001-model-dan-integritas/index.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0006 | Tetapkan urutan migrasi dan tipe kunci | peta tabel dengan pemilik tiap fase | AC-1 | 1 |
| B02 | B01 | Buat migrasi PostgreSQL jalur minimum | relasi dan indeks inti | AC-1 | 2 |
| B03 | B02 | Buat migrasi SQLite lokal | jurnal dan watermark tahan reboot | AC-1 | 2 |
| B04 | B03 | Uji perebutan dan pembatalan transaksi | bukti satu penulis dan nol residu | AC-2 | 2 |
| B05 | B04 | Periksa upgrade serta dokumentasikan pemulihan | laporan migrasi dua mesin | AC-3 | 1 |

## Consequences

**Positive** · Penulisan bersamaan dilindungi oleh kendala yang dapat diuji.

**Negative / tradeoffs** · Dua mesin memerlukan dua rangkaian migrasi.

**Neutral** · Data menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan laporan migrasi dua mesin dalam tinjauan GA dan catatan rilis.
