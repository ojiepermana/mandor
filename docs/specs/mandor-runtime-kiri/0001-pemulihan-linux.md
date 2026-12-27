# 0001. Membuktikan pemulihan container pada Worker Linux

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menentukan runtime yang layak untuk aplikasi privat sebelum memberi akses host. Matriks per versi dan kemampuan menjadi pendekatan yang diusulkan. Kegagalan bisa direproduksi pada host sasaran.

[SCP-0001](../../scope/mandor-runtime-kiri/scope.md#scp-0001) · M0 · P0 · mandor-runtime-kiri · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 07, 32, KIR-01, KIR-02  
Prasyarat teknis · profil lab terisolasi, akses uji dan izin pemilik sarana.  
Area sasaran · `crates/mandor-runtime-kiri/`, `tests/contract/`.

Rencana percobaan. Belum ada hasil. Batasnya lab sintetis dan keputusan kompatibilitas.

## Context

Tim Runtime menangani bagian ini di `mandor-runtime-kiri`. Menentukan runtime yang layak untuk aplikasi privat sebelum memberi akses host.

Belum ada bukti kemampuan di sistem sasaran. Hasil pengamatan harus dapat diulang sebelum konfigurasi dipakai.

## Requirements

**User stories**

Sebagai operator, saya ingin membuktikan pemulihan container pada Worker Linux. Tujuan saya adalah menentukan runtime yang layak untuk aplikasi privat sebelum memberi akses host.

**Acceptance criteria**

- **AC-1**: Tiga kali restart untuk tiap jenis (proses, daemon dan host) selalu berakhir dengan satu assignment dan tiga respons 200 baru sebelum Ready.
- **AC-2**: Semua akses dari luar tertolak, digest salah mencegah create dan stop eksplisit tidak memicu restart sendiri.
- **AC-3**: Seluruh batas wajib efektif, inventaris pulih sesudah tiga jenis restart dan tidak ada salinan tambahan.

## Options considered

### Option 1: Matriks per versi dan kemampuan

**Pros**: Kegagalan bisa direproduksi pada host sasaran. (basis: PRD 07, 32, KIR-01, KIR-02)

**Cons**: Sembilan siklus restart memakai VM khusus.

### Option 2: Uji manual satu kali

**Pros**: Cepat untuk menemukan ketidakcocokan awal. (basis: perbandingan terhadap PRD 07)

**Cons**: Tidak membuktikan pemulihan berulang.

## Decision

**Chosen option**: Option 1, Matriks per versi dan kemampuan. (basis: PRD 07, 32, KIR-01, KIR-02)

VM Linux x86_64 Proxmox dengan systemd, IP privat, jalur uji dari Gateway dan jaringan lain, registry lab dan image sintetis berdigest. Catat distribusi, kernel, arsitektur, versi runtime serta konfigurasi. Kiri 0.3.4 hanya kandidat dari PRD. Uji melalui /run/kiri/docker.sock saja. Bandingkan hasil inspect dengan CPU 500 mCPU, memori 512 MiB, 256 PID, bind privat dan label instalasi. Cek pull, create, start, list, inspect, log, stats, events, stop dan remove. Catat kemampuan opsional yang absen. Inventaris berkala menutup celah event. Bandingkan jumlah proses dan koneksi ketika daemon mati, sesudah hidup dan seusai reboot. Uji unless-stopped dan stop eksplisit. Lima crash dalam sepuluh menit harus bisa diputus dengan stop terverifikasi. Adapter Rust seperti Bollard menunggu hasil ini.

## Rationale

Kegagalan bisa direproduksi pada host sasaran. Pilihan ini penting pada M0 karena menentukan runtime yang layak untuk aplikasi privat sebelum memberi akses host. Uji manual satu kali juga layak dipertimbangkan. Tidak membuktikan pemulihan berulang.

## Feature design

**Bukti B02 dan B04.** Jalankan beban sintetis terukur pada CPU, memori dan PID secara terpisah. Bandingkan konfigurasi dengan penghitung cgroup. Catat waktu throttling CPU saat beban melampaui kuota, batas memori dan event ketika melampauinya. Setelah total tugas di cgroup mencapai 256, upaya ke 257 harus tertolak. Proses utama ikut hitungan. Bila bukti tidak terbaca, kemampuan belum lulus.

**Data model sketch** dan **State transitions**

Versi × host × jenis restart × putaran unik. Belum diuji → lulus atau diblokir.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Lab kontrak Kiri | Lokal atau integrasi | digest, label, profil host | ID container, batas efektif, status probe | Hanya akun Agent lab dapat mengakses socket. Beban menggunakan data sintetis. | Jika bind, limit, identitas atau stop gagal, Runtime menandai Incompatible dan menahan integrasi. Evaluasi versi Kiri lain dengan matriks sama tanpa beralih engine. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Lab kontrak Kiri | ID container, batas efektif, status probe | Hasil inspect, catatan boot, penghitung proses dan permintaan dari dua jaringan |
| Verifikasi | keputusan per kemampuan dan prosedur pengulangan | Bukti B01, B02, B03, B04 dan bukti lokal terkait T02 |

**Key invariants** · Semua akses dari luar tertolak, digest salah mencegah create dan stop eksplisit tidak memicu restart sendiri.

**Security model** · Hanya akun Agent lab dapat mengakses socket. Beban menggunakan data sintetis.

**Failure modes** · Jika bind, limit, identitas atau stop gagal, Runtime menandai Incompatible dan menahan integrasi. Evaluasi versi Kiri lain dengan matriks sama tanpa beralih engine.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan ID container, batas efektif, status probe sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Catat konfigurasi dan uji satu siklus image. Periksa inventaris Linux sebelum dan sesudah.
- AC-2 · Putus daemon saat trafik, ukur celah dan laporkan apakah proses tetap hidup. Hentikan pilot jika perilaku wajib tidak dapat dibuktikan.
- AC-3 · Tinjau bukti lab sebelum mengusulkan konfigurasi untuk T02. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-runtime-kiri/0001-pemulihan-linux.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | Lab siap | Catat konfigurasi dan uji satu siklus image | inventaris Linux sebelum dan sesudah | AC-1 | 1 |
| B02 | B01 | Bandingkan limit dan port aktual | matriks resource dan bind privat | AC-1 | 2 |
| B03 | B02 | Ulangi tiga jenis restart | sembilan jejak boot dan probe | AC-1 | 2 |
| B04 | B03 | Uji digest salah, isolasi dan penghentian loop | hasil penolakan serta bukti stop | AC-2 | 1 |
| B05 | B04 | Tinjau matriks dengan QA dan tulis batas dukungan | keputusan per kemampuan dan prosedur pengulangan | AC-3 | 1 |

## Consequences

**Positive** · Kegagalan bisa direproduksi pada host sasaran.

**Negative / tradeoffs** · Sembilan siklus restart memakai VM khusus.

**Neutral** · Runtime menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Pemilik Runtime mencatat versi, cakupan lulus, kegagalan dan keputusan sebelum fondasi disetujui untuk implementasi.

## References

**Project sources** · [PRD v1.1](../../prd.md), 07, 32, KIR-01, KIR-02 dan [SCP-0001](../../scope/mandor-runtime-kiri/scope.md#scp-0001).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
