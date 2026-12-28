# 0002. Mengaktifkan rute privat dan publik secara atomik

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menjaga permintaan tetap pada konfigurasi sah saat versi berganti. Snapshot penuh dengan aktivasi atomik menjadi pendekatan yang diusulkan. Satu request selalu memegang versi yang konsisten.

[SCP-0023](../../scope/mandor-gateway/scope.md#scp-0023) · M2 · P0 · mandor-gateway · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 11, 13, 14, 15, 25, NET-06, GW-01, GW-02, GW-03, GW-04, OBS-04, REL-04, DX-01<br>
Prasyarat teknis · [SCP-0018](../mandor-manager/0003-draft-dan-preview.md).<br>
Area sasaran · `crates/mandor-gateway/`, `crates/mandor-manager/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Jaringan menangani bagian ini di `mandor-gateway`. Menjaga permintaan tetap pada konfigurasi sah saat versi berganti.

Target M2 memerlukan bukti pada batas komponen ini. Gateway menolak snapshot rusak. Saat A dipulihkan, rute baru B bertahan. Jumlah respons per revisi cocok dengan klien meski rute berubah, dan laporan usang dapat dibedakan dari nol.

## Requirements

**User stories**

Sebagai operator, saya ingin mengaktifkan rute privat dan publik secara atomik. Tujuan saya adalah menjaga permintaan tetap pada konfigurasi sah saat versi berganti.

**Acceptance criteria**

- **AC-1**: Rute /api tidak menangkap /apix. Host privat pada listener publik menghasilkan 404. Hanya endpoint siap dipilih merata. Respons yang selesai setelah alih rute tetap dihitung untuk revisi awal.
- **AC-2**: Tujuan asing, duplikasi rute, versi lebih rendah dan checksum salah ditolak. Publikasi serentak dari versi dasar yang sama tidak menghapus perubahan layanan lain.
- **AC-3**: Gateway menolak snapshot rusak. Saat A dipulihkan, rute baru B bertahan. Jumlah respons per revisi cocok dengan klien meski rute berubah, dan laporan usang dapat dibedakan dari nol.

## Options considered

### Option 1: Snapshot penuh dengan aktivasi atomik

**Pros**: Satu request selalu memegang versi yang konsisten. (basis: PRD 13, 14, 15, NET-06)

**Cons**: Penerbit mengirim seluruh tabel saat perubahan.

### Option 2: Delta konfigurasi

**Pros**: Menghemat bandwidth. (basis: perbandingan terhadap PRD 13)

**Cons**: Urutan hilang dapat menyisakan tujuan usang.

## Decision

**Chosen option**: Option 1, Snapshot penuh dengan aktivasi atomik. (basis: PRD 13, 14, 15, NET-06)

Manager menyusun snapshot berisi gateway_group, epoch, version, checksum, route_id, listener, endpoint dari inventaris environment, timeout dan referensi sertifikat. Bekukan anggota wajib. Gateway memvalidasi seluruh isi, menyimpan kandidat, menulis penanda aktivasi persisten, mengganti referensi memori dan memverifikasi versi aktif sebelum Applied. Rejected mempertahankan konfigurasi sah. Pingora ProxyHttp memeriksa listener, host persis dan prefix terpanjang pada batas segmen dalam request_filter. upstream_peer memilih round robin dari Ready yang lulus probe. Timeout koneksi 3 detik, idle baca 30 detik. Tanpa retry. Buat request ID, susun ulang Forwarded hanya dari sumber tepercaya dan hapus header hop by hop.

## Rationale

Satu request selalu memegang versi yang konsisten. Pilihan ini penting pada M2 karena menjaga permintaan tetap pada konfigurasi sah saat versi berganti. Delta konfigurasi juga layak dipertimbangkan. Urutan hilang dapat menyisakan tujuan usang.

## Feature design

### Publikasi dari beberapa layanan

Manager mengurutkan commit per `(gateway_group, epoch)` menurut [SCP-0007](../mandor-store/0001-model-dan-integritas/index.md). Di bawah lock versi grup, periksa versi dasar. Jika sudah berubah, baca ulang snapshot terakhir yang di-commit, terapkan hanya perubahan layanan sasaran dan validasi ulang seluruh hasil. Simpan versi baru, checksum, daftar anggota wajib, perubahan rute, langkah dan outbox dalam satu transaksi. Lepas lock sebelum pengiriman. Keterlambatan ACK A tidak menghalangi commit B.

Misalnya A dan B mulai dari versi 10. Sesudah A menghasilkan 11, B harus membawa perubahan A saat menerbitkan 12. Jika A perlu dipulihkan, susun versi 13 dari 12 dengan mengganti hanya rute A. Pertahankan versi dan sertifikat baru B. Saat ACK A hilang, jangan anggap nomor 12 saja membuktikan keadaan A. Minta bukti aktif sesuai langkah atau terbitkan kompensasi. Pertahankan port A yang meragukan sampai bukti aman lengkap.

### Aktivasi di Gateway

Snapshot dan sertifikat boleh tiba dalam urutan apa pun. Jika salah satu belum tersedia, tahan kandidat, laporkan penyebab sebelum tenggat ACK dan pertahankan pasangan sah lama. Ikuti [SCP-0002](0001-rotasi-dua-domain.md) untuk validasi, penyimpanan pasangan, commit penanda persisten, pertukaran referensi memori dan Applied, dalam urutan itu. Saat restart hanya penanda yang disahkan menentukan pasangan aktif. Ulangi Applied untuk versi identik yang masih aktif. Tolak versi sama dengan checksum berbeda.

### Bukti permintaan yang dijawab

Saat memilih upstream, simpan referensi snapshot, service_id, assignment_id, revision_id, slot dan kelas trafik pada konteks permintaan. Gunakan identitas yang sama saat selesai meski versi berubah. Bedakan `user`, `synthetic` dan `probe` dari sumber tepercaya. Header pengguna tidak boleh memilih kelas. Uji baca tanpa efek samping yang disahkan pemilik ERP hanya boleh menyasar revisi layanan dan environment terdaftar. Hitung sebagai `synthetic`, terpisah dari readiness. Uji ini wajib untuk pilot. Saat kedua revisi memberi 200 untuk readiness tetapi uji baca kandidat gagal, laporkan bukti untuk menahan langkah berikut di [SCP-0025](../mandor-manager/0005-rilis-dua-slot/index.md).

| Penghitung | Aturan pencatatan |
| --- | --- |
| `forwarded` | Tambah sekali saat permintaan diteruskan ke tujuan yang dipilih. |
| `responses`, `app_5xx`, `last_response_at` | Hitung respons aplikasi yang selesai, bagian yang berkode 5xx dan waktu respons aplikasi terakhir. Kosongkan waktu bila belum ada respons dalam jendela. |
| `gateway_errors` | Hitung kegagalan yang dihasilkan Gateway, termasuk timeout. Jika belum ada tujuan, laporkan pada tingkat rute tanpa menetapkan revisi fiktif. |

Kirim statistik lewat antrean terbatas yang terpisah dari kendali. Setiap 5 detik kirim laporan lengkap jendela 5 menit per layanan, revisi, slot dan kelas, termasuk baris nol bagi target aktif. Sertakan `observed_at`. Pertahankan penghitung target lama sampai permintaan yang sedang berjalan selesai dan riwayatnya keluar dari jendela. Ikuti deduplikasi dan aturan kelengkapan [SCP-0008](../mandor-contracts/0001-kontrak-kendali/index.md). Data lebih dari 15 detik atau laporan hilang berarti usang. Tampilkan waktu terakhir. Nol pengguna dengan laporan lengkap dan segar tetap memungkinkan rilis teknis. Nyatakan rasio tidak tersedia saat penyebut nol. Untuk keputusan migrasi, hitung setiap 5xx Gateway atau aplikasi satu kali. Batasi histori sesuai [SCP-0033](../mandor-manager/0009-telemetri-pilot.md).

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
| Laporan trafik | Penghitung, waktu dan kelengkapan | Konteks saat pemilihan, hasil respons, waktu Gateway dan urutan laporan |
| Verifikasi | matriks respons proxy, trafik nol dan data usang | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T06, T09, T10, T22, T29. Saat penerimaan, catat candidate_id, kasus, putaran, inventaris sebelum dan sesudah serta hasil klien tersanitasi. |

**Key invariants** · Tujuan asing, duplikasi, versi lebih rendah dan checksum salah ditolak tanpa mengganti versi aktif.

**Security model** · mTLS per Gateway. Pisahkan tabel publik dan privat, zona DNS internal oleh operator. Log hanya route_id, request_id, status dan latency.

**Failure modes** · Host ambigu 400, alamat tidak dikenal 404, tanpa upstream sehat 503 dengan request ID, kegagalan upstream 502 atau timeout 504. Tanpa snapshot sah jangan buka trafik.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan versi aktif, upstream sehat, status atau NACK sebagai bukti setelah penyaringan. Jangan gunakan ID permintaan sebagai label metrik. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Uji batas segmen, host privat di listener publik dan endpoint gagal. Kirim 100 permintaan lab dengan identitas revisi pada respons. Tahan sebagian hingga rute berganti lalu bandingkan jumlah per revisi dan kelas dengan klien. Bedakan 5xx aplikasi dari 504 Gateway.
- AC-2 · T06, T09 dan T10 · Saat /ready memberi 200, gagalkan uji baca kandidat dan pastikan versi sehat terlindungi. Di putaran lain, kirim snapshot rusak, lalu mulai rilis A dan B dalam satu grup. Tunda ACK A, selesaikan B, restart Manager dan pulihkan A. B tetap baru dan port meragukan tetap dikarantina. Ulangi crash Gateway di tiap batas aktivasi. Gunakan penggerak uji sampai rollback penuh tersedia di M3.
- AC-3 · T22 dan T29 · Bandingkan inventaris dan catatan klien pada percobaan campuran. Ulangi pada jendela baru berisi probe saja, putuskan laporan lalu kirim ulang laporan terakhir. CLI dan Console harus membedakan nol pengguna dan data usang, mempertahankan hitungan dan menyebut revisi yang benar saat bukti cukup.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-gateway/0002-snapshot-dan-rute.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0018 | Migrasikan rute, snapshot dan ACK | tujuan kanonik unik | AC-1 | 1 |
| B02 | B01 | Urutkan publikasi per grup dan periksa versi dasar | snapshot dan outbox atomik untuk A dan B | AC-1 | 3 |
| B03 | B02 | Aktifkan pasangan sesuai penanda persisten | Applied sesuai keadaan aktif setelah crash | AC-1 | 3 |
| B04 | B03 | Pilih tujuan sehat dan hitung hasil per revisi | host, prefix, kelas dan penghitung cocok dengan klien | AC-1 | 3 |
| B05 | B04 | Uji NACK, restart dan kompensasi satu layanan | rute B dan port tetap terlindungi saat A dipulihkan | AC-2 | 3 |
| B06 | B05 | Cocokkan jejak trafik dan dokumentasikan diagnosis | matriks respons proxy, trafik nol dan data usang | AC-3 | 1 |

## Consequences

**Positive** · Satu request selalu memegang versi yang konsisten.

**Negative / tradeoffs** · Penerbit mengirim seluruh tabel saat perubahan.

**Neutral** · Jaringan menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan matriks respons proxy dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 11, 13, 14, 15, 25, NET-06, GW-01, GW-02, GW-03, GW-04, OBS-04, REL-04, DX-01 dan [SCP-0023](../../scope/mandor-gateway/scope.md#scp-0023).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [Dokumentasi Pingora](https://docs.rs/pingora/latest/pingora/). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
