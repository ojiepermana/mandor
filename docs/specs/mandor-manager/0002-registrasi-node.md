# 0002. Mendaftarkan dua Worker dengan identitas terpisah

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mengikat peran dan kemampuan tiap host pada satu sesi sah. Token sekali pakai dan sertifikat per identitas menjadi pendekatan yang diusulkan. Peran node dapat dicabut tanpa mengganggu host lain.

[SCP-0013](../../scope/mandor-manager/scope.md#scp-0013) · M1 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 01, 05, 06, 22, NODE-02, NODE-03, NET-01, RPC-01, RPC-02, DX-02<br>
Prasyarat teknis · [SCP-0012](../mandor-cli/0001-konteks-dan-node.md).<br>
Area sasaran · `crates/mandor-manager/`, `crates/mandor-agent/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Backend menangani bagian ini di `mandor-manager`. Mengikat peran dan kemampuan tiap host pada satu sesi sah.

Target M1 memerlukan bukti pada batas komponen ini. Setelah respons join hilang, Worker yang sah mendapat kembali sertifikat yang sama. Pencabutan mengakhiri sesi dan menolak koneksi ulang.

## Requirements

**User stories**

Sebagai operator, saya ingin mendaftarkan dua Worker dengan identitas terpisah. Tujuan saya adalah mengikat peran dan kemampuan tiap host pada satu sesi sah.

**Acceptance criteria**

- **AC-1**: Dua Worker memiliki identitas berbeda dan masing-masing satu sesi aktif. Reboot mempertahankan node_id. Nilai token tidak tampil dalam daftar proses.
- **AC-2**: Dua CSR dengan token sama menghasilkan satu sertifikat. Token lewat TTL, CA salah dan peran keliru ditolak.
- **AC-3**: Setelah respons join hilang, Worker yang sah mendapat kembali sertifikat yang sama. Pencabutan mengakhiri sesi dan menolak koneksi ulang.

## Options considered

### Option 1: Token sekali pakai dan sertifikat per identitas

**Pros**: Peran node dapat dicabut tanpa mengganggu host lain. (basis: PRD 05, 06, 22, NODE-02)

**Cons**: Rotasi memerlukan waktu host yang akurat.

### Option 2: Persetujuan CSR manual per mesin

**Pros**: Operator memeriksa setiap identitas secara langsung. (basis: perbandingan terhadap PRD 05)

**Cons**: Pendaftaran dan rotasi lebih lambat.

## Decision

**Chosen option**: Option 1, Token sekali pakai dan sertifikat per identitas. (basis: PRD 05, 06, 22, NODE-02)

Admin mengikat nama, peran worker atau gateway, label lokasi dan batas alamat privat pada token berumur 10 menit. Build baru P1. Simpan hash saja dan tampilkan nilai sekali di kanal terlindung. worker join dan gateway join membaca --token-stdin dan --ca-file, memeriksa Manager, membuat kunci lokal dan mengirim CSR beserta inventaris. Konsumsi atomik saat penerbitan. Tulis konfigurasi hanya setelah berhasil dan hapus berkas token sementara. Preflight memeriksa runtime, disk, jam, DNS dan jaringan sesuai peran. Rotasi sebelum tersisa 8 jam dari masa 24 jam. Pada T30, cocokkan kegagalan preflight dengan `mandor doctor` lokal dan pemeriksaan `--online` berizin. Inspeksi tidak boleh mengonsumsi token atau menerbitkan identitas. Tolak identitas berbeda sampai revoke atau pemulihan admin.

## Rationale

Peran node dapat dicabut tanpa mengganggu host lain. Pilihan ini penting pada M1 karena mengikat peran dan kemampuan tiap host pada satu sesi sah. Persetujuan CSR manual per mesin juga layak dipertimbangkan. Pendaftaran dan rotasi lebih lambat.

## Feature design

| Status | Perilaku |
| --- | --- |
| Ready | Menerima tugas sesuai peran, kemampuan dan kapasitas. |
| Cordoned | Tetap melayani tugas lama. Tidak mendapat placement baru. |
| Draining | Pindahkan tugas secara bertahap. Hentikan bila kapasitas pengganti tidak cukup. |
| Quarantined | Hentikan tugas baru dan isolasi trafik sesuai otorisasi. Tampilkan penyebab. |
| Revoked | Putus stream, tolak reconnect, tarik rute dan tandai data lokal untuk pembersihan operator. |

**Respons join hilang.** Agent menyimpan kunci lokal terlindung dan ID permintaan sebelum mengirim CSR. Manager menyimpan sertifikat terbit bersama identitas permintaan serta sidik kunci dalam transaksi konsumsi. Pengambilan ulang wajib membuktikan kepemilikan kunci atas tantangan baru via kanal tepercaya dan identitas belum dicabut atau habis. Kembalikan salinan yang sama tanpa penerbitan baru. Uji gangguan setelah commit dan tolak host kedua.

**Data model sketch** dan **State transitions**

node_tokens memiliki role, name, expires_at dan consumed_at opsional. Pending → Ready, Cordoned, Draining, Quarantined atau Revoked. Status kompatibilitas terpisah. Satu node_sessions aktif.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/node-tokens | POST | role, name, label, CIDR | token sekali, waktu habis, node_id saat join | Admin platform menerbitkan atau mencabut. mTLS memverifikasi CA dan peran. Registrasi tidak membutuhkan SSH. | Token bekas atau salah peran ditolak dan diaudit. Sertifikat habis memerlukan pemulihan. Revoke memutus stream, menarik rute dan mencatat pembersihan lokal. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/node-tokens | token sekali, waktu habis, node_id saat join | Token dari Manager, expiry dari UTC Manager, ID dari nodes dan identitas CSR yang disahkan |
| Verifikasi | satu penerbitan dan bukti sesi ditutup | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T01, T21, T30 |

**Key invariants** · Dua CSR dengan token sama menghasilkan satu sertifikat. Token lewat TTL, CA salah dan peran keliru ditolak.

**Security model** · Admin platform menerbitkan atau mencabut. mTLS memverifikasi CA dan peran. Registrasi tidak membutuhkan SSH.

**Failure modes** · Token bekas atau salah peran ditolak dan diaudit. Sertifikat habis memerlukan pemulihan. Revoke memutus stream, menarik rute dan mencatat pembersihan lokal.

**Observability** · Catat waktu UTC, hasil dan alasan. Catat ID permintaan, waktu habis, node_id dan sidik sertifikat publik sebagai bukti join. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Daftarkan dua Worker, reboot keduanya dan cocokkan node_id serta sesi aktif dengan inventaris. Periksa daftar proses selama join.
- AC-2 · Kirim dua CSR serentak untuk satu token. Hitung penerbitan dan audit penolakan. Ulangi dengan token kedaluwarsa, CA keliru dan peran berbeda.
- AC-3 · T01, T21, T30 · Putus sambungan setelah commit join, ulangi dari host yang sama, lalu cabut identitas. Cocokkan sidik sertifikat sebelum pencabutan dan buktikan sesi lama maupun percobaan sambung ulang sesudahnya tertolak.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0002-registrasi-node.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0012 | Migrasikan token dan sesi node | kendala konsumsi atomik | AC-1 | 1 |
| B02 | B01 | Hubungkan penerbitan dan join pertama | CSR sah menghasilkan identitas permanen | AC-1 | 2 |
| B03 | B02 | Buka sesi dua arah dan preflight | dua Worker dengan inventaris | AC-1 | 2 |
| B04 | B03 | Uji balapan dan TTL | tepat satu pemenang dan denial tercatat | AC-2 | 1 |
| B05 | B04 | Uji rotasi, revoke serta reboot | tidak ada sesi lama aktif | AC-2 | 2 |
| B06 | B05 | Latih pemulihan join, lalu cabut akses | satu penerbitan dan bukti sesi ditutup | AC-3 | 1 |

## Consequences

**Positive** · Peran node dapat dicabut tanpa mengganggu host lain.

**Negative / tradeoffs** · Rotasi memerlukan waktu host yang akurat.

**Neutral** · Backend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan satu penerbitan dan bukti sesi ditutup dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 01, 05, 06, 22, NODE-02, NODE-03, NET-01, RPC-01, RPC-02, DX-02 dan [SCP-0013](../../scope/mandor-manager/scope.md#scp-0013).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [Server tonic](https://docs.rs/tonic/latest/tonic/transport/struct.Server.html) dan [konfigurasi TLS](https://docs.rs/tonic/latest/tonic/transport/server/struct.ServerTlsConfig.html). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
