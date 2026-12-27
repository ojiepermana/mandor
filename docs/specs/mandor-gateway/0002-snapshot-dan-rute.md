# 0002. Mengaktifkan rute privat dan publik secara atomik

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menjaga permintaan tetap pada konfigurasi sah saat versi berganti. Snapshot penuh dengan aktivasi atomik menjadi pendekatan yang diusulkan. Satu request selalu memegang versi yang konsisten.

[SCP-0023](../../scope/mandor-gateway/scope.md#scp-0023) · M2 · P0 · mandor-gateway · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 13, 14, 15, NET-06, GW-01, GW-02, GW-03  
Prasyarat teknis · [SCP-0018](../mandor-manager/0003-draft-dan-preview.md).  
Area sasaran · `crates/mandor-gateway/`, `crates/mandor-manager/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Jaringan menangani bagian ini di `mandor-gateway`. Menjaga permintaan tetap pada konfigurasi sah saat versi berganti.

Target M2 memerlukan bukti pada batas komponen ini. Snapshot rusak ditolak, host privat di listener publik memberi 404 dan tujuan tidak sehat tidak dipilih.

## Requirements

**User stories**

Sebagai operator, saya ingin mengaktifkan rute privat dan publik secara atomik. Tujuan saya adalah menjaga permintaan tetap pada konfigurasi sah saat versi berganti.

**Acceptance criteria**

- **AC-1**: Rute /api tidak menangkap /apix. Host privat di listener publik menghasilkan 404 dan tujuan siap dipilih merata.
- **AC-2**: Tujuan asing, duplikasi, versi lebih rendah dan checksum salah ditolak tanpa mengganti versi aktif.
- **AC-3**: Snapshot rusak ditolak, host privat di listener publik memberi 404 dan tujuan tidak sehat tidak dipilih.

## Options considered

### Option 1: Snapshot penuh dengan aktivasi atomik

**Pros**: Satu request selalu memegang versi yang konsisten. (basis: PRD 13, 14, 15, NET-06)

**Cons**: Penerbit mengirim seluruh tabel saat perubahan.

### Option 2: Delta konfigurasi

**Pros**: Menghemat bandwidth. (basis: perbandingan terhadap PRD 13)

**Cons**: Urutan hilang dapat menyisakan tujuan usang.

## Decision

**Chosen option**: Option 1, Snapshot penuh dengan aktivasi atomik. (basis: PRD 13, 14, 15, NET-06)

Manager menyusun snapshot berisi gateway_group, epoch, version, checksum, route_id, listener, endpoint dari inventaris environment, timeout dan referensi sertifikat. Bekukan anggota wajib. Gateway memvalidasi seluruh isi, menyimpan kandidat, mengganti referensi memori dan mencatat aktivasi tahan gagal sebelum Applied. Rejected mempertahankan konfigurasi sah. Pingora ProxyHttp memeriksa listener, host persis dan prefix terpanjang pada batas segmen dalam request_filter. upstream_peer memilih round robin dari Ready yang lulus probe. Timeout koneksi 3 detik, idle baca 30 detik. Tanpa retry. Buat request ID, susun ulang Forwarded hanya dari sumber tepercaya dan hapus header hop by hop.

## Rationale

Satu request selalu memegang versi yang konsisten. Pilihan ini penting pada M2 karena menjaga permintaan tetap pada konfigurasi sah saat versi berganti. Delta konfigurasi juga layak dipertimbangkan. Urutan hilang dapat menyisakan tujuan usang.

## Feature design

**Aktivasi bersama.** Kandidat snapshot dan material sertifikat boleh tiba dalam urutan apa pun. Validasi keduanya dan simpan referensi pasangan yang cocok dengan penanda aktivasi tahan gagal SCP-0002 sebelum mengirim Applied. Saat restart, pulihkan hanya pasangan aktif yang sah. Jika salah satu belum tersedia, tahan kandidat, laporkan penyebab sebelum tenggat ACK dan pertahankan pasangan sah lama. Uji kedua urutan dan restart di antaranya.

### Versi aktif sesudah koneksi putus

Manager menyimpan identitas grup, epoch, versi, checksum, anggota wajib dan referensi sertifikat bersama outbox sebelum mengirim. Saat sinkronisasi, Gateway melaporkan pasangan aktif dari catatan aktivasi tahan gagal. Nomor tertinggi yang baru diterima belum membuktikan aktivasi. Tolak snapshot lebih rendah yang tiba setelah kompensasi. Tanpa bukti cocok, pertahankan karantina [SCP-0029](../mandor-manager/0006-pemulihan-rilis.md).

**Data model sketch** dan **State transitions**

routes unik per listener, host kanonik dan prefix. snapshots unik per grup, epoch dan versi. gateway_acks menyertakan identitas Gateway, checksum, endpoint sehat dan sertifikat aktif.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| RouteSnapshot dan Applied | Lokal atau integrasi | grup, epoch, versi, checksum | versi aktif, upstream sehat, status atau NACK | mTLS per Gateway. Pisahkan tabel publik dan privat, zona DNS internal oleh operator. Log hanya route_id, request_id, status dan latency. | Host ambigu 400, alamat tidak dikenal 404, tanpa upstream sehat 503 dengan request ID, kegagalan upstream 502 atau timeout 504. Tanpa snapshot sah jangan buka trafik. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| RouteSnapshot dan Applied | versi aktif, upstream sehat, status atau NACK | Manager menaikkan versi per grup dan epoch, checksum atas isi kanonik. Gateway membaca versi aktif serta hasil probe lokal. |
| Verifikasi | matriks respons proxy | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T09 |

**Key invariants** · Tujuan asing, duplikasi, versi lebih rendah dan checksum salah ditolak tanpa mengganti versi aktif.

**Security model** · mTLS per Gateway. Pisahkan tabel publik dan privat, zona DNS internal oleh operator. Log hanya route_id, request_id, status dan latency.

**Failure modes** · Host ambigu 400, alamat tidak dikenal 404, tanpa upstream sehat 503 dengan request ID, kegagalan upstream 502 atau timeout 504. Tanpa snapshot sah jangan buka trafik.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan versi aktif, upstream sehat, status atau NACK sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Migrasikan rute, snapshot dan ACK. Periksa tujuan kanonik unik.
- AC-2 · Kirim snapshot buruk saat permintaan berlangsung lalu hidupkan ulang proses dan baca versi terkonfirmasi.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T09. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-gateway/0002-snapshot-dan-rute.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0018 | Migrasikan rute, snapshot dan ACK | tujuan kanonik unik | AC-1 | 1 |
| B02 | B01 | Terbitkan kandidat dari inventaris | snapshot dengan anggota tetap | AC-1 | 2 |
| B03 | B02 | Validasi dan aktifkan di Gateway | Applied untuk versi aktual | AC-1 | 2 |
| B04 | B03 | Hubungkan filter dan pemilih sehat | respons host dan prefix benar | AC-1 | 2 |
| B05 | B04 | Uji NACK serta pemulihan terakhir | konfigurasi lama tetap sah | AC-2 | 2 |
| B06 | B05 | Tinjau audit jaringan dan dokumentasikan | matriks respons proxy | AC-3 | 1 |

## Consequences

**Positive** · Satu request selalu memegang versi yang konsisten.

**Negative / tradeoffs** · Penerbit mengirim seluruh tabel saat perubahan.

**Neutral** · Jaringan menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan matriks respons proxy dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 13, 14, 15, NET-06, GW-01, GW-02, GW-03 dan [SCP-0023](../../scope/mandor-gateway/scope.md#scp-0023).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [Dokumentasi Pingora](https://docs.rs/pingora/latest/pingora/). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
