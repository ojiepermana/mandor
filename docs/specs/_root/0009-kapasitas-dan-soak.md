# 0009. Mengukur enam target layanan dan stabilitas 24 jam

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Memberi tim rilis bukti kinerja yang bisa diulang. Tiga putaran identik dan observasi kontinu menjadi pendekatan yang diusulkan. Hasil dapat dibandingkan dan penyimpangan lambat terlihat.

[SCP-0050](../../scope/_root/operasi.md#scp-0050) · M4 · P1 · _root · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 28, 30, NFR-01, NFR-02<br>
Prasyarat teknis · [SCP-0048](../mandor-console/0006-integrasi-produksi.md).<br>
Area sasaran · `tests/e2e/`, `tests/failure/`.

Tambahan produksi sesudah pilot. Semua syarat P0 tetap berlaku.

## Context

Tim QA menangani bagian ini di `_root`. Memberi tim rilis bukti kinerja yang bisa diulang.

Target M4 memerlukan bukti pada batas komponen ini. Tiga putaran menghasilkan laporan lengkap dan uji 24 jam tidak menunjukkan kebocoran port, antrean tumbuh atau rute liar.

## Requirements

**User stories**

Sebagai penanggung jawab penerimaan, saya ingin mengukur enam target layanan dan stabilitas 24 jam. Saya perlu memberi tim rilis bukti kinerja yang bisa diulang.

**Acceptance criteria**

- **AC-1**: Keenam ambang NFR terpenuhi dengan tiga laporan sebanding dan median antarputaran.
- **AC-2**: Setelah 24 jam, tidak ada lease yatim atau perubahan rute tanpa event. Antrean kembali ke keadaan awal setelah beban berhenti.
- **AC-3**: Tiga putaran menghasilkan laporan lengkap dan uji 24 jam tidak menunjukkan kebocoran port, antrean tumbuh atau rute liar.

## Options considered

### Option 1: Tiga putaran identik dan observasi kontinu

**Pros**: Hasil dapat dibandingkan dan penyimpangan lambat terlihat. (basis: PRD 28, 30, NFR-01, NFR-02)

**Cons**: Profil penuh perlu lab khusus dan waktu kalender.

### Option 2: Satu pengukuran singkat

**Pros**: Cocok untuk mencari masalah awal. (basis: perbandingan terhadap PRD 28)

**Cons**: Tidak menunjukkan pertumbuhan antrean jangka panjang.

## Decision

**Chosen option**: Option 1, Tiga putaran identik dan observasi kontinu. (basis: PRD 28, 30, NFR-01, NFR-02)

Manager 4 vCPU dan 8 GiB, PostgreSQL terpisah 4 vCPU dan 8 GiB, dua Gateway dengan tiap mesin 2 vCPU dan 4 GiB, lima Worker dengan tiap mesin 8 vCPU dan 16 GiB, LAN 1 Gbps. Siapkan 40 service, 80 replica ringan, 10 operator dan lima deployment bersamaan untuk service berbeda. Gunakan tiga putaran dengan versi, konfigurasi dan data setara. Pisahkan cold pull, warm pull, startup dan readiness. Setelah ambang lulus jalankan soak test 24 jam tanpa putus. Gunakan beban dasar konstan dengan rotasi terjadwal dan satu periode tenang untuk memeriksa pelepasan.

## Rationale

Hasil dapat dibandingkan dan penyimpangan lambat terlihat. Pilihan ini penting pada M4 karena memberi tim rilis bukti kinerja yang bisa diulang. Satu pengukuran singkat juga layak dipertimbangkan. Tidak menunjukkan pertumbuhan antrean jangka panjang.

## Feature design

| Ukuran | Ambang lulus | Metode |
| --- | --- | --- |
| API baca | p95 ≤ 300 ms | Daftar 50 item, 20 request/detik selama 15 menit setelah pemanasan. |
| Penerimaan deploy | p95 ≤ 1 detik | Hingga 202 setelah commit, tanpa waktu pull dan startup. |
| Tambahan latensi proxy | p95 ≤ 5 ms | Bandingkan dengan akses langsung ke backend yang sama, 500 RPS, 1 KiB, koneksi persisten, 30 menit. |
| Perubahan rute | p95 ≤ 5 detik | Dari commit snapshot sampai ACK semua Gateway dengan upstream sudah sehat. |
| Rolling update | 0 kegagalan akibat pergantian | 100 RPS, request singkat, 10 rollout, kapasitas surge cukup dan backend stabil. |
| Mandor Agent | RSS idle ≤ 80 MiB | Ukur Mandor Agent terpisah dari Kiri dan aplikasi selama 30 menit. Catat pula RSS total host. |

Tambahan latency diukur dari selisih p95 terhadap akses langsung ke backend yang sama. Warmup ditandai sampai beban stabil. Rekam semua kegagalan sebelum menyimpulkan sebab. Target pergantian tidak menjamin tanpa downtime saat kapasitas kurang, skema tidak kompatibel, semua Gateway gagal atau koneksi melewati tenggat.

**Identitas bukti B01.** Sebelum pemanasan, kunci digest binary, Console, konfigurasi, skema dan identitas profil beban. Sertakan tuple ini di setiap putaran dan selama soak. SCP-0051 B01 mencocokkannya dengan kandidat final sebelum menggunakan hasil yang sama.

### Identitas bukti kinerja

Gunakan candidate_id menurut [SCP-0041](0007-pilot-internal/index.md) yang memuat digest artefak, skema, kontrak dan sidik konfigurasi tersanitasi. Kunci profil, versi data uji dan identitas alat ukur di B01. Cantumkan semuanya pada tiga putaran dan rekaman 24 jam. Perubahan kandidat atau profil mengharuskan pengulangan B01 sampai B06, termasuk soak. Hasil yang sama dapat dipakai sekali pada T20 di [SCP-0051](0010-rilis-produksi/index.md).

**Data model sketch** dan **State transitions**

Run unik per digest, profil dan nomor putaran. Pemanasan → pengukuran → evaluasi → soak → verifikasi inventaris.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Profil acuan bagian 28 | Lokal atau integrasi | versi, konfigurasi TLS, beban dan durasi | median antarputaran, p95, p99, error, CPU, RAM, kecepatan disk dan ukuran image | Lab terisolasi dan data sintetis. Identitas operator terpisah dan bukti disaring. | Ambang gagal menahan rilis. Catat reproduksi dan ulangi seluruh profil bila artefak berubah. Putus observasi memulai ulang 24 jam. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Profil acuan bagian 28 | median antarputaran, p95, p99, error, CPU, RAM, kecepatan disk dan ukuran image | Jam klien dan server tersinkron, hasil langsung dan proksi, commit, ACK, RSS proses serta sampel host. Bandingkan setiap ambang per putaran |
| Verifikasi | laporan NFR dan stabilitas lengkap | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T20 |

**Key invariants** · Setelah 24 jam, tidak ada lease yatim atau perubahan rute tanpa event. Antrean kembali ke keadaan awal setelah beban berhenti.

**Security model** · Lab terisolasi dan data sintetis. Identitas operator terpisah dan bukti disaring.

**Failure modes** · Ambang gagal menahan rilis. Catat reproduksi dan ulangi seluruh profil bila artefak berubah. Putus observasi memulai ulang 24 jam.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan median antarputaran, p95, p99, error, CPU, RAM, kecepatan disk dan ukuran image sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Kunci kandidat, profil dan alat ukur. Periksa identitas kandidat dan profil terukur.
- AC-2 · Bandingkan inventaris dan panjang antrean per menit dengan perubahan sah, lalu periksa seluruh selisih setelah drain.
- AC-3 · Saat T20 jalankan lima deployment satu grup. Pulihkan satu layanan dan pastikan keempat layanan lain tetap pada versi mereka hingga soak berakhir.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/_root/0009-kapasitas-dan-soak.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0048 | Kunci kandidat, profil dan alat ukur | identitas kandidat dan profil terukur | AC-1 | 1 |
| B02 | B01 | Jalankan tiga putaran API dan proxy | distribusi latency dibanding kontrol | AC-1 | 2 |
| B03 | B02 | Ukur perubahan rute, rollout dan RSS | enam ambang per putaran | AC-1 | 2 |
| B04 | B03 | Mulai observasi dan pantau beban | awal soak tercatat | AC-2 | 1 |
| B05 | B04 | Akhiri setelah 24 jam dan cocokkan bukti | graf antrean serta lease bersih | AC-2 | 1 |
| B06 | B05 | Koreksi hasil dan tinjau laporan | laporan NFR dan stabilitas lengkap | AC-3 | 2 |

## Consequences

**Positive** · Hasil dapat dibandingkan dan penyimpangan lambat terlihat.

**Negative / tradeoffs** · Profil penuh perlu lab khusus dan waktu kalender.

**Neutral** · QA menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan laporan NFR dan stabilitas lengkap dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 28, 30, NFR-01, NFR-02 dan [SCP-0050](../../scope/_root/operasi.md#scp-0050).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
