# 0003. Pulih dari crash dan putus kendali tanpa duplikasi

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Membedakan putus jaringan dari host mati. Pemulihan berbasis kepemilikan dan bukti isolasi menjadi pendekatan yang diusulkan. Putus jaringan tidak menggandakan efek bisnis.

[SCP-0031](../../scope/mandor-agent/scope.md#scp-0031) · M3 · P0 · mandor-agent · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 07, 10, 12, 13, KIR-02, FAIL-01, FAIL-02, FAIL-03, NET-05, REC-03<br>
Prasyarat teknis · [SCP-0029](../mandor-manager/0006-pemulihan-rilis.md).<br>
Area sasaran · `crates/mandor-agent/`, `crates/mandor-manager/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Runtime menangani bagian ini di `mandor-agent`. Membedakan putus jaringan dari host mati.

Target M3 memerlukan bukti pada batas komponen ini. Trafik sah bertahan 30 menit tanpa Manager dan PostgreSQL. Saat tersambung kembali, perintah lama tertolak dan jumlah assignment tidak bertambah pada host yang belum terbukti berhenti.

## Requirements

**User stories**

Sebagai operator, saya ingin pulih dari crash dan putus kendali tanpa duplikasi. Tujuan saya adalah membedakan putus jaringan dari host mati.

**Acceptance criteria**

- **AC-1**: Selama 30 menit tanpa Manager dan database, trafik sah bertahan. Reconnect tidak membentuk job baru untuk langkah selesai.
- **AC-2**: Hilang gRPC saja tidak memicu penggantian. Crash kelima menghentikan loop dan host ambigu tidak mendapat salinan otomatis.
- **AC-3**: Trafik sah bertahan 30 menit tanpa Manager dan PostgreSQL. Saat tersambung kembali, perintah lama tertolak dan jumlah assignment tidak bertambah pada host yang belum terbukti berhenti.

## Options considered

### Option 1: Pemulihan berbasis kepemilikan dan bukti isolasi

**Pros**: Putus jaringan tidak menggandakan efek bisnis. (basis: PRD 07, 10, 12, 13)

**Cons**: Tanpa bukti aman, pengganti bisa menunggu operator.

### Option 2: Pemindahan langsung saat heartbeat hilang

**Pros**: Waktu penggantian lebih pendek. (basis: perbandingan terhadap PRD 07)

**Cons**: Host lama mungkin masih menjalankan tugas.

## Decision

**Chosen option**: Option 1, Pemulihan berbasis kepemilikan dan bukti isolasi. (basis: PRD 07, 10, 12, 13)

Kiri satu pemilik restart setelah M0 membuktikan unless-stopped. Agent menghitung lima crash dalam sepuluh menit, menghentikan loop dengan stop terverifikasi, menarik endpoint dan melaporkan CrashLoop sampai tindakan operator atau revisi baru. Heartbeat setiap 10 detik. Dari last_seen Manager, mulai 30 detik Suspect dan larang placement, 60 detik Offline dan beri tahu, 120 detik baru evaluasi pengganti. Jika HTTP Gateway tetap sehat, pertahankan. Jika gagal, tarik rute, tunggu semua ACK atau bukti isolasi jaringan. Pengganti otomatis hanya untuk duplicateSafe yang disahkan. Nilai default false memerlukan bukti stop atau fencing eksternal dan keputusan operator.

## Rationale

Putus jaringan tidak menggandakan efek bisnis. Pilihan ini penting pada M3 karena membedakan putus jaringan dari host mati. Pemindahan langsung saat heartbeat hilang juga layak dipertimbangkan. Host lama mungkin masih menjalankan tugas.

## Feature design

### Kembali setelah isolasi

Node yang tidak hadir saat pemulihan [SCP-0035](../_root/0004-backup-dan-upgrade/index.md) tetap terisolasi. Cocokkan epoch dari sesi baru, identitas dan inventaris lengkap. Minta keputusan untuk konflik sebelum membuka jalur perintah. Hanya setelah snapshot terkini diakui dan probe sah boleh menerima trafik. Sesi lama dan heartbeat saja tidak memberi izin penggunaan kembali port.

**Data model sketch** dan **State transitions**

Normal → Suspect → Offline → Blocked atau pemulihan. Reconnect membawa boot_id, watermark, inventaris penuh dan periode log hilang. Drain objek usang hanya sesuai label.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Heartbeat dan Inventory | Lokal atau integrasi | node_id, boot_id, seq, assignment | umur observasi, status node, keputusan pemindahan | Admin infrastruktur mengesahkan isolasi, pemilik aplikasi bertanggung jawab atas duplicateSafe. | Manager atau database gagal menahan mutasi. API tulis yang masih dapat menjawab memberi 503. Agent mempertahankan tugas terakhir dan Gateway memakai snapshot serta kredensial sah. Reboot wajib memeriksa batas dan probe ulang. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Heartbeat dan Inventory | umur observasi, status node, keputusan pemindahan | Jam terima Manager, probe per Gateway, ACK, kebijakan revisi dan bukti isolasi oleh operator |
| Verifikasi | inventaris sebelum dan sesudah reconnect serta jejak trafik | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T02, T05, T07, T15. Saat penerimaan, catat candidate_id, kasus, putaran, inventaris sebelum dan sesudah serta hasil klien tersanitasi. |

**Key invariants** · Hilang gRPC saja tidak memicu penggantian. Crash kelima menghentikan loop dan host ambigu tidak mendapat salinan otomatis.

**Security model** · Admin infrastruktur mengesahkan isolasi, pemilik aplikasi bertanggung jawab atas duplicateSafe.

**Failure modes** · Manager atau database gagal menahan mutasi. API tulis yang masih dapat menjawab memberi 503. Agent mempertahankan tugas terakhir dan Gateway memakai snapshot serta kredensial sah. Reboot wajib memeriksa batas dan probe ulang.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan umur observasi, status node, keputusan pemindahan sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Bandingkan waktu penerimaan heartbeat dengan transisi Suspect, Offline dan evaluasi pengganti setelah 30, 60 dan 120 detik. Selama 30 menit tanpa Manager dan PostgreSQL, cocokkan respons dengan tujuan terakhir yang sah.
- AC-2 · Bandingkan partisi gRPC, mati total host, lima crash dalam sepuluh menit dan reboot dengan jurnal rusak. Periksa stop terverifikasi serta keputusan untuk host ambigu.
- AC-3 · T02, T05, T07 dan T15 · Sesudah pemulihan Manager, kembalikan Worker lama dengan inventaris penuh dan kirim ulang langkah usang. Bandingkan assignment, slot yang menjawab klien dan status port sebelum dan sesudah. Pastikan tidak ada job untuk langkah selesai, salinan baru atau akses sebelum isolasi dicabut.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-agent/0003-pulih-setelah-partisi.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0029 | Catat jendela crash dan heartbeat | timeline batas 30, 60 dan 120 detik | AC-1 | 1 |
| B02 | B01 | Terapkan CrashLoop dan reboot | stop terverifikasi dan probe baru | AC-1 | 2 |
| B03 | B02 | Hubungkan ACK serta izin pemindahan | keputusan berdasarkan bukti isolasi | AC-1 | 2 |
| B04 | B03 | Rekonsiliasi inventaris saat kembali | objek asing tetap utuh | AC-1 | 2 |
| B05 | B04 | Uji partisi dan kontinuitas 30 menit | trafik klien dan jumlah assignment | AC-2 | 2 |
| B06 | B05 | Verifikasi rekonsiliasi dan tulis prosedur isolasi | inventaris sebelum dan sesudah reconnect serta jejak trafik | AC-3 | 1 |

## Consequences

**Positive** · Putus jaringan tidak menggandakan efek bisnis.

**Negative / tradeoffs** · Tanpa bukti aman, pengganti bisa menunggu operator.

**Neutral** · Runtime menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan pemulihan tanpa duplikasi dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 07, 10, 12, 13, KIR-02, FAIL-01, FAIL-02, FAIL-03, NET-05, REC-03 dan [SCP-0031](../../scope/mandor-agent/scope.md#scp-0031).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
