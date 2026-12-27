# 0009. Menelusuri insiden lewat log dan metrik terbatas

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menghubungkan permintaan dengan rilis dan host tanpa membocorkan nilai sensitif. Log lokal terbatas dengan agregat terpusat menjadi pendekatan yang diusulkan. Log padat tidak mengambil kapasitas kendali.

[SCP-0033](../../scope/mandor-manager/scope.md#scp-0033) · M3 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 25, OBS-01, OBS-02, OBS-03, RPC-03, CLI-03  
Prasyarat teknis · [SCP-0028](../mandor-console/0003-linimasa-https.md).  
Area sasaran · `crates/mandor-manager/`, `crates/mandor-agent/`, `crates/mandor-cli/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Operasi menangani bagian ini di `mandor-manager`. Menghubungkan permintaan dengan rilis dan host tanpa membocorkan nilai sensitif.

Target M3 memerlukan bukti pada batas komponen ini. Banjir log menampilkan celah tanpa menghambat heartbeat dan satu gangguan menghasilkan satu insiden beserta pemulihan.

## Requirements

**User stories**

Sebagai operator, saya ingin menelusuri insiden lewat log dan metrik terbatas. Tujuan saya adalah menghubungkan permintaan dengan rilis dan host tanpa membocorkan nilai sensitif.

**Acceptance criteria**

- **AC-1**: Log cepat tidak menunda heartbeat dan satu gangguan membuat satu insiden dengan penanda pulih.
- **AC-2**: Batas simpan dan stream ditegakkan. Data lama diberi waktu, disk penuh terlihat dan jurnal tidak dilompati.
- **AC-3**: Banjir log menampilkan celah tanpa menghambat heartbeat dan satu gangguan menghasilkan satu insiden beserta pemulihan.

## Options considered

### Option 1: Log lokal terbatas dengan agregat terpusat

**Pros**: Log padat tidak mengambil kapasitas kendali. (basis: PRD 25, OBS-01, OBS-02, OBS-03)

**Cons**: Baris lama dapat hilang dan memerlukan tanda Gap.

### Option 2: Semua stdout di Manager

**Pros**: Pencarian lintas host sederhana. (basis: perbandingan terhadap PRD 25)

**Cons**: Lonjakan keluaran membebani database kendali.

## Decision

**Chosen option**: Option 1, Log lokal terbatas dengan agregat terpusat. (basis: PRD 25, OBS-01, OBS-02, OBS-03)

Redaksi sebelum simpan. Ring buffer per service maksimum 24 jam atau 100 MiB, batas host profil lab 1 GiB dapat diturunkan pemilik. Log CLI --follow memakai satu objek per baris, --tail maksimal 1000, pause serta Gap berbasis seq. Maksimum 10 stream per pengguna. Manager menyimpan event 90 hari, audit 365 hari dan metrik per menit 14 hari. P0 pemangkasan operasional terkontrol, P1 otomatis. Rekam umur job, retry, selisih replica, durasi tahap, heartbeat, uptime, CPU, RAM, disk, crash, Ready, RPS, p50/p95/p99, 4xx, 5xx, TLS, ACK dan koneksi drain.

## Rationale

Log padat tidak mengambil kapasitas kendali. Pilihan ini penting pada M3 karena menghubungkan permintaan dengan rilis dan host tanpa membocorkan nilai sensitif. Semua stdout di Manager juga layak dipertimbangkan. Lonjakan keluaran membebani database kendali.

## Feature design

**Ambang.** Peringatan saat offline 60 detik, disk di atas 80% selama lima menit, TLS tersisa 14 hari atau job tanpa kemajuan lima menit. Kritis saat upstream sehat nol selama 15 detik, TLS tersisa tiga hari atau 5xx melebihi 5% pada sedikitnya 100 request selama lima menit. Gunakan jumlah error dibagi seluruh request pada jendela yang sama. Alarm pulih ketika kondisi tidak lagi terpenuhi dan observasi segar.

Untuk pengalihan [SCP-0040](../_root/0006-migrasi-percontohan.md), pisahkan penghitung berdasarkan jalur dan asal trafik yang ditetapkan sumber uji tepercaya. Hitung selisih persentase 5xx terhadap baseline pengguna. Kenaikan lebih dari satu poin persentase selama lima menit dengan sampel memadai memicu prosedur kembali walaupun ambang peringatan kritis 5% belum tercapai.

**Data model sketch** dan **State transitions**

Insiden unik per jenis dan resource saat terbuka. Normal → peringatan atau kritis → pulih. Cuplikan lokal memiliki stream_id dan seq.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/services/{id}/logs | GET | tail, cursor, follow | baris teredaksi, Gap, waktu terakhir | Izin log per service saat buka dan selama stream. Auditor hanya ekspor audit. | 429 pada stream berlebih. Disk penuh membekukan mutasi yang tidak dapat dijurnal. Pisahkan antrean kendali dan putus konsumen log lambat. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /api/v1/services/{id}/logs | baris teredaksi, Gap, waktu terakhir | Spool Agent, jumlah seq terlewat dan metrik bertanda request_id serta deployment_id |
| Verifikasi | panduan retensi awal | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T14, T15 |

**Key invariants** · Batas simpan dan stream ditegakkan. Data lama diberi waktu, disk penuh terlihat dan jurnal tidak dilompati.

**Security model** · Izin log per service saat buka dan selama stream. Auditor hanya ekspor audit.

**Failure modes** · 429 pada stream berlebih. Disk penuh membekukan mutasi yang tidak dapat dijurnal. Pisahkan antrean kendali dan putus konsumen log lambat.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan baris teredaksi, Gap, waktu terakhir sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Tambahkan agregat serta indeks insiden. Periksa metrik per menit terhubung ke service.
- AC-2 · Hentikan satu Worker saat membanjiri log sintetis, penuhkan disk lalu pulihkan sinkronisasi.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T14, T15. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0009-telemetri-pilot.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0028 | Tambahkan agregat serta indeks insiden | metrik per menit terhubung ke service | AC-1 | 1 |
| B02 | B01 | Batasi dan redaksi spool | buffer lokal dengan batas host | AC-1 | 2 |
| B03 | B02 | Hubungkan live tail dan CLI | Gap dan batas pengguna terlihat | AC-1 | 2 |
| B04 | B03 | Evaluasi ambang serta deduplikasi | satu insiden dan status pulih | AC-1 | 2 |
| B05 | B04 | Uji beban dan disk penuh | jejak heartbeat tetap lancar | AC-2 | 2 |
| B06 | B05 | Tinjau kebijakan pemangkasan | panduan retensi awal | AC-3 | 1 |

## Consequences

**Positive** · Log padat tidak mengambil kapasitas kendali.

**Negative / tradeoffs** · Baris lama dapat hilang dan memerlukan tanda Gap.

**Neutral** · Operasi menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan retensi awal dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 25, OBS-01, OBS-02, OBS-03, RPC-03, CLI-03 dan [SCP-0033](../../scope/mandor-manager/scope.md#scp-0033).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
