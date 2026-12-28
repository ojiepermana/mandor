# 0008. Mengosongkan Worker setelah kapasitas terbukti

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Memberi operator pratinjau dampak perawatan host. Drain bertahap dengan simulasi kapasitas menjadi pendekatan yang diusulkan. Operator mengetahui blocker sebelum perawatan.

[SCP-0032](../../scope/mandor-manager/scope.md#scp-0032) · M3 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 03, 04, 06, US-03, CLI-03, NODE-02, NET-04<br>
Prasyarat teknis · [SCP-0030](0007-siklus-layanan.md), [SCP-0031](../mandor-agent/0003-pulih-setelah-partisi.md).<br>
Area sasaran · `crates/mandor-manager/`, `crates/mandor-cli/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Operasi menangani bagian ini di `mandor-manager`. Memberi operator pratinjau dampak perawatan host.

Target M3 memerlukan bukti pada batas komponen ini. Izin perawatan tetap tertahan selama ada reservasi, instruksi tertunda, koneksi, proses atau port yang belum aman. Setelah pemeriksaan lengkap, Worker tetap Cordoned.

## Requirements

**User stories**

Sebagai operator, saya ingin mengosongkan Worker setelah kapasitas terbukti. Saya perlu memberi operator pratinjau dampak perawatan host.

**Acceptance criteria**

- **AC-1**: Simulasi melaporkan seluruh layanan terdampak tanpa mutasi. Sesudah drain, Worker tetap Cordoned dan tidak lagi menerima permintaan baru atau menjalankan tugas lama.
- **AC-2**: Penempatan yang kalah balapan dengan cordon mencari Worker lain. Reservasi tertunda, ACK yang hilang, kapasitas kurang atau Worker tidak sehat menahan aksi yang memerlukan kondisi aman.
- **AC-3**: Izin perawatan tetap tertahan selama ada reservasi, instruksi tertunda, koneksi, proses atau port yang belum aman. Setelah pemeriksaan lengkap, Worker tetap Cordoned.

## Options considered

### Option 1: Drain bertahap dengan simulasi kapasitas

**Pros**: Operator mengetahui blocker sebelum perawatan. (basis: PRD 03, 04, 06, US-03)

**Cons**: Kapasitas cadangan diperlukan.

### Option 2: Menghentikan host sebelum menjadwalkan ulang

**Pros**: Mempercepat pekerjaan pada host kosong. (basis: perbandingan terhadap PRD 03)

**Cons**: Risiko downtime untuk beban yang tidak dapat dipindah.

## Decision

**Chosen option**: Option 1, Drain bertahap dengan simulasi kapasitas. (basis: PRD 03, 04, 06, US-03)

worker cordon menutup placement baru. worker uncordon hanya setelah preflight sehat. worker drain NAMA --dry-run memeriksa seluruh workload, kapasitas pengganti, kebijakan placement dan koneksi tanpa mutasi. Eksekusi dikonfirmasi terhadap versi inventaris terkini. Pindahkan satu slot per putaran dengan aturan SCP-0025. Sebelum izin maintenance, verifikasi ACK, koneksi selesai, proses berhenti dan endpoint lama tidak terpilih. Worker tetap Cordoned setelah selesai.

## Rationale

Operator mengetahui blocker sebelum perawatan. Pilihan ini penting pada M3 karena memberi operator pratinjau dampak perawatan host. Menghentikan host sebelum menjadwalkan ulang juga layak dipertimbangkan. Risiko downtime untuk beban yang tidak dapat dipindah.

## Feature design

### Satu batas untuk drain dan penempatan

Ketika operator mengonfirmasi drain, Manager mengambil lock pada baris kapasitas Worker yang juga dipakai scheduler [SCP-0021](../mandor-scheduler/0001-kapasitas-dan-port.md). Periksa kembali versi inventaris dan hak akses. Dalam transaksi itu, lakukan cordon dan bekukan daftar assignment serta seluruh reservasi aktif dan tertunda berikut versinya. Bila dampak berubah dari preview, batalkan transaksi dengan 409 dan minta konfirmasi baru. Scheduler yang memperoleh lock belakangan memeriksa ulang status dan mengulang pemilihan bila Worker sudah ditutup.

Sesudah commit, selesaikan atau batalkan reservasi tertunda berdasarkan jurnal dan hasil aktual. Tahan izin perawatan sampai tidak ada reservasi tertunda, penempatan aktif, koneksi lama, lease tak aman atau instruksi yang masih dapat menciptakan proses. Bila kapasitas kurang, pertahankan cordon dan lanjutkan dari bukti langkah terakhir.

**Data model sketch** dan **State transitions**

Ready → Cordoned → Draining → Cordoned. Blokir bila prasyarat berubah. Simpan progres per assignment.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/nodes/{id}/drain | POST | mode, versi inventaris, konfirmasi | layanan terdampak, kekurangan, job_id dan progres | Operator pada scope yang diberi. Lintas proyek memerlukan hak infrastruktur terpisah. | Bila kapasitas berkurang, hentikan putaran berikut dan tampilkan blocker. Lanjutkan dari slot terakhir yang selesai setelah evaluasi ulang. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/nodes/{id}/drain | layanan terdampak, kekurangan, job_id dan progres | Assignments aktif, simulasi scheduler, jumlah koneksi Gateway, hasil stop Agent |
| Izinkan perawatan | Daftar pekerjaan yang harus habis dan alasan penahanan | Versi inventaris yang dikonfirmasi, assignments, reservations dan port_leases di bawah lock Worker. Hasil akhir berasal dari jurnal Agent, ACK dan penghitung koneksi. |
| Verifikasi | daftar bukti dan alasan penahanan izin | Bukti B01, B02, B03, B04 dan bukti lokal terkait T04, T08, T15 |

**Key invariants** · Penempatan yang kalah balapan dengan cordon mencari Worker lain. Reservasi tertunda, ACK yang hilang, kapasitas kurang atau Worker tidak sehat menahan aksi yang memerlukan kondisi aman.

**Security model** · Operator pada scope yang diberi. Lintas proyek memerlukan hak infrastruktur terpisah.

**Failure modes** · Bila kapasitas berkurang, hentikan putaran berikut dan tampilkan blocker. Lanjutkan dari slot terakhir yang selesai setelah evaluasi ulang.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan layanan terdampak, kekurangan, job_id dan progres sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Bandingkan inventaris sebelum dan sesudah simulasi, lalu konfirmasi drain. Periksa kesiapan tiap pengganti, status Cordoned dan tidak adanya trafik baru ke host asal.
- AC-2 · Jalankan drain dan reservasi terakhir dalam kedua urutan commit. Hasilnya harus berupa reservasi yang masuk evaluasi ulang atau penempatan yang ditolak. Uji juga host sakit, kapasitas berkurang dan pemulihan setelah restart.
- AC-3 · T04, T08, T15 · Hentikan Manager setelah pergantian rute tetapi sebelum bukti stop. Setelah restart, coba terbitkan izin perawatan. Pastikan penolakan bertahan sampai jurnal, ACK, koneksi, reservasi dan port seluruhnya aman. Coba uncordon saat preflight gagal.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0008-drain-worker.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0030, SCP-0031 | Kunci Worker saat cordon dan catat seluruh reservasi | daftar penempatan dan reservasi konsisten | AC-1 | 1 |
| B02 | B01 | Hitung dampak tanpa mutasi | daftar blocker per service | AC-1 | 2 |
| B03 | B02 | Pindahkan slot dan periksa syarat perawatan | tidak ada reservasi atau koneksi tersisa | AC-1 | 2 |
| B04 | B03 | Uji balapan drain dan placement melalui CLI | dua urutan commit, simulasi dan resume aman | AC-2 | 2 |
| B05 | B04 | Uji izin perawatan dan uncordon sesudah restart | daftar bukti dan alasan penahanan izin | AC-3 | 1 |

## Consequences

**Positive** · Operator mengetahui blocker sebelum perawatan.

**Negative / tradeoffs** · Kapasitas cadangan diperlukan.

**Neutral** · Operasi menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan daftar bukti dan alasan penahanan izin dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 03, 04, 06, US-03, CLI-03, NODE-02, NET-04 dan [SCP-0032](../../scope/mandor-manager/scope.md#scp-0032).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
