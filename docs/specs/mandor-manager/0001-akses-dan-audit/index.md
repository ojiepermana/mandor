# 0001. Membatasi sesi dan perubahan sesuai peran

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Memberi admin pertama akses terlacak dan melindungi proyek lain. OIDC terpusat dengan pemeriksaan izin setiap aksi menjadi pendekatan yang diusulkan. Pencabutan hak dapat langsung memutus stream.

[SCP-0011](../../../scope/mandor-manager/scope.md#scp-0011) · M1 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../../prd.md) · 06, 18, NODE-01, IAM-01, IAM-02, IAM-04  
Prasyarat teknis · [SCP-0010](../../mandor/0001-instalasi-lokal.md).  
Area sasaran · `crates/mandor-manager/`, `apps/mandor-console/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Requirements

**User stories**

Sebagai pengelola akses, saya ingin membatasi sesi dan perubahan sesuai peran. Saya perlu memberi admin pertama akses terlacak dan melindungi proyek lain.

**Acceptance criteria**

- **AC-1**: Admin pertama menutup bootstrap. Login, perubahan peran dan logout memperbarui akses REST, CLI serta SSE pada dua proyek.
- **AC-2**: Developer tanpa izin produksi ditolak walau memakai URL langsung. Mutasi tanpa CSRF, audit atau MFA wajib tidak terjadi.
- **AC-3**: Mutasi tanpa izin atau tanpa audit tertolak dan pencabutan akses menutup sesi serta stream aktif.

## Decision

**Chosen option**: Option 1, OIDC terpusat dengan pemeriksaan izin setiap aksi. (basis: PRD 06, 18, NODE-01, IAM-01)

Manager menangani Authorization Code dengan PKCE melalui browser. Verifikasi issuer, audience, state, nonce dan bukti MFA dari klaim yang dipetakan IdP sebelum akses produksi. Sesi server memakai cookie Secure, HttpOnly, SameSite=Lax. Mutasi browser membutuhkan origin admin persis serta token CSRF terkait sesi. Putar ID saat login, cabut sesi dan stream pada logout atau perubahan membership. Cegah penghapusan admin terakhir. Batasi laju login per asal dan aktor. Profil lab menyimpan issuer, client_id, redirect_uri, grup admin, referensi kunci dan pemetaan MFA. Sebelum secret nyata, Keamanan mengesahkan IdP, penyimpan kunci, pelaksana pemulihan dan retensi.

## Rationale

[Konteks, opsi dan dasar keputusan](rationale.md).

## Feature design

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
| Verifikasi | prosedur admin dan retensi | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T11, T12 |

**Key invariants** · Developer tanpa izin produksi ditolak walau memakai URL langsung. Mutasi tanpa CSRF, audit atau MFA wajib tidak terjadi.

**Security model** · Admin platform tidak mendapat akses proyek otomatis. Aksi darurat memerlukan alasan dan audit khusus.

**Failure modes** · 401 sesi hilang, 403 izin kurang. Jika audit wajib gagal, batalkan mutasi dengan 503. Catat denial terpisah tanpa mengesahkan aksi.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan actor_id, izin efektif, masa berlaku sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Migrasikan sesi, membership dan audit. Periksa identitas terhubung ke proyek.
- AC-2 · Cabut izin di tengah stream dan gagalkan penyimpanan audit pada percobaan berikutnya.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T11, T12. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0001-akses-dan-audit/index.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0010 | Migrasikan sesi, membership dan audit | identitas terhubung ke proyek | AC-1 | 1 |
| B02 | B01 | Hubungkan login dan callback ke sesi | login lab dan bootstrap terkunci | AC-1 | 2 |
| B03 | B02 | Lindungi REST dan stream dengan izin | matriks lima peran dan dua environment | AC-1 | 2 |
| B04 | B03 | Tutup sesi saat akses berubah | stream lama berakhir dan aksi ditolak | AC-2 | 2 |
| B05 | B04 | Uji origin dan kegagalan audit | jejak penolakan tanpa mutasi | AC-2 | 1 |
| B06 | B05 | Tinjau batas akses dan panduan pemulihan | prosedur admin dan retensi | AC-3 | 1 |

## Consequences

**Positive** · Pencabutan hak dapat langsung memutus stream.

**Negative / tradeoffs** · Setiap akses membutuhkan status sesi terkini.

**Neutral** · Keamanan menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan prosedur admin dan retensi dalam tinjauan GA dan catatan rilis.
