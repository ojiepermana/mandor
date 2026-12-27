# 0001. Memilih instalasi dan memeriksa Worker lewat terminal

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Membawa identitas operator ke server yang dipilih secara eksplisit. Pertukaran CLI sekali pakai melalui HTTPS menjadi pendekatan yang diusulkan. Terminal dapat berada di host lain dari browser.

[SCP-0012](../../scope/mandor-cli/scope.md#scp-0012) · M1 · P0 · mandor-cli · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 04, CLI-01, CLI-02, CLI-03, CLI-05, CLI-06  
Prasyarat teknis · [SCP-0011](../mandor-manager/0001-akses-dan-audit/index.md).  
Area sasaran · `crates/mandor-cli/`, `crates/mandor-client/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim CLI menangani bagian ini di `mandor-cli`. Membawa identitas operator ke server yang dipilih secara eksplisit.

Target M1 memerlukan bukti pada batas komponen ini. Login dan logout mengubah akses, daftar terfilter dan diagnostik tidak masuk keluaran data.

## Requirements

**User stories**

Sebagai pengguna terminal, saya ingin memilih instalasi dan memeriksa Worker lewat terminal. Tujuan saya adalah membawa identitas operator ke server yang dipilih secara eksplisit.

**Acceptance criteria**

- **AC-1**: Browser menyetujui terminal yang benar dan daftar node cocok dengan server terpilih. Logout menutup akses.
- **AC-2**: Kode kedaluwarsa atau bukti salah tidak membuka sesi. stdout JSON dapat diurai terpisah dari stderr.
- **AC-3**: Login dan logout mengubah akses, daftar terfilter dan diagnostik tidak masuk keluaran data.

## Options considered

### Option 1: Pertukaran CLI sekali pakai melalui HTTPS

**Pros**: Terminal dapat berada di host lain dari browser. (basis: PRD 04, CLI-01, CLI-02, CLI-03)

**Cons**: Manager memelihara permintaan login singkat.

### Option 2: Pengembalian lewat loopback

**Pros**: Mengurangi polling. (basis: perbandingan terhadap PRD 04)

**Cons**: Memerlukan browser pada host terminal.

## Decision

**Chosen option**: Option 1, Pertukaran CLI sekali pakai melalui HTTPS. (basis: PRD 04, CLI-01, CLI-02, CLI-03)

mandor login --server URL membuka halaman Manager. POST /api/v1/cli/logins mengikat permintaan pada tantangan klien acak, server dan tenggat lima menit. Browser menampilkan kode pembanding serta server dan meminta persetujuan sesudah OIDC. CLI menunggu melalui POST /cli/logins/{id}/exchange dengan bukti klien, lalu menyimpan sesi di penyimpanan kredensial OS. Logout mencabut sesi di Manager. context list dan context use menampilkan server serta environment. status, worker list dan worker inspect memakai Manager bahkan dari Worker. Bantuan dan version tanpa jaringan. node token create memakai jalur admin SCP-0013, diuji awal terhadap kontrak.

## Rationale

Terminal dapat berada di host lain dari browser. Pilihan ini penting pada M1 karena membawa identitas operator ke server yang dipilih secara eksplisit. Pengembalian lewat loopback juga layak dipertimbangkan. Memerlukan browser pada host terminal.

## Feature design

| Exit code | Arti |
| --- | --- |
| `0` | Operasi baca selesai, job diterima, atau deployment sukses jika memakai `--wait`. |
| `1` | Error internal yang belum diklasifikasikan. |
| `2` | Argumen, manifest atau konfigurasi tidak valid. |
| `3` | Autentikasi, izin atau persetujuan wajib belum terpenuhi. |
| `4` | Identitas target, versi, preview atau kapasitas bermasalah sebelum eksekusi. |
| `5` | Manager tidak terjangkau, timeout atau hasil akhir belum diketahui. |
| `6` | Deployment gagal, dibatalkan atau dipulihkan melalui rollback otomatis. |

**Data model sketch** dan **State transitions**

Konteks lokal menyimpan nama unik, URL dan referensi sesi. Permintaan pending → disetujui → ditukar sekali atau kedaluwarsa.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/nodes | GET | cursor, sesi CLI | node_id, versi, heartbeat, kapasitas | Gunakan sesi sesuai lingkup, tanpa token dalam argumen, log atau histori. Tolak penyimpanan sesi bila penyimpan OS tidak tersedia. | 401 memerlukan login baru, 403 keluar 3, server tidak terjangkau keluar 5. Jangan pindah context secara tanpa pemberitahuan. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /api/v1/nodes | node_id, versi, heartbeat, kapasitas | Inventaris Manager dan waktu penerimaan terakhir, bukan jam terminal |
| Verifikasi | referensi CLI awal | Bukti B01, B02, B03, B04 dan bukti lokal terkait T21, T24 |

**Key invariants** · Kode kedaluwarsa atau bukti salah tidak membuka sesi. stdout JSON dapat diurai terpisah dari stderr.

**Security model** · Gunakan sesi sesuai lingkup, tanpa token dalam argumen, log atau histori. Tolak penyimpanan sesi bila penyimpan OS tidak tersedia.

**Failure modes** · 401 memerlukan login baru, 403 keluar 3, server tidak terjangkau keluar 5. Jangan pindah context secara tanpa pemberitahuan.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan node_id, versi, heartbeat, kapasitas sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Tetapkan metadata bantuan dan mode lokal. Periksa version dan help tanpa jaringan.
- AC-2 · Coba tukar dua kali, ubah context dan pastikan status tidak membaca instalasi lama.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T21, T24. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-cli/0001-konteks-dan-node.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0011 | Tetapkan metadata bantuan dan mode lokal | version dan help tanpa jaringan | AC-1 | 1 |
| B02 | B01 | Hubungkan permintaan login dan penyimpan OS | sesi CLI dapat dicabut | AC-1 | 2 |
| B03 | B02 | Baca daftar dan detail node | klien berhalaman dengan context eksplisit | AC-1 | 2 |
| B04 | B03 | Uji penolakan serta pemisahan output | transkrip JSON dan exit code | AC-2 | 1 |
| B05 | B04 | Terbitkan petunjuk login dan diagnosis | referensi CLI awal | AC-3 | 1 |

## Consequences

**Positive** · Terminal dapat berada di host lain dari browser.

**Negative / tradeoffs** · Manager memelihara permintaan login singkat.

**Neutral** · CLI menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan referensi CLI awal dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 04, CLI-01, CLI-02, CLI-03, CLI-05, CLI-06 dan [SCP-0012](../../scope/mandor-cli/scope.md#scp-0012).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [RFC 8252 untuk aplikasi native](https://www.rfc-editor.org/info/rfc8252/). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
