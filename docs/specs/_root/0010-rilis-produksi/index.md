# 0010. Memutuskan rilis produksi berdasarkan bukti lengkap

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menyatukan penerimaan, pemulihan, migrasi balik dan artefak versi yang sama. Gerbang rilis berbasis kandidat tetap menjadi pendekatan yang diusulkan. Seluruh bukti merujuk artefak yang akan diterbitkan.

[SCP-0051](../../../scope/_root/operasi.md#scp-0051) · M4 · P1 · _root · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../../prd.md) · 02, 27, 29, 30, 31, 32, MIG-02, UPG-01, REPO-04<br>
Prasyarat teknis · [SCP-0049](../../docs/0003-panduan-produksi.md), [SCP-0050](../0009-kapasitas-dan-soak.md).<br>
Area sasaran · `tests/e2e/`, `tests/failure/`, `.github/workflows/`.

Tambahan produksi sesudah pilot. Semua syarat P0 tetap berlaku.

## Requirements

**User stories**

Sebagai penanggung jawab penerimaan, saya ingin memutuskan rilis produksi berdasarkan bukti lengkap. Tujuan saya adalah menyatukan penerimaan, pemulihan, migrasi balik dan artefak versi yang sama.

**Acceptance criteria**

- **AC-1**: Seluruh 30 skenario, enam ukuran NFR, soak 24 jam, restore bulanan dan migrasi balik lulus pada kandidat final.
- **AC-2**: Tidak ada penghalang terbuka. Bukti berbeda digest atau tanpa persetujuan tidak dapat mengubah versi stabil.
- **AC-3**: 30 skenario, target kinerja, restore dan pengalihan balik lolos tanpa penghalang rilis terbuka.

## Decision

**Chosen option**: Option 1, Gerbang rilis berbasis kandidat tetap. (basis: PRD 02, 27, 29, 30)

Bekukan digest binary, Console, konfigurasi, skema dan versi Docs. Jalankan ulang 26 kasus pilot dan T17 sampai T20 pada kandidat itu. Gunakan bukti NFR dan soak SCP-0050 sekali bila digest dan profil sama. Latih restore sejak arsip, simulasi migrasi balik dan upgrade pada kandidat final. Cocokkan seluruh hasil dan persetujuan pemilik. Terbitkan arsip per arsitektur, konfigurasi contoh, SBOM dan checksum sebelum manifest. Release note memuat batas kapasitas, skema dan koneksi panjang. Persetujuan rilis terpisah dari deployment pelanggan.

## Rationale

[Konteks, opsi dan dasar keputusan](rationale.md).

## Feature design

### Bukti diagnosis dan instalasi

Ikuti [protokol pembanding](../0011-baseline-diagnosis.md) dan [10 KPI](../../../prd.md#01-hasil-yang-ingin-dicapai). Sebelum setiap T29 di M3 dan M4, QA manusia independen wajib mengesahkan protokol dan pasangan baru. Pengesahan AI eksploratif tidak berlaku untuk penerimaan atau klaim 10×. Tolak bukti dari sesi eksplorasi meskipun hasilnya lengkap. Simpan hitungan per jenis, kedua median, penyebut penuh, bantuan, timeout, pilihan berbahaya dan keputusan tiap indikator. T30 memisahkan durasi VM bersih dari rilis setelah Worker siap. Catat profil prasyarat, waktu tunggu, kendala dan bantuan. Wajib ada pemeriksaan lokal tanpa Manager dan pemeriksaan online terotorisasi.

Rekam otomatis candidate_id, putaran, kasus, versi fixture, hasil dan jalur bukti tersanitasi sejak awal sesi. Simpan evaluasi operator secara terpisah dengan ID samaran. Tolak hasil simulasi M0b, identitas campuran, bukti tidak lengkap, KPI tidak terukur atau target gagal. Hasil lama tetap sebagai riwayat.

### Register penerimaan produksi

Sumber bagian 29 dan 30. Setiap hasil menunggu pengujian. Bukti kandidat memuat inventaris, waktu, jejak klien, versi dan peristiwa sebagaimana SCP-0041.

| Kasus | Stimulus PRD | Hasil wajib |
| --- | --- | --- |
| T01 | Daftarkan dua host dengan token sama dan coba gunakan ulang setelah TTL | Satu identitas diterbitkan. Percobaan berikut ditolak dan diaudit. |
| T02 | Uji pull, limit, bind privat, label, inspect, log, stop, restart daemon dan reboot tanpa sumber berkas wajib di tmpfs. | Inventaris cocok. Start dan trafik tertahan hingga berkas sah tersedia. Satu assignment pulih dan lulus tiga probe baru. |
| T03 | Promosikan digest staging ke produksi dengan satu secret tujuan hilang | Promosi terblokir. Tidak ada secret staging yang disalin. |
| T04 | Dua service mencoba mengambil kapasitas untuk satu slot terakhir | Satu reservasi aktif. Yang lain PendingCapacity dengan alasan tepat. |
| T05 | Putuskan koneksi sesudah create sebelum ACK. Kirim ulang perintah | Identitas lama ditemukan. Tidak ada tambahan container untuk assignment yang sama. |
| T06 | Gagalkan readiness slot kedua. Ulangi dengan /ready 200 dan uji bisnis gagal, lalu gangguan di detik ke-59 observasi akhir. Pulihkan A saat B sudah berhasil. | Tidak ada sukses palsu. Versi sehat terlindungi, B tidak berubah. Rollback aman atau intervensi beralasan. |
| T07 | Matikan Manager dan PostgreSQL 30 menit. Lanjutkan trafik lalu hidupkan kembali | Rute sah tetap dilayani. Tidak ada job ganda saat sinkronisasi ulang. |
| T08 | Reboot Worker dan uji ulang kebijakan port dari luar serta dari Gateway | Tidak ada eksposur aplikasi langsung dari luar. Port yang dikarantina tidak dialokasikan ulang. |
| T09 | Kirim snapshot salah, asing dan usang. Uji dua layanan satu grup, ACK terlambat dan restart Manager. | NACK menjelaskan penolakan. Perubahan sah tetap utuh, port terlindungi dan hanya bukti aktif yang diterima. |
| T10 | Rotasi satu domain, uji kunci salah, urutan kedatangan terbalik dan proses mati di tiap batas commit. | Domain lain aman. Hanya pasangan rute dan sertifikat sah yang pulih dan diakui. |
| T11 | Developer membuka link produksi langsung, mencoba mutasi API dan mengganti pemeriksaan layanan tanpa izin pemilik | Manager menolak aksi, log lintas proyek tidak bocor, audit denial terbentuk. |
| T12 | Reset sesi saat SSE aktif, ulangi submit lalu buka draft dari dua tab | SSE lama tertutup, satu job untuk replay dan konflik edit terdeteksi. |
| T13 | Jalankan tugas utama via keyboard pada tiga ukuran layar, tema terang dan gelap | Fokus konsisten, teks status terbaca dan dialog berbahaya menyebut target eksplisit. |
| T14 | Simulasikan volume log tinggi dan sinkronisasi ulang setelah disk Agent penuh | Heartbeat tidak tertahan log. Agent menolak mutasi yang tak bisa dicatat. UI memberi tahu operator. |
| T15 | Putuskan hanya gRPC Worker yang masih sehat. Uji berikutnya matikan seluruh host | Tidak ada duplikasi saat partisi. Hanya workload eligible yang dipindah setelah kondisi aman. |
| T16 | Pulihkan backup harian di lingkungan terisolasi dan cocokkan node dengan inventaris | Tidak ada penghentian otomatis terhadap revisi yang lebih baru dari backup. |
| T17 | Satu Gateway gagal ACK saat rollout. Uji ulang dengan koneksi SSE dan WebSocket panjang | Drain tertahan sampai konvergen. Koneksi terputus paksa dicatat dan klien bisa reconnect. |
| T18 | Git webhook identik, commit berganti, approval lama dan kredensial Mandor Build dicabut | Dedup berhasil, approval usang gugur, push gagal tanpa mengubah produksi. |
| T19 | Gagalkan renewal ACME dan simulasi restore ke titik waktu pilihan | Alert penurunan masa berlaku muncul, sertifikat sah dipertahankan dan target DR terukur. |
| T20 | Jalankan seluruh profil NFR, lalu soak test 24 jam | Ambang tercapai, tidak ada kebocoran port, pertumbuhan antrean tanpa batas atau perubahan rute liar. |
| T21 | Jalankan `mandor worker join`, restart Agent dan jalankan `mandor worker list`. | Satu identitas Worker, satu sesi aktif dan tidak ada token di daftar proses. |
| T22 | Ubah tag sesudah preview CLI, deploy dengan ID dan cocokkan Console. Kirim 100 permintaan lab saat revisi bercampur dan rute berganti. Ulangi saat sepi dan saat laporan putus. | Preview tanpa mutasi layanan. ID, digest yang ditinjau, slot dan audit cocok. Hitungan per revisi sesuai klien, kelas terpisah, nol dan usang berbeda. |
| T23 | Hilangkan respons 202, ulangi kunci idempoten dan hentikan pemantauan lokal. | Hanya satu job berjalan. Operator dapat melanjutkan inspeksi tanpa menghentikan rollout. |
| T24 | Uji izin, konflik, timeout, JSON, rollback otomatis dan produksi tanpa konfirmasi. Ubah skema atau cabut secret setelah preview. | Exit code sesuai CLI-05, stdout dapat diparse, tidak ada mutasi tanpa izin. Pemulihan tak aman tertahan dengan alasan. |
| T25 | Render halaman publik tanpa Manager aktif serta tanpa JavaScript. | Konten utama, tautan Docs dan panduan instalasi dapat dibaca. Tidak ada permintaan ke API privat. |
| T26 | Cari panduan rollback, ganti versi, salin perintah dan buka tautan bantuan dari Console. | Halaman sesuai versi, sintaks CLI sah, anchor utuh dan tidak ada informasi privat di URL. |
| T27 | Instal dari checkout bersih, buat SDK dan bangun tiga aplikasi Angular serta binary. | Versi UI sama, lockfile tidak berubah, contoh lolos validasi dan pemeriksaan dependensi publik lulus. |
| T28 | Ubah hanya satu artikel Docs, lalu ubah skema manifest bersama. | Perubahan pertama hanya menerbitkan Docs. Perubahan kedua menjalankan seluruh pemeriksaan terdampak tanpa otomatis men-deploy cluster. |
| T29 | Setelah QA manusia independen mengesahkan protokol dan pasangan baru, uji operator independen pada dua antarmuka dengan insiden DX-01 dan bukti usang. | Enam KPI operator bagian 01 lulus, pembanding dan seluruh percobaan tercatat. |
| T30 | Mulai dari VM bersih, jalankan doctor lokal dan online, uji prasyarat hilang lalu ikuti panduan sampai HTTPS. | Diagnosis tepat tanpa mutasi atau kebocoran. Waktu, kendala dan bantuan tercatat terpisah dari KPI 15 menit. |

**Urutan verifikasi.** B01 mencocokkan identitas terukur SCP-0050 dengan kandidat sebelum menerima bukti T20. Jika artefak atau konfigurasi berubah, hasil lama tidak cukup untuk rilis. B04 mengikuti batas pengamatan SCP-0040, minimal satu TTL dan 24 jam untuk jalur lama.

### Syarat penggunaan kembali bukti

Bentuk candidate_id M4 mengikuti aturan [SCP-0041](../0007-pilot-internal/index.md). Cocokkan kandidat M4 dengan hasil [SCP-0050](../0009-kapasitas-dan-soak.md) beserta profil, data uji dan artefak yang diuji. Bekukan pula digest paket Docs di B01. Jika perbaikan mengubah kandidat, ulangi seluruh profil NFR dan soak 24 jam, lalu B01 sampai B04 untuk seluruh T01 sampai T30, 10 KPI pilot, restore, upgrade serta migrasi balik. Periksa lagi daftar penghalang B05 sebelum keputusan. Simpan bukti lama terpisah. Satu hasil T20 yang masih cocok tidak perlu diukur dua kali.

Pada B03 uji ACK hilang setelah aktivasi, akhir jendela drain di tengah perpindahan, webhook terbalik, pergantian SHA dengan digest sama, penolakan pemilik token, order CA yang belum pasti dan pemisahan profil. Cocokkan RPO dengan penanda tiap menit yang benar-benar pulih dari backup dasar mingguan dan WAL. Pada B04 buktikan isolasi konsumen di kedua arah dan penghitungan 5xx terpisah sesuai [SCP-0040](../0006-migrasi-percontohan.md). Amati jalur balik selama sedikitnya 24 jam dan satu TTL penuh. Bukti latihan tidak memberi izin mengalihkan trafik pelanggan.

**Data model sketch** dan **State transitions**

Kandidat beku → penerimaan → rilis ditahan atau disahkan → publikasi. Bukti dikunci menurut digest kandidat, profil, kasus dan waktu.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Keputusan produksi | Lokal atau integrasi | digest, hasil T01 sampai T30, NFR dan DR | putusan, alasan, versi, manifest dan jalur balik | Tim rilis, operasi, keamanan dan pemilik ERP memberi keputusan sesuai peran. CI konten tidak mengubah cluster. | Kebocoran, salah rute, kehilangan data, efek ganda atau pemulihan belum terbukti menahan publikasi. Bila kandidat berubah, ulangi penerimaan lengkap. Jika manifest salah, kembalikan penunjuk sebelumnya. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Keputusan produksi | putusan, alasan, versi, manifest dan jalur balik | Laporan QA, metrik klien, bukti latihan migrasi balik, bukti restore, checksum dan keputusan pemilik |
| Sahkan kandidat M4 | Kecocokan cakupan dan pengukuran pemulihan | Identitas kandidat pada register T01 hingga T30, 10 KPI, laporan NFR, rekaman soak, waktu gangguan, penanda pulih, bukti konsumen dan dua seri rasio trafik. |
| Verifikasi | berita acara rilis serta daftar artefak | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T01, T02, T03, T04, T05, T06, T07, T08, T09, T10, T11, T12, T13, T14, T15, T16, T17, T18, T19, T20, T21, T22, T23, T24, T25, T26, T27, T28, T29, T30 |

**Key invariants** · Tidak ada penghalang terbuka. Bukti berbeda digest atau tanpa persetujuan tidak dapat mengubah versi stabil.

**Security model** · Tim rilis, operasi, keamanan dan pemilik ERP memberi keputusan sesuai peran. CI konten tidak mengubah cluster.

**Failure modes** · Kebocoran, salah rute, kehilangan data, efek ganda atau pemulihan belum terbukti menahan publikasi. Bila kandidat berubah, ulangi penerimaan lengkap. Jika manifest salah, kembalikan penunjuk sebelumnya.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan putusan, alasan, versi, manifest dan jalur balik sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Bekukan kandidat dan kaitkan bukti. Periksa peta digest seluruh artefak.
- AC-2 · Sisipkan bukti dari kandidat lama dan simulasikan pengembalian manifest sesudah publikasi gagal.
- AC-3 · Saat T29 menunjukkan tindakan berbahaya atau hasil T30 hilang, tolak publikasi walau enam NFR lulus. Cocokkan kembali seluruh bukti sebelum mengubah manifest.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/_root/0010-rilis-produksi/index.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0049, SCP-0050 | Bekukan kandidat dan kaitkan bukti | peta digest seluruh artefak | AC-1 | 1 |
| B02 | B01 | Ulangi 26 kasus P0 dan 10 KPI pilot | regresi P0, diagnosis dan instalasi pada kandidat final | AC-1 | 5 |
| B03 | B02 | Uji T17 sampai T19 dan verifikasi kecocokan T20 | hasil produksi, RPO, RTO dan NFR | AC-1 | 2 |
| B04 | B03 | Latih upgrade dan migrasi balik dengan observasi | konsumen tunggal dan dua seri 5xx selama satu TTL dan 24 jam | AC-1 | 2 |
| B05 | B04 | Uji penghalang rilis dan koreksi temuan | putusan yang menolak bukti lama | AC-2 | 2 |
| B06 | B05 | Tinjau catatan rilis dan mekanisme publikasi | berita acara rilis serta daftar artefak | AC-3 | 1 |

## Consequences

**Positive** · Seluruh bukti merujuk artefak yang akan diterbitkan.

**Negative / tradeoffs** · Perbaikan kandidat memerlukan pengulangan validasi.

**Neutral** · QA menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan berita acara rilis serta daftar artefak dalam tinjauan GA dan catatan rilis.
