# 0001. Menjalankan satu replica contoh pada host pilihan

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menguji satu perintah nyata dari Manager sampai bukti probe lokal. Satu assignment lab nyata berlabel menjadi pendekatan yang diusulkan. Proses dan probe dapat diperiksa sebelum scheduler lengkap.

[SCP-0014](../../scope/mandor-agent/scope.md#scp-0014) · M1 · P0 · mandor-agent · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 07, 10, 15, 17, 23, KIR-01, REC-01, SEC-02, DATA-03<br>
Prasyarat teknis · [SCP-0013](../mandor-manager/0002-registrasi-node.md).<br>
Area sasaran · `crates/mandor-agent/`, `crates/mandor-runtime-kiri/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Runtime menangani bagian ini di `mandor-agent`. Menguji satu perintah nyata dari Manager sampai bukti probe lokal.

Target M1 memerlukan bukti pada batas komponen ini. Setelah koneksi putus dan command diulang, satu assignment tetap memakai satu container. Probe 500 menunjukkan Running tanpa Ready sampai tiga respons 200 beruntun.

## Requirements

**User stories**

Sebagai operator, saya ingin menjalankan satu replica contoh pada host pilihan. Tujuan saya adalah menguji satu perintah nyata dari Manager sampai bukti probe lokal.

**Acceptance criteria**

- **AC-1**: Satu perintah sah menghasilkan satu objek terkelola dan tiga probe sukses mengubah kesiapan tanpa mengganti identitas.
- **AC-2**: Probe 500 tetap Running tanpa Ready. Pengiriman ulang setelah create tidak menambah objek dan label asing tidak diubah.
- **AC-3**: Setelah koneksi putus dan command diulang, satu assignment tetap memakai satu container. Probe 500 menunjukkan Running tanpa Ready sampai tiga respons 200 beruntun.

## Options considered

### Option 1: Satu assignment lab nyata berlabel

**Pros**: Proses dan probe dapat diperiksa sebelum scheduler lengkap. (basis: PRD 07, 10, 15, 17)

**Cons**: Operator perlu menentukan host dan slot secara eksplisit.

### Option 2: Simulasi inventaris

**Pros**: Bisa dijalankan tanpa Worker. (basis: perbandingan terhadap PRD 07)

**Cons**: Belum membuktikan jalur runtime dan jurnal.

## Decision

**Chosen option**: Option 1, Satu assignment lab nyata berlabel. (basis: PRD 07, 10, 15, 17)

Manager menerima satu permintaan admin lab untuk digest publik tetap approval-api tanpa secret nyata. Gunakan satu Worker Ready, reservasi eksplisit pada port privat bebas, transaksi tujuan dan outbox minimum. CLI fixture internal melalui API Manager, tanpa bypass Agent. Agent memeriksa kemampuan Kiri, label instalasi, digest, platform, limit dan kebijakan host. Simpan Accepted sebelum efek, inspect berdasarkan label sebelum mengulang. Laporkan Running saat proses hidup. Readiness GET /ready tiap 5 detik, timeout 2 detik, tiga 200 berurutan sebelum 90 detik. Tidak menerbitkan trafik publik. Jalur lab dibatasi profil evaluasi dan memakai kontrak yang diperluas M2.

## Rationale

Proses dan probe dapat diperiksa sebelum scheduler lengkap. Pilihan ini penting pada M1 karena menguji satu perintah nyata dari Manager sampai bukti probe lokal. Simulasi inventaris juga layak dipertimbangkan. Belum membuktikan jalur runtime dan jurnal.

## Feature design

**Jalur lab.** POST /api/v1/lab/assignments hanya aktif pada lab. Input service_id, worker_id, digest dan port. Manager membuat deployment_id, generation, assignment_id dan job dalam transaksi inti. 202 berisi URL status. Konflik port atau target memberi 409. Service berasal dari fixture M1 tersanitasi satu slot tanpa rute. Fixture lengkap bagian 24 digunakan di M2.

**Data model sketch** dan **State transitions**

Assignment unik per slot dan generation. command_journal, generation_watermark dan event_spool dalam satu transaksi SQLite. Accepted → Running → Ready atau gagal.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Command dan Result | Lokal atau integrasi | assignment_id, generation, action, step, spec_hash | container_id, running, ready, status probe | Hanya Agent pemilik boleh mengakses socket. Tolak privileged, host PID atau network, mount bebas, device, socket dan capability tambahan. | Jika pencatatan gagal, tahan efek. Bila ACK hilang, periksa objek lama dan lanjutkan. Objek asing dilaporkan Unmanaged. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Command dan Result | container_id, running, ready, status probe | Label dan inspect Kiri, hasil HTTP lokal, jurnal berdasarkan assignment dan langkah |
| Verifikasi | satu container dan satu transisi Ready setelah replay | Bukti B01, B02, B03, B04 dan bukti lokal terkait T02, T05. Saat penerimaan, catat candidate_id, kasus, putaran, inventaris sebelum dan sesudah serta hasil klien tersanitasi. |

**Key invariants** · Probe 500 tetap Running tanpa Ready. Pengiriman ulang setelah create tidak menambah objek dan label asing tidak diubah.

**Security model** · Hanya Agent pemilik boleh mengakses socket. Tolak privileged, host PID atau network, mount bebas, device, socket dan capability tambahan.

**Failure modes** · Jika pencatatan gagal, tahan efek. Bila ACK hilang, periksa objek lama dan lanjutkan. Objek asing dilaporkan Unmanaged.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan container_id, running, ready, status probe sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Jalankan satu permintaan lab. Cocokkan deployment_id, assignment_id dan label dengan inspect dari satu Worker. Tiga 200 harus mengubah kesiapan pada container yang sama.
- AC-2 · Putus koneksi sesudah create dan sebelum Result, ulangi command dan periksa jurnal, jumlah objek serta urutan event. Pastikan label asing tidak berubah.
- AC-3 · T02 dan T05 · Pertahankan proses hidup, paksa /ready memberi 500, lalu 200, 200, 500 dan tiga 200. Setelah replay, hanya tiga sukses terakhir boleh menghasilkan Ready. Cocokkan container_id sebelum dan sesudah dengan inventaris Manager.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-agent/0001-replica-pertama.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0013 | Tambahkan spool dan reservasi minimum | penempatan lab tercatat | AC-1 | 1 |
| B02 | B01 | Kirim perintah Manager hingga inspect Kiri | proses contoh berlabel | AC-1 | 2 |
| B03 | B02 | Laporkan probe lokal dan inventaris | dua kondisi terpisah | AC-1 | 2 |
| B04 | B03 | Uji pengiriman ulang dan objek asing | satu objek setelah replay | AC-2 | 2 |
| B05 | B04 | Bandingkan urutan probe dengan inventaris dan tulis cleanup | satu container dan satu transisi Ready setelah replay | AC-3 | 1 |

## Consequences

**Positive** · Proses dan probe dapat diperiksa sebelum scheduler lengkap.

**Negative / tradeoffs** · Operator perlu menentukan host dan slot secara eksplisit.

**Neutral** · Runtime menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan bukti operasi satu slot dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 07, 10, 15, 17, 23, KIR-01, REC-01, SEC-02, DATA-03 dan [SCP-0014](../../scope/mandor-agent/scope.md#scp-0014).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
