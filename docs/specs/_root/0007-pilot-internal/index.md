# 0007. Menerima pilot satu API ERP berisiko rendah

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mengumpulkan bukti operasi normal dan gagal di Linux sasaran. Penerimaan P0 terukur sebelum pilot terbatas menjadi pendekatan yang diusulkan. Keputusan pilot dapat ditelusuri hingga hasil sisi klien.

[SCP-0041](../../../scope/_root/operasi.md#scp-0041) · M3 · P0 · _root · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../../prd.md) · 01, 02, 29, 30, 31, 32  
Prasyarat teknis · [SCP-0039](../0005-artefak-terpisah.md), [SCP-0040](../0006-migrasi-percontohan.md).  
Area sasaran · `tests/contract/`, `tests/e2e/`, `tests/failure/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Requirements

**User stories**

Sebagai penanggung jawab penerimaan, saya ingin menerima pilot satu API ERP berisiko rendah. Tujuan saya adalah mengumpulkan bukti operasi normal dan gagal di Linux sasaran.

**Acceptance criteria**

- **AC-1**: T01 sampai T16 dan T21 sampai T28 seluruhnya lulus pada versi kandidat sama. Rilis pertama maksimal 15 menit, 100 replay satu efek, rollback lima menit dan trafik tanpa Manager 30 menit.
- **AC-2**: Perubahan kandidat membatalkan kelulusan sebelumnya. Seluruh 24 kasus dan empat KPI wajib diulang. Demo gagal tidak menghasilkan sukses palsu. Syarat bagian 32 tetap memblokir peralihan bila belum dipenuhi.
- **AC-3**: Satu kandidat lulus 24 kasus P0, empat KPI dan demo gagal lalu pulih. Pemilik ERP menyetujui pilot setelah bukti pengalihan lengkap.

## Decision

**Chosen option**: Option 1, Penerimaan P0 terukur sebelum pilot terbatas. (basis: PRD 01, 02, 29, 30)

Gunakan Linux target, dua Worker, satu Gateway dan satu Manager. Dua proyek dan dua environment dengan pengguna berbeda. Uji seluruh P0, empat indikator bagian 01 dan demo approval-api gagal readiness, diperbaiki lalu dirilis ulang. Setiap kegagalan menyertakan reproduksi. Perubahan kandidat memerlukan putaran penerimaan lengkap sebelum keputusan. Jika pemilik belum menandatangani syarat bagian 32, hasilnya hanya latihan lab. Pilot nyata satu API ERP berisiko rendah mengikuti prosedur SCP-0040.

## Rationale

[Konteks, opsi dan dasar keputusan](rationale.md).

## Feature design

**Bukti penerimaan.** Untuk tiap baris catat versi OS, binary, Kiri, Pingora, hash manifest tersanitasi, jejak peristiwa, inventaris awal dan akhir serta respons klien. Tabel berikut adalah persyaratan dari bagian 29 dan 30. Seluruh hasil menunggu pelaksanaan.

| Kasus | Stimulus PRD | Hasil wajib |
| --- | --- | --- |
| T01 | Daftarkan dua host dengan token sama dan coba gunakan ulang setelah TTL | Satu identitas diterbitkan. Percobaan berikut ditolak dan diaudit. |
| T02 | Uji pull, batas memori, bind privat, label, inspect, log, stop dan restart daemon | Inventaris sesuai hasil aktual. Endpoint tidak aktif sebelum readiness baru lulus. |
| T03 | Promosikan digest staging ke produksi dengan satu secret tujuan hilang | Promosi terblokir. Tidak ada secret staging yang disalin. |
| T04 | Dua service mencoba mengambil kapasitas untuk satu slot terakhir | Satu reservasi aktif. Yang lain PendingCapacity dengan alasan tepat. |
| T05 | Putuskan koneksi sesudah create sebelum ACK. Kirim ulang perintah | Identitas lama ditemukan. Tidak ada tambahan container untuk assignment yang sama. |
| T06 | Versi kedua gagal di tengah rilis dua replica | Versi sehat tetap tersedia, rollback menyeluruh atau status intervensi yang dapat dijelaskan. |
| T07 | Matikan Manager dan PostgreSQL 30 menit. Lanjutkan trafik lalu hidupkan kembali | Rute sah tetap dilayani. Tidak ada job ganda saat sinkronisasi ulang. |
| T08 | Reboot Worker dan uji ulang kebijakan port dari luar serta dari Gateway | Tidak ada eksposur aplikasi langsung dari luar. Port yang dikarantina tidak dialokasikan ulang. |
| T09 | Kirim snapshot salah, endpoint tak dikenal dan versi lebih rendah | NACK dengan kode penyebab dan versi aktif tidak berubah. |
| T10 | Rotasi sertifikat satu host lalu unggah pasangan kunci yang salah | Domain lain tidak terdampak. Pasangan salah ditolak dan sertifikat valid tetap aktif. |
| T11 | Developer membuka link produksi langsung dan mencoba mutasi API | Manager menolak aksi, log lintas proyek tidak bocor, audit denial terbentuk. |
| T12 | Reset sesi saat SSE aktif, ulangi submit lalu buka draft dari dua tab | SSE lama tertutup, satu job untuk replay dan konflik edit terdeteksi. |
| T13 | Jalankan tugas utama via keyboard pada tiga ukuran layar, tema terang dan gelap | Fokus konsisten, teks status terbaca dan dialog berbahaya menyebut target eksplisit. |
| T14 | Simulasikan volume log tinggi dan sinkronisasi ulang setelah disk Agent penuh | Heartbeat tidak tertahan log. Agent menolak mutasi yang tak bisa dicatat. UI memberi tahu operator. |
| T15 | Putuskan hanya gRPC Worker yang masih sehat. Uji berikutnya matikan seluruh host | Tidak ada duplikasi saat partisi. Hanya workload eligible yang dipindah setelah kondisi aman. |
| T16 | Pulihkan backup harian di lingkungan terisolasi dan cocokkan node dengan inventaris | Tidak ada penghentian otomatis terhadap revisi yang lebih baru dari backup. |
| T21 | Jalankan `mandor worker join`, restart Agent dan jalankan `mandor worker list`. | Satu identitas Worker, satu sesi aktif dan tidak ada token di daftar proses. |
| T22 | Jalankan preview dan deploy dari CLI, lalu periksa Mandor Console. | Preview tanpa mutasi. ID, digest, kondisi replica dan riwayat audit deployment sama di kedua antarmuka. |
| T23 | Hilangkan respons 202, ulangi kunci idempoten dan hentikan pemantauan lokal. | Hanya satu job berjalan. Operator dapat melanjutkan inspeksi tanpa menghentikan rollout. |
| T24 | Uji izin kurang, konflik, timeout, JSON, rollback otomatis dan perubahan produksi tanpa konfirmasi. | Exit code sesuai CLI-05, stdout dapat diparse dan tidak ada perubahan tanpa otorisasi. |
| T25 | Render halaman publik tanpa Manager aktif serta tanpa JavaScript. | Konten utama, tautan Docs dan panduan instalasi dapat dibaca. Tidak ada permintaan ke API privat. |
| T26 | Cari panduan rollback, ganti versi, salin perintah dan buka tautan bantuan dari Console. | Halaman sesuai versi, sintaks CLI sah, anchor utuh dan tidak ada informasi privat di URL. |
| T27 | Instal dari checkout bersih, buat SDK dan bangun tiga aplikasi Angular serta binary. | Versi UI sama, lockfile tidak berubah, contoh lolos validasi dan pemeriksaan dependensi publik lulus. |
| T28 | Ubah hanya satu artikel Docs, lalu ubah skema manifest bersama. | Perubahan pertama hanya menerbitkan Docs. Perubahan kedua menjalankan seluruh pemeriksaan terdampak tanpa otomatis men-deploy cluster. |

**Waktu pilot B07.** Pengalihan nyata mengikuti prosedur yang sama dengan latihan SCP-0040. Simpan jalur kembali selama satu TTL penuh dan setidaknya 24 jam observasi sebelum keputusan akhir.

### Satu kandidat untuk seluruh bukti pilot

Bentuk candidate_id dari digest artefak Mandor yang diuji, identitas skema, versi kontrak dan sidik konfigurasi efektif yang sudah disanitasi. Simpan juga profil lab dan versi fixture. Setiap hasil kasus, KPI, inventaris dan jejak klien membawa candidate_id serta nomor putaran. Perubahan aplikasi contoh yang memang merupakan stimulus uji dicatat dalam putaran itu. Perubahan terhadap artefak atau konfigurasi Mandor menghasilkan kandidat baru.

B06 memeriksa kesamaan identitas seluruh bukti sebelum B07. Jika perbaikan mengubah kandidat, bekukan ulang identitas di B01 lalu ulangi B02 sampai B05, termasuk semua 24 skenario P0, empat KPI dan demo gagal lalu pulih. Pertahankan hasil lama sebagai riwayat saja. Pada B07 ulangi pembuktian konsumen tunggal di kedua arah serta pemisahan 5xx nyata dan sintetis sesuai [SCP-0040](../0006-migrasi-percontohan.md). Pertahankan jalur balik selama sedikitnya 24 jam dan satu TTL penuh, ambil durasi terpanjang.

**Data model sketch** dan **State transitions**

Kandidat → uji → ditahan atau disetujui → pilot terbatas. Satu berkas bukti per versi, kasus dan putaran.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Rapat penerimaan P0 | Lokal atau integrasi | versi kandidat, skenario, bukti lab dan persetujuan | hasil 24 kasus, empat KPI dan keputusan pilot | QA, pemilik infrastruktur, keamanan dan ERP menilai sesuai tanggung jawab. Semua bukti tersanitasi. | Kebocoran akses, salah rute lintas proyek, kehilangan data, duplikasi efek dan pemulihan belum teruji memblokir pilot. Kembalikan trafik sesuai SCP-0040 bila gagal. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Rapat penerimaan P0 | hasil 24 kasus, empat KPI dan keputusan pilot | Jejak event, inventaris sebelum dan sesudah, hasil klien serta catatan pemilik ERP |
| Sahkan pilot | Identitas kandidat, cakupan dan izin pengalihan | Manifest rilis SCP-0039, profil dan konfigurasi lab, register hasil per candidate_id dan persetujuan pemilik ERP. Semua 24 kasus dan empat KPI harus merujuk satu kandidat. |
| Verifikasi | konsumen tunggal, rasio terpisah dan berita acara | Bukti B01, B02, B03, B04, B05, B06 dan bukti lokal terkait T01, T02, T03, T04, T05, T06, T07, T08, T09, T10, T11, T12, T13, T14, T15, T16, T21, T22, T23, T24, T25, T26, T27, T28 |

**Key invariants** · Perubahan kandidat membatalkan kelulusan sebelumnya. Seluruh 24 kasus dan empat KPI wajib diulang. Demo gagal tidak menghasilkan sukses palsu. Syarat bagian 32 tetap memblokir peralihan bila belum dipenuhi.

**Security model** · QA, pemilik infrastruktur, keamanan dan ERP menilai sesuai tanggung jawab. Semua bukti tersanitasi.

**Failure modes** · Kebocoran akses, salah rute lintas proyek, kehilangan data, duplikasi efek dan pemulihan belum teruji memblokir pilot. Kembalikan trafik sesuai SCP-0040 bila gagal.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan hasil 24 kasus, empat KPI dan keputusan pilot sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Bekukan identitas kandidat dan profil uji. Periksa manifest dengan digest serta konfigurasi.
- AC-2 · Pada B06 gunakan contoh hasil dari konfigurasi lain. Pastikan hasil itu ditolak dan seluruh 24 kasus serta empat KPI diminta kembali. Bila kandidat yang diuji benar-benar berubah, ulangi B01 sampai B05 lalu periksa lagi B06. Sertakan demo slot kedua gagal, diagnosis di Console dan deploy perbaikan.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T01, T02, T03, T04, T05, T06, T07, T08, T09, T10, T11, T12, T13, T14, T15, T16, T21, T22, T23, T24, T25, T26, T27, T28. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/_root/0007-pilot-internal/index.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0039, SCP-0040 | Bekukan identitas kandidat dan profil uji | manifest dengan digest serta konfigurasi | AC-1 | 1 |
| B02 | B01 | Jalankan T01 sampai T10 | hasil host dan trafik | AC-1 | 2 |
| B03 | B02 | Jalankan T11 sampai T16 | hasil akses, gangguan dan restore | AC-1 | 2 |
| B04 | B03 | Jalankan T21 sampai T28 | hasil klien serta artefak | AC-1 | 2 |
| B05 | B04 | Ukur empat KPI dan demo gagal pulih | rekaman dari Console dan sisi klien | AC-2 | 2 |
| B06 | B05 | Periksa kesamaan kandidat dan perbaiki temuan | bukti campuran ditolak dan aturan uji ulang terbukti | AC-3 | 3 |
| B07 | B06 | Verifikasi izin pemilik dan amati pengalihan pilot | konsumen tunggal, rasio terpisah dan berita acara | AC-3 | 2 |

## Consequences

**Positive** · Keputusan pilot dapat ditelusuri hingga hasil sisi klien.

**Negative / tradeoffs** · Lab, pemilik ERP dan jendela pengalihan diperlukan.

**Neutral** · QA menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan bukti konsumen tunggal, rasio terpisah dan berita acara pilot atau penahanan dalam tinjauan GA dan catatan rilis.
