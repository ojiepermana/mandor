# 0001. Memesan slot dan port secara atomik

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menjelaskan kapasitas saat dua layanan berebut tempat yang sama. Simulasi deterministik dan reservasi terkunci menjadi pendekatan yang diusulkan. Alasan PendingCapacity dapat direproduksi.

[SCP-0021](../../scope/mandor-scheduler/scope.md#scp-0021) · M2 · P0 · mandor-scheduler · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 09, 13, SCH-01, SCH-02, SCH-03, NET-04, NET-05<br>
Prasyarat teknis · [SCP-0020](../mandor-jobs/0001-antrean-dan-replay.md).<br>
Area sasaran · `crates/mandor-scheduler/`, `crates/mandor-store/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Backend menangani bagian ini di `mandor-scheduler`. Menjelaskan kapasitas saat dua layanan berebut tempat yang sama.

Target M2 memerlukan bukti pada batas komponen ini. Satu reservasi menang pada slot terakhir. Layanan lain melihat kekurangan terukur atau aturan pemisahan yang menahannya dan dijadwalkan ulang ketika kapasitas sesuai tersedia.

## Requirements

**User stories**

Sebagai operator, saya ingin memesan slot dan port secara atomik. Tujuan saya adalah menjelaskan kapasitas saat dua layanan berebut tempat yang sama.

**Acceptance criteria**

- **AC-1**: Dari contoh SCH-02, kandidat dengan memori 384 MiB gagal dan Worker kedua mendapat surge bila pemisahan hanya preferensi.
- **AC-2**: AntiAffinity wajib pada host terisi memblokir penempatan. Dua layanan memperebutkan satu slot menghasilkan satu reservasi.
- **AC-3**: Satu reservasi menang pada slot terakhir. Layanan lain melihat kekurangan terukur atau aturan pemisahan yang menahannya dan dijadwalkan ulang ketika kapasitas sesuai tersedia.

## Options considered

### Option 1: Simulasi deterministik dan reservasi terkunci

**Pros**: Alasan PendingCapacity dapat direproduksi. (basis: PRD 09, 13, SCH-01, SCH-02)

**Cons**: Slot populer menambah konflik transaksi.

### Option 2: Pemilihan berdasar metrik terkini

**Pros**: Murah saat trafik kecil. (basis: perbandingan terhadap PRD 09)

**Cons**: Pengukuran tidak memuat reservasi yang belum berjalan.

## Decision

**Chosen option**: Option 1, Simulasi deterministik dan reservasi terkunci. (basis: PRD 09, 13, SCH-01, SCH-02)

Pilih hanya Ready dengan heartbeat segar, arsitektur dan runtime cocok, label, jaringan dan kebijakan tujuan sesuai. Hitung alokasi dikurangi cadangan sistem serta reservasi aktif dan tertunda. Tambah surge. Penempatan manual tetap melalui filter. Spread mengurutkan jumlah replica service paling sedikit, memori tersisa terbesar lalu node_id menaik. Terapkan antiAffinity wajib sebelum preferensi. Preview hanya simulasi. Saat commit, kunci kapasitas sesuai urutan ID, cek kembali kuota dan simpan assignment, reservasi, lease port dan outbox atomik. Bila balapan, pilih ulang.

## Rationale

Alasan PendingCapacity dapat direproduksi. Pilihan ini penting pada M2 karena menjelaskan kapasitas saat dua layanan berebut tempat yang sama. Pemilihan berdasar metrik terkini juga layak dipertimbangkan. Pengukuran tidak memuat reservasi yang belum berjalan.

## Feature design

**Konkurensi lintas Worker.** Urutan lock tetap adalah kuota proyek, kuota environment, service, kapasitas Worker terurut menurut node_id lalu lease port. Validasi ulang semua angka dalam transaksi. Uji dua Worker berbeda dengan dua layanan dan kuota proyek tersisa satu slot. Tepat satu boleh lolos.

### Persaingan dengan cordon

Di bawah lock kuota proyek, lalu environment, kunci baris kapasitas Worker sesuai urutan ID dan periksa lagi status Ready, cordon dan versi inventaris sebelum menulis. Setiap perubahan assignment atau reservasi, termasuk pembatalan, memutakhirkan versi di bawah lock Worker yang sama. Jika cordon menang, batalkan pilihan dan ulangi simulasi. Jika reservasi menang, perbedaan versi menggugurkan konfirmasi drain lama pada [SCP-0032](../mandor-manager/0008-drain-worker.md). Transaksi cordon tidak mengambil lock kuota setelah lock Worker.

**Data model sketch** dan **State transitions**

Reservasi tertunda → aktif → pensiun. Satu lease hidup per node, IP privat, port dan protokol termasuk Quarantined. Slot aktif dan kandidat terpisah.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Simulasi dan reservasi | Lokal atau integrasi | service_id, revision_id, slot, generation | node_id, assignment_id, port atau alasan | Scheduler internal, domain proyek divalidasi di Manager. Tidak boleh memakai Worker Cordoned. | Jika tidak cukup, PendingCapacity dengan kekurangan terukur. Evaluasi ulang saat kapasitas berubah tanpa mengurangi jumlah sehat. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Simulasi dan reservasi | node_id, assignment_id, port atau alasan | Kapasitas dari inventaris dan cadangan konfigurasi host. Port bebas terkecil dalam 20000 sampai 29999 dari port_leases. ID dibuat Manager. |
| Verifikasi | alasan PendingCapacity, satu pemenang dan jejak antre ulang | Bukti B01, B02, B03, B04 dan bukti lokal terkait T04, T08. Saat penerimaan, catat candidate_id, kasus, putaran, inventaris sebelum dan sesudah serta hasil klien tersanitasi. |

**Key invariants** · AntiAffinity wajib pada host terisi memblokir penempatan. Dua layanan memperebutkan satu slot menghasilkan satu reservasi.

**Security model** · Scheduler internal, domain proyek divalidasi di Manager. Tidak boleh memakai Worker Cordoned.

**Failure modes** · Jika tidak cukup, PendingCapacity dengan kekurangan terukur. Evaluasi ulang saat kapasitas berubah tanpa mengurangi jumlah sehat.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan node_id, assignment_id, port atau alasan sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Gunakan contoh SCH-02. Pastikan sisa 384 MiB tidak dapat memuat 512 MiB, kandidat kedua dipilih saat pemisahan hanya preferensi dan hasil preview tidak mengurangi kuota.
- AC-2 · Jalankan dua transaksi bersamaan dan ulangi dengan satu port karantina tersisa. Ubah antiAffinity menjadi wajib dan periksa alasan penolakan masing-masing Worker.
- AC-3 · T04 dan T08 · Batasi kuota proyek menjadi satu slot tersisa, lalu ajukan dua layanan pada Worker berbeda. Periksa satu pemenang dan alasan PendingCapacity. Bebaskan kuota dan satu port sah. Evaluasi ulang harus menghasilkan satu assignment untuk layanan yang menunggu tanpa mengambil port karantina.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-scheduler/0001-kapasitas-dan-port.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0020 | Migrasikan kapasitas dan lease | kendala unik port dan reservasi | AC-1 | 1 |
| B02 | B01 | Gunakan satu simulasi untuk preview | urutan dan alasan tiap Worker | AC-1 | 2 |
| B03 | B02 | Kunci alokasi bersama outbox | satu transaksi penempatan | AC-1 | 2 |
| B04 | B03 | Uji balapan dan pemisahan | pemenang tunggal dan PendingCapacity | AC-2 | 2 |
| B05 | B04 | Uji evaluasi ulang dan terbitkan diagnostik kuota | alasan PendingCapacity, satu pemenang dan jejak antre ulang | AC-3 | 1 |

## Consequences

**Positive** · Alasan PendingCapacity dapat direproduksi.

**Negative / tradeoffs** · Slot populer menambah konflik transaksi.

**Neutral** · Backend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan tabel perhitungan dan prosedur antre ulang dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 09, 13, SCH-01, SCH-02, SCH-03, NET-04, NET-05 dan [SCP-0021](../../scope/mandor-scheduler/scope.md#scp-0021).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
