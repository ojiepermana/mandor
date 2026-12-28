# 0012. Menjadwalkan drain dan mengirim peringatan terdeduplikasi

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mengotomatiskan pemeliharaan, retensi dan ekspor telemetri. Pemicu UTC tersimpan dan pengiriman keluar terdeduplikasi menjadi pendekatan yang diusulkan. Restart tidak menggandakan perawatan atau peringatan.

[SCP-0046](../../scope/mandor-manager/scope.md#scp-0046) · M4 · P1 · mandor-manager · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 02, 25, OBS-01, OBS-02, OBS-03, US-03<br>
Prasyarat teknis · [SCP-0044](../mandor-gateway/0004-dua-gateway.md).<br>
Area sasaran · `crates/mandor-manager/`, `crates/mandor-jobs/`.

Tambahan produksi sesudah pilot. Semua syarat P0 tetap berlaku.

## Context

Tim Operasi menangani bagian ini di `mandor-manager`. Mengotomatiskan pemeliharaan, retensi dan ekspor telemetri.

Target M4 memerlukan bukti pada batas komponen ini. Klaim ganda tertolak dan slot baru menunggu jendela sah. Pengiriman ulang memakai ID semula. Retensi menjaga bukti dan digest yang masih dirujuk.

## Requirements

**User stories**

Sebagai operator, saya ingin menjadwalkan drain dan mengirim peringatan terdeduplikasi. Tujuan saya adalah mengotomatiskan pemeliharaan, retensi dan ekspor telemetri.

**Acceptance criteria**

- **AC-1**: Restart saat klaim menghasilkan satu job per jadwal dan waktu UTC. Penerima mengenali satu notifikasi awal dan satu pemulihan untuk satu insiden.
- **AC-2**: Pembatalan sebelum klaim mencegah job. Jendela tertutup menahan slot berikutnya hingga persetujuan baru. Retensi melindungi digest dan bukti yang masih diperlukan.
- **AC-3**: Klaim ganda tertolak dan slot baru menunggu jendela sah. Pengiriman ulang memakai ID semula. Retensi menjaga bukti dan digest yang masih dirujuk.

## Options considered

### Option 1: Pemicu UTC tersimpan dan pengiriman keluar terdeduplikasi

**Pros**: Restart tidak menggandakan perawatan atau peringatan. (basis: PRD 02, 25, OBS-01, OBS-02)

**Cons**: Status pengiriman memerlukan retensi sendiri.

### Option 2: Timer lokal tiap proses

**Pros**: Mudah dipasang pada satu host. (basis: perbandingan terhadap PRD 02)

**Cons**: Pemulihan proses dapat melewatkan jadwal.

## Decision

**Chosen option**: Option 1, Pemicu UTC tersimpan dan pengiriman keluar terdeduplikasi. (basis: PRD 02, 25, OBS-01, OBS-02)

POST /nodes/{id}/drain-schedules memuat waktu UTC, batas jendela serta pemilik. Tunda atau batalkan sebelum klaim. Ulangi izin, pratinjau, kapasitas dan riwayat konfirmasi sebelum drain. Bedakan jadwal yang terlewat dan perpindahan yang sudah aktif. Pembersihan otomatis menghormati batas SCP-0033 serta kebijakan final organisasi. Ekspor ke OpenTelemetry Collector dengan antrean terbatas. Kirim webhook per transisi insiden dengan ID stabil dan persetujuan tujuan. Data build meliputi durasi, SHA, digest, ukuran dan status.

## Rationale

Klaim atomik menentukan hasil saat pembatalan datang bersamaan. Batas waktu membatasi awal langkah baru. Menunggu bukti perpindahan yang sedang berlangsung menghindari pelepasan port terlalu cepat.

## Feature design

### Klaim jadwal dan akhir jendela

Klaim dan pembatalan memakai lock yang sama pada baris jadwal. Dalam satu transaksi klaim, periksa status aktif, versi, izin, waktu UTC Manager, awal inklusif, akhir eksklusif dan pembatalan. Buat job unik untuk schedule_id dan scheduled_at serta catat klaim. Jika pembatalan lebih dulu, jangan buat job. Jika klaim lebih dulu, permintaan pembatalan atau penundaan menerima 409 beserta job_id. Operator dapat meminta penghentian aman operasi aktif melalui jalur terpisah.

Periksa ulang jendela dan dampak sebelum cordon serta sebelum memulai setiap slot, termasuk sesudah restart. Bila waktu habis sebelum cordon, tandai Missed. Jika Worker sudah ditutup dan belum ada perpindahan aktif, baik sebelum slot pertama maupun di antara dua slot, langsung tandai Paused. Pertahankan cordon dan larangan memulai slot baru setelah restart. Bila perpindahan sedang berjalan, hentikan penjadwalan slot berikutnya dan selesaikan hanya langkah aktif hingga titik aman menurut [SCP-0032](0008-drain-worker.md). Tunggu ACK, drain dan bukti stop atau pertahankan karantina bila hasil tidak pasti. Jaga Worker tetap Cordoned dan lindungi reservasi yang belum aman dilepas. Simpan langkah terakhir, tandai Paused, beri tahu operator dan tahan izin perawatan. Lanjutkan hanya dengan jendela baru yang disetujui, dampak yang dikonfirmasi ulang dan referensi operasi lama.

**Data model sketch** dan **State transitions**

Satu job unik per schedule_id dan scheduled_at UTC. Insiden dan nomor transisi membentuk delivery_id. Pending → delivered atau gagal setelah retry terbatas.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/nodes/{id}/drain-schedules | POST | jadwal, node, alasan, konfirmasi | job_id, status, delivery_id dan waktu kirim | Izin drain lintas proyek dan hak konfigurasi notifikasi terpisah. Endpoint tujuan terdaftar dan rahasia penandatanganan eksternal. | Collector gagal tidak menahan heartbeat. Retry dengan ID sama sesuai REC-02. Penerima diminta membuang duplikat. Perubahan dampak memerlukan konfirmasi ulang. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/nodes/{id}/drain-schedules | job_id, status, delivery_id dan waktu kirim | Jadwal tersimpan, waktu Manager, agregat dan perubahan insiden. Respons penerima mencatat hasil |
| Klaim atau tunda drain | Status jadwal, slot terakhir dan alasan penahanan | Baris jadwal terkunci, jam Manager, riwayat klaim, inventaris Worker, hasil ACK dan langkah drain terakhir yang terbukti aman. |
| Verifikasi | satu transisi per ID dan bukti pemulihan utuh | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T14, T17, T19 |

**Key invariants** · Pembatalan sebelum klaim mencegah job. Jendela tertutup menahan slot berikutnya hingga persetujuan baru. Retensi melindungi digest dan bukti yang masih diperlukan.

**Security model** · Izin drain lintas proyek dan hak konfigurasi notifikasi terpisah. Endpoint tujuan terdaftar dan rahasia penandatanganan eksternal.

**Failure modes** · Collector gagal tidak menahan heartbeat. Retry dengan ID sama sesuai REC-02. Penerima diminta membuang duplikat. Perubahan dampak memerlukan konfirmasi ulang.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan job_id, status, delivery_id dan waktu kirim sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Jalankan klaim saat restart dan cocokkan jumlah job terhadap satu jadwal. Buka lalu pulihkan satu insiden. Cocokkan kedua transisi dengan dua ID pengiriman berbeda.
- AC-2 · Balik urutan commit pembatalan dan klaim. Tutup jendela saat menunggu ACK, mulai ulang Manager dan pastikan slot berikutnya tertahan. Uji jendela baru, kehilangan ACK webhook, duplikasi dan Collector mati. Ulangi penutupan segera setelah cordon sebelum slot pertama dan di antara dua slot. Pastikan status Paused bertahan sesudah restart sampai jendela baru disetujui.
- AC-3 · T14, T17, T19 · Buang ACK notifikasi, mulai ulang Manager ketika drain berstatus Paused dan jalankan pemangkasan. Pastikan retry memakai ID yang sama, penerima menghitung satu transisi, digest pemulihan dan buktinya tetap tersedia serta tidak ada slot baru dimulai.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0012-operasi-terjadwal.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0044 | Migrasikan jadwal serta pengiriman | kunci pemicu dan delivery unik | AC-1 | 1 |
| B02 | B01 | Klaim atomik dan cek ulang jendela tiap slot | pembatalan dan batas waktu dihormati | AC-1 | 2 |
| B03 | B02 | Otomatiskan retensi terukur | laporan pemangkasan per kelas | AC-1 | 2 |
| B04 | B03 | Ekspor telemetri dan webhook | insiden hingga pulih terlacak | AC-1 | 2 |
| B05 | B04 | Uji balapan klaim, habis waktu dan putus Collector | slot tertahan, heartbeat dan notifikasi terjaga | AC-2 | 2 |
| B06 | B05 | Uji replay notifikasi dan retensi saat drain tertahan | satu transisi per ID dan bukti pemulihan utuh | AC-3 | 1 |

## Consequences

**Positive** · Restart tidak menggandakan perawatan atau peringatan.

**Negative / tradeoffs** · Status pengiriman memerlukan retensi sendiri.

**Neutral** · Operasi menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan satu transisi per ID dan bukti pemulihan utuh dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 02, 25, OBS-01, OBS-02, OBS-03, US-03 dan [SCP-0046](../../scope/mandor-manager/scope.md#scp-0046).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
