# 0002. Menyediakan dua endpoint privat terverifikasi

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menghubungkan hasil penempatan dengan alamat yang benar pada Worker. Verifikasi dua jalur sebelum menerima trafik menjadi pendekatan yang diusulkan. Port benar secara lokal dan dari jaringan Gateway.

[SCP-0022](../../scope/mandor-agent/scope.md#scp-0022) · M2 · P0 · mandor-agent · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 07, 13, 15, 17, NET-04, NET-05, KIR-01, SEC-02, SEC-03<br>
Prasyarat teknis · [SCP-0019](../mandor-manager/0004-versi-secret.md), [SCP-0021](../mandor-scheduler/0001-kapasitas-dan-port.md).<br>
Area sasaran · `crates/mandor-agent/`, `crates/mandor-runtime-kiri/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Runtime menangani bagian ini di `mandor-agent`. Menghubungkan hasil penempatan dengan alamat yang benar pada Worker.

Target M2 memerlukan bukti pada batas komponen ini. Sesudah reboot, dua slot hanya menerima trafik setelah berkas wajib dan kedua jalur probe pulih. Akses luar tertolak, pemilik port yang bentrok tetap hidup dan lease karantina tidak dipakai ulang.

## Requirements

**User stories**

Sebagai operator, saya ingin menyediakan dua endpoint privat terverifikasi. Tujuan saya adalah menghubungkan hasil penempatan dengan alamat yang benar pada Worker.

**Acceptance criteria**

- **AC-1**: Dua slot pada dua host dapat memakai nomor yang sama pada IP berbeda. Readiness baru dibutuhkan sesudah reboot.
- **AC-2**: Port privat tidak dapat diakses dari jaringan luar. Lease karantina tidak dipakai ulang walau proses sudah mati.
- **AC-3**: Sesudah reboot, dua slot hanya menerima trafik setelah berkas wajib dan kedua jalur probe pulih. Akses luar tertolak, pemilik port yang bentrok tetap hidup dan lease karantina tidak dipakai ulang.

## Options considered

### Option 1: Verifikasi dua jalur sebelum menerima trafik

**Pros**: Port benar secara lokal dan dari jaringan Gateway. (basis: PRD 07, 13, 15, 17)

**Cons**: Probe kedua memperpanjang pemanasan.

### Option 2: Verifikasi dari Agent saja

**Pros**: Lebih cepat menyatakan readiness lokal. (basis: perbandingan terhadap PRD 07)

**Cons**: Firewall dapat memblokir jalur pengguna.

## Decision

**Chosen option**: Option 1, Verifikasi dua jalur sebelum menerima trafik. (basis: PRD 07, 13, 15, 17)

Agent memeriksa pemilik IP dan port aktual setelah reservasi. Minta Kiri memetakan IP privat eksplisit. Periksa inspect, aturan firewall dan kepemilikan sesudah reboot. Saat tmpfs hilang, [SCP-0019](../mandor-manager/0004-versi-secret.md) menahan start sampai versi berkas sah terpasang kembali. Batalkan hasil probe dari boot lama. Laporkan tahap yang tertahan tanpa nilai berkas. Endpoint Probing hanya setelah kesiapan lokal. Gateway menjadi pemeriksa kedua pada integrasi SCP-0025. Probe HTTP tiap 5 detik dengan timeout 2 detik, tiga sukses 200 berturut dalam startup 90 detik, tiga gagal mengeluarkan dari rotasi dan tiga sukses memulihkan. Liveness terpisah. Saat pensiun keluarkan endpoint dari semua rute dan kumpulkan ACK sebelum drain dan stop.

## Rationale

Port benar secara lokal dan dari jaringan Gateway. Pilihan ini penting pada M2 karena menghubungkan hasil penempatan dengan alamat yang benar pada Worker. Verifikasi dari Agent saja juga layak dipertimbangkan. Firewall dapat memblokir jalur pengguna.

## Feature design

**Data model sketch** dan **State transitions**

Reserved → Bound → Probing → Ready → Draining → Stopped → Free. Konflik atau hilang ACK menahan lease. Endpoint melekat pada satu assignment.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Inventory dan Result | Lokal atau integrasi | IP, port, assignment_id, probe | status lokal, bukti bind, hitungan sukses | Hanya probe lokal dan Gateway boleh masuk. Tolak host network, port wildcard dan akses Worker lain tanpa kebijakan. | Bentrok dilaporkan tanpa menghentikan pemilik lama. Manager menahan lease sampai terbukti aman, lalu memesan alamat baru. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Inventory dan Result | status lokal, bukti bind, hitungan sukses | Inspect dan uji HTTP Agent, lalu probe independen dari Gateway yang diizinkan |
| Verifikasi | urutan pemulihan endpoint dan panduan diagnosis | Bukti B01, B02, B03, B04 dan bukti lokal terkait T02, T08. Saat penerimaan, catat candidate_id, kasus, putaran, inventaris sebelum dan sesudah serta hasil klien tersanitasi. |

**Key invariants** · Port privat tidak dapat diakses dari jaringan luar. Lease karantina tidak dipakai ulang walau proses sudah mati.

**Security model** · Hanya probe lokal dan Gateway boleh masuk. Tolak host network, port wildcard dan akses Worker lain tanpa kebijakan.

**Failure modes** · Bentrok dilaporkan tanpa menghentikan pemilik lama. Manager menahan lease sampai terbukti aman, lalu memesan alamat baru.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan status lokal, bukti bind, hitungan sukses sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Gunakan nomor port yang sama pada dua alamat privat berbeda. Bandingkan dua lease, dua inspect dan identitas slot saat probe lokal serta probe Gateway lulus.
- AC-2 · Reboot Worker, cek dari Gateway dan jaringan lain lalu paksa konflik port tanpa mengubah pemilik. Uji ulang ketika port karantina menjadi satu-satunya pilihan.
- AC-3 · T02 dan T08 · Hilangkan sumber berkas saat reboot, pertahankan slot kedua sehat dan periksa trafik. Sesudah berkas pulih, tahan koneksi probe Gateway meski lokal sudah Ready. Slot pertama baru boleh dipilih setelah ketiga probe baru dari Gateway juga berhasil.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-agent/0002-endpoint-privat.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0019, SCP-0021 | Hubungkan reservasi ke pemeriksaan lokal | alamat milik Worker terverifikasi | AC-1 | 1 |
| B02 | B01 | Buktikan pemetaan dua slot | dua hasil inspect privat | AC-1 | 2 |
| B03 | B02 | Perbarui status probe dan inventaris | ambang kesiapan terukur | AC-1 | 2 |
| B04 | B03 | Uji reboot, konflik dan karantina | matriks akses jaringan | AC-2 | 1 |
| B05 | B04 | Verifikasi pemulihan berkas, bind dan kedua jalur probe | urutan pemulihan endpoint dan panduan diagnosis | AC-3 | 1 |

## Consequences

**Positive** · Port benar secara lokal dan dari jaringan Gateway.

**Negative / tradeoffs** · Probe kedua memperpanjang pemanasan.

**Neutral** · Runtime menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan prosedur pemulihan endpoint dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 07, 13, 15, 17, NET-04, NET-05, KIR-01, SEC-02, SEC-03 dan [SCP-0022](../../scope/mandor-agent/scope.md#scp-0022).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
