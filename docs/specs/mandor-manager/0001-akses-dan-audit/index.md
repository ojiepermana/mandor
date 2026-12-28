# 0001. Membatasi sesi dan perubahan sesuai peran

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Memberi admin pertama akses terlacak dan melindungi proyek lain. OIDC terpusat dengan pemeriksaan izin setiap aksi menjadi pendekatan yang diusulkan. Pencabutan hak dapat langsung memutus stream.

[SCP-0011](../../../scope/mandor-manager/scope.md#scp-0011) · M1 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../../prd.md) · 06, 18, NODE-01, IAM-01, IAM-02, IAM-04<br>
Prasyarat teknis · [SCP-0010](../../mandor/0001-instalasi-lokal.md).<br>
Area sasaran · `crates/mandor-manager/`, `apps/mandor-console/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Requirements

**User stories**

Sebagai pengelola akses, saya ingin membatasi sesi dan perubahan sesuai peran. Saya perlu memberi admin pertama akses terlacak dan melindungi proyek lain.

**Acceptance criteria**

- **AC-1**: Setelah pengikatan admin pertama, bootstrap tertutup. Lima peran pada dua proyek dan dua environment memberi izin konsisten di REST, CLI dan SSE.
- **AC-2**: Manager menolak URL produksi bagi Developer tanpa izin. Mutasi tanpa CSRF browser, audit atau MFA wajib tidak mengubah data.
- **AC-3**: Pencabutan peran mengakhiri sesi serta stream terkait. Audit menunjukkan keputusan dan cakupan tanpa membocorkan data proyek lain.

## Decision

**Chosen option**: Option 1, OIDC terpusat dengan pemeriksaan izin setiap aksi. (basis: PRD 06, 18, NODE-01, IAM-01)

Manager menangani Authorization Code dengan PKCE melalui browser. Verifikasi issuer, audience, state, nonce dan bukti MFA dari klaim yang dipetakan IdP sebelum akses produksi. Sesi server memakai cookie Secure, HttpOnly, SameSite=Lax. Mutasi browser membutuhkan origin admin persis serta token CSRF terkait sesi. Putar ID saat login, cabut sesi dan stream pada logout atau perubahan membership. Cegah penghapusan admin terakhir. Batasi laju login per asal dan aktor. Profil lab menyimpan issuer, client_id, redirect_uri, grup admin, referensi kunci dan pemetaan MFA. Sebelum secret nyata, Keamanan mengesahkan IdP, penyimpan kunci, pelaksana pemulihan dan retensi.

## Rationale

[Konteks, opsi dan dasar keputusan](rationale.md).

## Feature design

Saat pemeriksaan layanan tersedia di M2, pemilik ERP adalah penanggung jawab aplikasi dengan izin eksplisit pada environment tujuan. Hak deploy saja tidak memberi hak menulis bukti skema atau mengubah pemeriksaan. Uji dua izin ini secara terpisah pada matriks B03 dan ulangi terhadap API nyata pada T11. Catat penolakan serta perubahan di audit.

| Peran | Hak default | Pembatasan |
| --- | --- | --- |
| Admin platform | Identitas, kebijakan, node, CA dan pemulihan instalasi | Akses proyek diberikan eksplisit. Aksi darurat memakai alasan dan audit khusus. |
| Pemilik proyek | Anggota, registry, konfigurasi, versi secret dan promosi | Terbatas pada proyek. Tidak dapat mengubah peran global. |
| Developer | Draft, deploy nonproduksi, log teredaksi, permintaan promosi | Tidak bisa mengubah rute atau secret produksi. |
| Operator | Deploy, rollback, scale dan drain pada scope yang diberikan | Drain lintas proyek membutuhkan izin infrastruktur terpisah. |
| Auditor | Baca konfigurasi tersanitasi dan ekspor audit | Tidak bisa melihat nilai secret, log mentah atau memulai mutasi. |

**Kontrak sesi.** GET /api/v1/auth/login menerima return_path lokal opsional. Callback GET /api/v1/auth/callback memverifikasi code dan state lalu mengikat sesi. POST /api/v1/logout mencabut sesi. Simpan actor_id, aksi, resource, UTC, request_id, hasil, alasan dan diff tersanitasi pada setiap mutasi. Izin efektif adalah irisan identitas, role, scope eksplisit dan kebijakan environment.

### Pemilik permintaan otomasi pada P1

Sediakan actor_id manusia yang stabil lintas sesi. Ketika [SCP-0043](../0010-persetujuan-produksi.md) mengaktifkan token otomasi, bedakan identitas token dalam audit dari identitas pemilik yang bertanggung jawab. Pencabutan, perubahan izin atau penonaktifan pemilik mengharuskan pemeriksaan kembali sebelum keputusan dan konsumsi. Uji pengusul yang berganti sesi setelah memakai token miliknya.

**Data model sketch** dan **State transitions**

Aktor unik menurut issuer dan sub. sessions memiliki actor_id, expires_at mengikuti batas sesi IdP, revoked_at opsional. membership per peran, proyek dan environment. audit_events hanya bertambah.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/session | GET | cookie, konteks proyek | actor_id, izin efektif, masa berlaku | Admin platform tidak mendapat akses proyek otomatis. Aksi darurat memerlukan alasan dan audit khusus. | 401 sesi hilang, 403 izin kurang. Jika audit wajib gagal, batalkan mutasi dengan 503. Catat denial terpisah tanpa mengesahkan aksi. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /api/v1/session | actor_id, izin efektif, masa berlaku | Subjek OIDC, sesi server dan membership aktif. Waktu dari Manager |
| Verifikasi | jejak sesi, stream dan audit lintas proyek | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T11, T12 |

**Key invariants** · Manager menolak URL produksi bagi Developer tanpa izin. Mutasi tanpa CSRF browser, audit atau MFA wajib tidak mengubah data.

**Security model** · Admin platform tidak mendapat akses proyek otomatis. Aksi darurat memerlukan alasan dan audit khusus.

**Failure modes** · 401 sesi hilang, 403 izin kurang. Jika audit wajib gagal, batalkan mutasi dengan 503. Catat denial terpisah tanpa mengesahkan aksi.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan actor_id, izin efektif, masa berlaku sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Selesaikan login admin pertama, ulangi bootstrap lalu bandingkan akses kelima peran melalui REST, CLI dan SSE pada dua proyek.
- AC-2 · Buka URL produksi langsung, hilangkan CSRF dan MFA satu per satu, lalu gagalkan penulisan audit. Bandingkan data sebelum dan sesudah setiap penolakan.
- AC-3 · T11, T12 · Cabut keanggotaan saat SSE aktif. Verifikasi stream berhenti, permintaan ulang ditolak dan audit tersanitasi mencatat aktor serta waktu. Dengan akun lain, pastikan akses sah proyek kedua tetap tersedia.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0001-akses-dan-audit/index.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0010 | Migrasikan sesi, membership dan audit | identitas terhubung ke proyek | AC-1 | 1 |
| B02 | B01 | Hubungkan login dan callback ke sesi | login lab dan bootstrap terkunci | AC-1 | 2 |
| B03 | B02 | Lindungi REST dan stream dengan izin | matriks lima peran dan dua environment | AC-1 | 2 |
| B04 | B03 | Tutup sesi saat akses berubah | stream lama berakhir dan aksi ditolak | AC-2 | 2 |
| B05 | B04 | Uji origin dan kegagalan audit | jejak penolakan tanpa mutasi | AC-2 | 1 |
| B06 | B05 | Verifikasi pencabutan dan dokumentasikan retensi | jejak sesi, stream dan audit lintas proyek | AC-3 | 1 |

## Consequences

**Positive** · Pencabutan hak dapat langsung memutus stream.

**Negative / tradeoffs** · Setiap akses membutuhkan status sesi terkini.

**Neutral** · Keamanan menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan jejak sesi, stream dan audit lintas proyek dalam tinjauan GA dan catatan rilis.
