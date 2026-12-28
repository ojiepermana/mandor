# 0004. Melayani koneksi panjang melalui dua Gateway

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Memastikan seluruh jalur trafik berpindah bersama atau berhenti dengan aman. Keanggotaan wajib dibekukan per snapshot menjadi pendekatan yang diusulkan. Ketiadaan ACK tidak dapat disembunyikan dengan mengubah daftar anggota.

[SCP-0044](../../scope/mandor-gateway/scope.md#scp-0044) · M4 · P1 · mandor-gateway · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 05, 13, 14, 15, 25, NET-03, NET-05, GW-01, GW-02, GW-04, OBS-04<br>
Prasyarat teknis · [SCP-0041](../_root/0007-pilot-internal/index.md).<br>
Area sasaran · `crates/mandor-gateway/`, `crates/mandor-manager/`.

Tambahan produksi sesudah pilot. Semua syarat P0 tetap berlaku.

## Context

Tim Jaringan menangani bagian ini di `mandor-gateway`. Memastikan seluruh jalur trafik berpindah bersama atau berhenti dengan aman.

Target M4 memerlukan bukti pada batas komponen ini. Hilang satu ACK menahan drain dan port lama. Setelah konvergen, klien SSE dan WebSocket dapat tersambung kembali dan penghitung dua Gateway tetap sesuai hasil klien.

## Requirements

**User stories**

Sebagai operator, saya ingin melayani koneksi panjang melalui dua Gateway. Tujuan saya adalah memastikan seluruh jalur trafik berpindah bersama atau berhenti dengan aman.

**Acceptance criteria**

- **AC-1**: Dua Gateway melayani rute sama dan klien SSE atau WebSocket dapat terhubung lagi setelah drain.
- **AC-2**: Gateway terputus tidak mengizinkan reuse port. Anggota baru yang tertinggal tidak menerima trafik.
- **AC-3**: Hilang satu ACK menahan drain dan port lama. Setelah konvergen, klien SSE dan WebSocket dapat tersambung kembali dan penghitung dua Gateway tetap sesuai hasil klien.

## Options considered

### Option 1: Keanggotaan wajib dibekukan per snapshot

**Pros**: Ketiadaan ACK tidak dapat disembunyikan dengan mengubah daftar anggota. (basis: PRD 05, 13, 14, 15)

**Cons**: Satu anggota terlambat dapat menahan drain.

### Option 2: Keanggotaan mengikuti heartbeat saat ini

**Pros**: Cepat menyusut saat node mati. (basis: perbandingan terhadap PRD 05)

**Cons**: Node terputus masih bisa menerima trafik dari LB.

## Decision

**Chosen option**: Option 1, Keanggotaan wajib dibekukan per snapshot. (basis: PRD 05, 13, 14, 15)

Dua Gateway di belakang LB operator dengan probe kesiapan. Gateway baru tetap di luar LB hingga sinkronisasi, ACK snapshot terkini, sertifikat sah dan upstream sehat. Bekukan anggota wajib saat publikasi. Kegagalan atau diam setelah 15 detik memicu snapshot pemulihan lebih tinggi dan port Quarantined. Pengecualian membutuhkan bukti dikeluarkan dari jalur trafik, verifikasi jaringan, alasan serta audit sebelum menerbitkan snapshot baru. Uji LB sendiri sebagai titik kegagalan. SSE dan WebSocket aplikasi memakai profil koneksi panjang dengan heartbeat aplikasi sebelum timeout idle. Tanpa retry default. Opsi satu retry GET atau HEAD hanya sebelum respons, tidak untuk upgrade atau operasi tulis.

## Rationale

Ketiadaan ACK tidak dapat disembunyikan dengan mengubah daftar anggota. Pilihan ini penting pada M4 karena memastikan seluruh jalur trafik berpindah bersama atau berhenti dengan aman. Keanggotaan mengikuti heartbeat saat ini juga layak dipertimbangkan. Node terputus masih bisa menerima trafik dari LB.

## Feature design

### ACK yang terputus setelah aktivasi

Ulangi T17 dengan satu Gateway yang berhasil memasang pasangan rute dan sertifikat lalu kehilangan ACK. Pertahankan kedua slot. Saat pembatalan, terapkan [SCP-0029](../mandor-manager/0006-pemulihan-rilis.md) dan tunggu versi kompensasi yang lebih tinggi pada seluruh anggota wajib atau bukti isolasi. Gateway yang kembali harus sinkron penuh sebelum masuk LB.

### Penggabungan bukti dua Gateway

Gunakan aturan [SCP-0023](0002-snapshot-dan-rute.md) pada masing-masing Gateway. Manager menggabungkan laporan unik untuk jendela UTC yang sama. Pertahankan kontribusi teramati sebelum isolasi selama masih di dalam jendela. Tandai interval yang kehilangan laporan, tampilkan cakupan per Gateway dan jangan menyimpulkan nol ketika data hilang. Pisahkan jumlah koneksi aktif dan putus paksa dari respons aplikasi. Uji lima layanan yang dirilis bersamaan pada profil NFR. Kompensasi satu rute tidak boleh membatalkan empat perubahan lainnya.

**Data model sketch** dan **State transitions**

Anggota di luar LB → sinkron → siap → aktif atau terisolasi. Rekam bukti isolasi dengan anggota, epoch, waktu dan aktor.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Probe kesiapan LB dan Applied | Lokal atau integrasi | group, gateway_id, epoch, version, checksum | kesiapan per Gateway, koneksi tersisa, paksa tutup | Hanya operator infrastruktur dapat mengesahkan isolasi. Gateway lama wajib resync penuh sebelum masuk kembali. | ACK kurang menghentikan pelepasan. Setelah konvergen, drain sampai 60 detik dan catat jumlah koneksi paksa serta hasil reconnect. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Probe kesiapan LB dan Applied | kesiapan per Gateway, koneksi tersisa, paksa tutup | Sertifikat dan snapshot yang aktif, penghitung koneksi per endpoint, bukti LB dari operator |
| Verifikasi | jejak pemulihan klien dan cakupan laporan | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T17, T20. Saat penerimaan, catat candidate_id, kasus, putaran, inventaris sebelum dan sesudah serta hasil klien tersanitasi. |

**Key invariants** · Gateway terputus tidak mengizinkan reuse port. Anggota baru yang tertinggal tidak menerima trafik.

**Security model** · Hanya operator infrastruktur dapat mengesahkan isolasi. Gateway lama wajib resync penuh sebelum masuk kembali.

**Failure modes** · ACK kurang menghentikan pelepasan. Setelah konvergen, drain sampai 60 detik dan catat jumlah koneksi paksa serta hasil reconnect.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan kesiapan per Gateway, koneksi tersisa, paksa tutup sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Uji dua jalur LB, satu koneksi SSE dan satu WebSocket per Gateway. Catat versi aktif, reconnect dan waktu penutupan.
- AC-2 · Tahan satu ACK dan koneksi lebih dari 60 detik. Pastikan port tetap tertahan. Ulangi dengan bukti isolasi dan uji bahwa anggota yang tertinggal tetap di luar LB.
- AC-3 · T17 dan T20 · Setelah konvergensi, uji penutupan paksa dan reconnect. Hilangkan satu laporan trafik, ulangi laporan Gateway lain lalu sinkronkan ulang. Cocokkan status usang dan hitungan akhir dengan klien. Ulangi kompensasi satu layanan dari lima saat kedua Gateway aktif.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-gateway/0004-dua-gateway.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0041 | Migrasikan bukti anggota dan isolasi | daftar wajib per snapshot | AC-1 | 1 |
| B02 | B01 | Hubungkan dua Gateway dan LB | kesiapan tervalidasi sebelum masuk | AC-1 | 2 |
| B03 | B02 | Bekukan drain dan pulihkan snapshot | port tertahan hingga aman | AC-1 | 2 |
| B04 | B03 | Dukung aliran panjang dan reconnect | klien SSE dan WebSocket pulih | AC-1 | 2 |
| B05 | B04 | Uji kehilangan ACK, replay laporan dan rilis bersamaan | putus paksa, rute terjaga dan hitungan dua Gateway | AC-2 | 3 |
| B06 | B05 | Periksa koneksi ulang dan prosedur masuk ke LB | jejak pemulihan klien dan cakupan laporan | AC-3 | 1 |

## Consequences

**Positive** · Ketiadaan ACK tidak dapat disembunyikan dengan mengubah daftar anggota.

**Negative / tradeoffs** · Satu anggota terlambat dapat menahan drain.

**Neutral** · Jaringan menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan kembali ke kelompok dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 05, 13, 14, 15, 25, NET-03, NET-05, GW-01, GW-02, GW-04, OBS-04 dan [SCP-0044](../../scope/mandor-gateway/scope.md#scp-0044).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [Dokumentasi Pingora](https://docs.rs/pingora/latest/pingora/). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
