# Alasan keputusan · Menerima pilot satu API ERP berisiko rendah

[Kembali ke spesifikasi](index.md)

## Context

Tim QA menangani bagian ini di `_root`. Mengumpulkan bukti operasi normal dan gagal di Linux sasaran.

Target M3 memerlukan bukti pada batas komponen ini. Satu kandidat lulus 26 kasus P0, 10 KPI dan demo gagal lalu pulih. Pemilik ERP menyetujui pilot setelah bukti pengalihan lengkap.

## Options considered

### Option 1: Penerimaan P0 terukur sebelum pilot terbatas

**Pros**: Keputusan pilot dapat ditelusuri hingga hasil sisi klien. (basis: PRD 01, 02, 29, 30)

**Cons**: Lab, pemilik ERP dan jendela pengalihan diperlukan.

### Option 2: Hanya demonstrasi jalur normal

**Pros**: Memberi umpan balik awal yang cepat. (basis: perbandingan terhadap PRD 01)

**Cons**: Belum memberi bukti kegagalan dan pemulihan.

## Rationale

Waktu rollback hanya mengukur eksekusi setelah persetujuan. T29 menilai keputusan operator dan T30 memisahkan kesulitan instalasi dari waktu rilis. Keduanya menentukan kelulusan pilot.

Hasil dari beberapa kandidat bisa menyembunyikan regresi setelah perbaikan. Satu identitas pada seluruh hasil membuat keputusan dapat diaudit dan mengharuskan pengulangan penuh ketika kandidat berubah.

## References

**Project sources** · [PRD v1.2](../../../prd.md), 01, 02, 29, 30, 31, 32 dan [SCP-0041](../../../scope/_root/operasi.md#scp-0041).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
