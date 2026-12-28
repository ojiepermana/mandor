# SCP-0059 · Persiapan lab

## B01 · Bukti AC-1

Pada 28 Desember 2026, sesi pengembang dev59lab menjalankan dua putaran pada Docker kiri Linux arm64. [Profil dan hasil](../../../engineering/scp-0059-b01.md) · [Prosedur](../../../../tests/contract/baseline/README.md) · [Agregat](../../../../tests/contract/baseline/evidence.json).

| Pemeriksaan | Hasil |
| --- | --- |
| `python3 tests/contract/baseline/lab.py --save tests/contract/baseline/evidence.json` | Keluar 0. Durasi 300001 dan 300002 ms. Masing-masing 950 respons 200, 50 respons 503 terkontrol dan 30 probe 200. |
| Audit terpisah | Leader mencocokkan identitas image, jadwal tanpa tumpang tindih, latensi, permintaan dan respons dengan dua penghitung layanan. Masing-masing jaringan internal memiliki tiga anggota, penyimpanan tmpfs dan tidak ada port terbit. |
| Tinjauan teknis | audit59lab meninjau sumber Sol secara terpisah dengan rute Astra. Pemeriksaan endpoint, pembersihan saat interupsi dan pembacaan skrip sekali ditambahkan setelah pengukuran dimulai. Tinjauan ulang menyetujui AC-1. |

Kedua putaran menggunakan skrip HTTP dan generator yang sama. Pada putaran kedua, Node memperingatkan sekali tentang sisa waktu tunggu negatif yang dibulatkan menjadi 1 ms. Tidak ada respons di luar jendela atau hilang. Skrip pengendali versi akhir diuji singkat secara terpisah. Dua putaran penuh menggunakan pengendali awal sebagaimana dicatat dalam prosedur.

Pemeriksaan teknis ini tidak menutup tahap GA, membuktikan manfaat 10× atau memvalidasi trafik ERP.

Sesi penguji smoke59lab menjalankan `python3 -B tests/contract/baseline/test_lab.py` (4/4) dan `python3 -B tests/contract/baseline/lab.py --smoke` (6.001 ms). Keduanya keluar 0. Sebanyak 20 respons sintetis dan dua probe cocok, termasuk satu 503. Tidak ada kontainer, jaringan atau volume berlabel lab yang tertinggal.
