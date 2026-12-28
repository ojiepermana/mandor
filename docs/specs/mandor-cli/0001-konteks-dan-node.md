# 0001. Memilih instalasi dan memeriksa Worker lewat terminal

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Membawa identitas operator ke server yang dipilih secara eksplisit. Pertukaran CLI sekali pakai melalui HTTPS menjadi pendekatan yang diusulkan. Terminal dapat berada di host lain dari browser.

[SCP-0012](../../scope/mandor-cli/scope.md#scp-0012) · M1 · P0 · mandor-cli · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 04, CLI-01, CLI-02, CLI-03, CLI-05, CLI-06, DX-02<br>
Prasyarat teknis · [SCP-0011](../mandor-manager/0001-akses-dan-audit/index.md).<br>
Area sasaran · `crates/mandor-cli/`, `crates/mandor-client/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim CLI menangani bagian ini di `mandor-cli`. Membawa identitas operator ke server yang dipilih secara eksplisit.

Target M1 memerlukan bukti pada batas komponen ini. Login dan logout membatasi akses ke instalasi terpilih. Doctor berjalan lokal tanpa Manager, sedangkan --online memeriksa izin dan hasil JSON tetap dapat diurai.

## Requirements

**User stories**

Sebagai operator, saya ingin memeriksa kesiapan host sebelum login, lalu mengonfirmasi apa yang dapat diperiksa dari instalasi terpilih.

**Acceptance criteria**

- **AC-1**: Browser menyetujui terminal yang benar dan daftar node cocok dengan server terpilih. Logout menutup akses.
- **AC-2**: Kode kedaluwarsa atau bukti salah tidak membuka sesi. stdout JSON dapat diurai terpisah dari stderr.
- **AC-3**: Login dan logout membatasi akses ke instalasi terpilih. Doctor berjalan lokal tanpa Manager, sedangkan --online memeriksa izin dan hasil JSON tetap dapat diurai.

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

### Diagnosis instalasi

`mandor doctor` menggunakan pemeriksaan lokal hanya baca [SCP-0010](../mandor/0001-instalasi-lokal.md) dengan izin pemanggil. Tampilkan per prasyarat apa yang diperiksa, hasil, alasan dan tindakan berikutnya. Bedakan kegagalan lokal dari pemeriksaan jauh yang belum diminta. Perintah lokal dapat selesai tanpa sesi, DNS atau Manager.

`mandor doctor --online` menambahkan pembacaan status Manager dan node melalui API berizin dalam context terpilih. Jangan mengubah konfigurasi, membuka socket Kiri, mendaftar node atau mencoba instalasi alternatif. Periksa keluaran `--output json` sebagai satu objek tersanitasi. Pertahankan hasil lokal ketika pemeriksaan daring gagal. Ikuti CLI-05 untuk keberhasilan, konfigurasi tidak valid, izin kurang dan tujuan tidak terjangkau. T30 merekam hambatan awal, waktu, bantuan dan jumlah intervensi menurut §01. Pada M1 uji hingga pemeriksaan node. Selesaikan pengukuran HTTPS saat jalur rilis tersedia.

**Data model sketch** dan **State transitions**

Konteks lokal menyimpan nama unik, URL dan referensi sesi. Permintaan pending → disetujui → ditukar sekali atau kedaluwarsa.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| mandor doctor | Lokal, GET hanya dengan --online | peran lokal, context jika daring | hasil per prasyarat dan langkah lanjut | Izin lokal serta sesi Manager saat daring | CLI-05, tampilkan pemeriksaan yang belum dilakukan. |
| /api/v1/nodes | GET | cursor, sesi CLI | node_id, versi, heartbeat, kapasitas | Gunakan sesi sesuai lingkup, tanpa token dalam argumen, log atau histori. Tolak penyimpanan sesi bila penyimpan OS tidak tersedia. | 401 memerlukan login baru, 403 keluar 3, server tidak terjangkau keluar 5. Jangan pindah context secara tanpa pemberitahuan. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| mandor doctor | status, alasan dan saran | Pemeriksaan lokal SCP-0010 dan, hanya saat --online, API baca Manager |
| GET /api/v1/nodes | node_id, versi, heartbeat, kapasitas | Inventaris Manager dan waktu penerimaan terakhir, bukan jam terminal |
| Verifikasi | referensi login dan diagnosis tanpa mutasi | Bukti B01–B05 untuk T21, T24, T30. Saat penerimaan, sertakan candidate_id, kasus, putaran dan hasil klien serta inventaris sebelum dan sesudah yang telah disaring. |

**Key invariants** · Kode kedaluwarsa atau bukti salah tidak membuka sesi. stdout JSON dapat diurai terpisah dari stderr.

**Security model** · Gunakan sesi sesuai lingkup, tanpa token dalam argumen, log atau histori. Tolak penyimpanan sesi bila penyimpan OS tidak tersedia.

**Failure modes** · 401 memerlukan login baru, 403 keluar 3, server tidak terjangkau keluar 5. Jangan pindah context secara tanpa pemberitahuan.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan node_id, versi, heartbeat, kapasitas sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Jalankan version dan help tanpa jaringan. Cocokkan kode browser dengan terminal, pilih server, bandingkan daftar dua Worker dengan Console dan verifikasi pencabutan saat logout.
- AC-2 · Tukar kode yang sudah terpakai dan yang kedaluwarsa. Ubah context dan periksa bahwa JSON tidak memuat data instalasi lama atau diagnostik.
- AC-3 · T21, T24, T30 · Jalankan doctor di VM uji tanpa Manager, lalu ulangi dengan --online sebelum dan sesudah login serta sesudah logout. Cocokkan perbedaan hasil, izin, kode keluar, stdout dan stderr. Buktikan tidak ada mutasi atau nilai rahasia pada hasil.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-cli/0001-konteks-dan-node.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0011 | Definisikan mode lokal dan hubungkan mandor doctor | bantuan serta pemeriksaan lokal tanpa jaringan | AC-1 | 2 |
| B02 | B01 | Hubungkan permintaan login dan penyimpan OS | sesi CLI dapat dicabut | AC-1 | 2 |
| B03 | B02 | Baca node per halaman dan tambahkan doctor --online | hasil sesuai context dan izin | AC-1 | 3 |
| B04 | B03 | Uji pencabutan, mode lokal, JSON dan kode keluar | transkrip CLI dengan penolakan tersanitasi | AC-2 | 1 |
| B05 | B04 | Uji panduan pemeriksaan pada VM bersih | referensi login dan diagnosis tanpa mutasi | AC-3 | 1 |

## Consequences

**Positive** · Terminal dapat berada di host lain dari browser.

**Negative / tradeoffs** · Manager memelihara permintaan login singkat.

**Neutral** · CLI menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan referensi login dan diagnosis tanpa mutasi dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 04, CLI-01, CLI-02, CLI-03, CLI-05, CLI-06, DX-02 dan [SCP-0012](../../scope/mandor-cli/scope.md#scp-0012).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [RFC 8252 untuk aplikasi native](https://www.rfc-editor.org/info/rfc8252/). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
