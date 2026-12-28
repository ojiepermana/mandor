# Alasan keputusan · Memutuskan rilis produksi berdasarkan bukti lengkap

[Kembali ke spesifikasi](index.md)

## Context

Tim QA menangani bagian ini di `_root`. Menyatukan penerimaan, pemulihan, migrasi balik dan artefak versi yang sama.

Target M4 memerlukan bukti pada batas komponen ini. 30 skenario, target kinerja, restore dan pengalihan balik lolos tanpa penghalang rilis terbuka.

## Options considered

### Option 1: Gerbang rilis berbasis kandidat tetap

**Pros**: Seluruh bukti merujuk artefak yang akan diterbitkan. (basis: PRD 02, 27, 29, 30)

**Cons**: Perbaikan kandidat memerlukan pengulangan validasi.

### Option 2: Menggabungkan hasil terakhir tiap fitur

**Pros**: Menghemat waktu uji regresi. (basis: perbandingan terhadap PRD 02)

**Cons**: Komposisi akhir belum pernah diverifikasi.

## Rationale

Hasil diagnosis sensitif terhadap perubahan klien dan kebijakan. Ulangi 10 KPI pada kandidat produksi walau pilot sebelumnya berhasil.

Seluruh bukti merujuk artefak yang akan diterbitkan. Pilihan ini penting pada M4 karena menyatukan penerimaan, pemulihan, migrasi balik dan artefak versi yang sama. Menggabungkan hasil terakhir tiap fitur juga layak dipertimbangkan. Komposisi akhir belum pernah diverifikasi.

## References

**Project sources** · [PRD v1.2](../../../prd.md), 02, 27, 29, 30, 31, 32, MIG-02, UPG-01, REPO-04 dan [SCP-0051](../../../scope/_root/operasi.md#scp-0051).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
