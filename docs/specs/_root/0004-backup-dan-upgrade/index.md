# 0004. Memulihkan backup harian dan meningkatkan versi bertahap

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Melindungi data kendali serta aplikasi yang lebih baru dari backup. Restore terisolasi sebelum membuka penulis menjadi pendekatan yang diusulkan. Workload setelah backup dapat dipertahankan.

[SCP-0035](../../../scope/_root/operasi.md#scp-0035) · M3 · P0 · _root · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../../prd.md) · 22, 26, 27, DR-01, DR-02, UPG-01, RPC-03  
Prasyarat teknis · [SCP-0031](../../mandor-agent/0003-pulih-setelah-partisi.md), [SCP-0033](../../mandor-manager/0009-telemetri-pilot.md).  
Area sasaran · `migrations/`, `deploy/`, `tests/failure/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Requirements

**User stories**

Sebagai operator, saya ingin memulihkan backup harian dan meningkatkan versi bertahap. Tujuan saya adalah melindungi data kendali serta aplikasi yang lebih baru dari backup.

**Acceptance criteria**

- **AC-1**: Restore tidak menghentikan revisi lebih baru, CA serta secret sintetis pulih dan rilis uji diikuti rollback berhasil.
- **AC-2**: Restore dapat maju ketika satu node yang hilang telah diisolasi dan penghitung sah tersedia. Node lama wajib sinkron penuh. Tanpa kunci atau penghitung aman, mutasi tetap tertutup. Dua versi protokol tetap didukung.
- **AC-3**: Restore memakai epoch lebih tinggi meski satu node absen. Node lama wajib sinkron penuh dan upgrade menjaga kompatibilitas dua versi.

## Decision

**Chosen option**: Option 1, Restore terisolasi sebelum membuka penulis. (basis: PRD 22, 26, 27, DR-01)

Backup manual terenkripsi harian dan sebelum upgrade. Pisahkan pemulihan CA serta kunci dari data, uji dekripsi secret sintetis. Lindungi digest aktif, target rollback dan lima rilis sehat terakhir. Database ERP dan volume pelanggan punya prosedur terpisah. Isolasi Manager lama, pulihkan PostgreSQL terpisah, validasi skema, audit terakhir dan kunci. Mode baca saja membandingkan generation, port, digest, inventaris dan ACK. Minta keputusan tiap konflik. Tetapkan epoch baru yang melampaui semua bukti sah, sinkronkan snapshot penuh dengan otorisasi admin dan aktifkan bertahap. Jangan aktifkan dua mesin dengan identitas sama.

## Rationale

[Konteks, opsi dan dasar keputusan](rationale.md).

## Feature design

**Urutan upgrade.** Uji versi baru dan satu sebelumnya, backup sebelum tindakan, migrasi aditif, Manager, satu Worker percobaan, lalu Gateway bergantian. Satu Gateway memerlukan jendela pemeliharaan. Naikkan Kiri per Worker setelah uji kontrak. Bila gelombang gagal, tahan node berikut, pulihkan binary kompatibel dan cek inventaris sebelum membuka mutasi.

### Epoch pemulihan di luar backup

Epoch adalah nomor masa kendali instalasi. Simpan penghitung yang hanya dapat naik per installation_id di lokasi pemulihan terlindung, terpisah dari database yang akan dipulihkan dan dari salinan VM. Saat aktivasi pertama catat epoch awal. Sebelum setiap penerbitan epoch pemulihan berikutnya, admin pemulihan wajib membuktikan penulis lama telah diisolasi. Bandingkan penghitung dengan epoch sah tertinggi dalam backup dan inventaris yang tersedia. Cadangkan nilai maksimum ditambah satu dengan pembaruan atomik bersyarat dan simpan bukti tahan gagal sebelum menerbitkan epoch. Nilai yang sudah dicadangkan tidak dipakai ulang walau pemulihan terputus.

Jika penghitung tidak dapat dipercaya atau tidak dapat ditulis, pertahankan mode baca saja. Node yang absen dapat dikecualikan setelah isolasinya terbukti. Simpan daftar identitas itu dan pertahankan lease yang belum aman. Saat kembali, node tidak boleh menerima perintah atau trafik sampai sesi lama dipagari, inventaris lengkap cocok, konflik diputuskan, dan snapshot penuh pada epoch baru diakui. Gateway harus membuktikan pula kesiapan dan sertifikatnya sebelum dimasukkan kembali ke jalur trafik.

**Data model sketch** dan **State transitions**

Cadangan berisi waktu UTC, versi skema, checksum dan posisi pemulihan. Terisolasi → baca saja → rekonsiliasi → epoch baru → tulis bertahap.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Prosedur restore dan upgrade | Lokal atau integrasi | backup_id, bukti isolasi, keputusan konflik | epoch, konflik, waktu pulih dan data terakhir | Admin pemulihan terpisah dari pemilik material kunci. Akses backup terbatas. | Jika penulis lama belum terisolasi atau penghitung eksternal tidak tepercaya atau tidak bisa diperbarui, pertahankan mode baca saja. Upgrade gagal menghentikan gelombang dan kembali ke binary kompatibel. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Prosedur restore dan upgrade | epoch, konflik, waktu pulih dan data terakhir | Audit, inventaris node, snapshot aktif dan jam pengamat sebelum dan sesudah pemulihan |
| Terbitkan epoch | Nilai baru dan status karantina | Penghitung eksternal per instalasi, epoch backup, inventaris terverifikasi dan bukti isolasi. Audit merekam nilai sebelum serta sesudah, aktor dan node yang absen. |
| Verifikasi | catatan waktu dan prosedur pemulihan | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T16 |

**Key invariants** · Restore dapat maju ketika satu node yang hilang telah diisolasi dan penghitung sah tersedia. Node lama wajib sinkron penuh. Tanpa kunci atau penghitung aman, mutasi tetap tertutup. Dua versi protokol tetap didukung.

**Security model** · Admin pemulihan terpisah dari pemilik material kunci. Akses backup terbatas.

**Failure modes** · Jika penulis lama belum terisolasi atau penghitung eksternal tidak tepercaya atau tidak bisa diperbarui, pertahankan mode baca saja. Upgrade gagal menghentikan gelombang dan kembali ke binary kompatibel.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan epoch, konflik, waktu pulih dan data terakhir sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Siapkan backup serta penghitung epoch di lokasi terpisah. Periksa arsip terverifikasi dan penghitung independen.
- AC-2 · Pulihkan backup usang tanpa satu Worker, hentikan proses tepat setelah reservasi epoch, lalu ulangi. Periksa kenaikan nilai dan blokir sesi lama. Uji penghitung tidak tersedia serta upgrade gagal pada satu Worker.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T16. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/_root/0004-backup-dan-upgrade/index.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0031, SCP-0033 | Siapkan backup serta penghitung epoch di lokasi terpisah | arsip terverifikasi dan penghitung independen | AC-1 | 2 |
| B02 | B01 | Pulihkan data, CA dan secret sintetis | lingkungan terisolasi baca saja | AC-1 | 2 |
| B03 | B02 | Bandingkan inventaris dan tampung konflik | daftar keputusan pemilik | AC-1 | 2 |
| B04 | B03 | Terbitkan epoch baru dan uji kembalinya node yang absen | satu penulis, resync lengkap dan rilis uji pulih | AC-1 | 3 |
| B05 | B04 | Latih upgrade dan pembatalan gelombang | matriks dua versi dan backup awal | AC-2 | 2 |
| B06 | B05 | Dokumentasikan latihan | catatan waktu dan prosedur pemulihan | AC-3 | 1 |

## Consequences

**Positive** · Workload setelah backup dapat dipertahankan.

**Negative / tradeoffs** · Konflik memerlukan keputusan manusia.

**Neutral** · Operasi menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan catatan waktu dan prosedur pemulihan dalam tinjauan GA dan catatan rilis.
