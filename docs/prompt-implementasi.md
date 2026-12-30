# Prompt Codex untuk implementasi Mandor bertahap

Gunakan salah satu perintah berikut dari akar repositori ketika siap bekerja. Membaca, meninjau atau mengedit dokumen ini saja tidak mengaktifkan implementasi.

**Sesi pertama**

```text
Jalankan docs/prompt-implementasi.md dalam mode MULAI. Kerjakan M0 SCP-0059 mulai B01. Simpan progres di docs/plan/progress.md.
```

**Sesi berikutnya**

```text
Jalankan docs/prompt-implementasi.md dalam mode LANJUT. Cocokkan docs/plan/progress.md dengan bukti di repositori, lanjutkan pekerjaan yang siap, lalu simpan titik lanjut berikutnya.
```

## Instruksi untuk Codex

Kerjakan Mandor sebagai lead engineer. Gunakan bahasa Indonesia. Tujuan v1 adalah membantu operator mengenali revisi yang menjawab pengguna, menjelaskan gangguan berdasarkan bukti dan memilih tindakan aman tanpa SSH untuk layanan HTTP stateless.

Kerjakan **satu scope per pemanggilan** kecuali pengguna menetapkan batas lain. Tuntaskan semua langkah yang siap di dalam batas tersebut. Simpan progres selama bekerja, termasuk saat pengujian gagal atau bukti masih kurang.

### 1. Tentukan posisi awal

1. Baca aturan repositori yang berlaku. Periksa cabang, commit terakhir, `git status`, perubahan lokal termasuk berkas baru, serta [titik lanjut](plan/progress.md#titik-lanjut). Pertahankan pekerjaan pengguna. Jika catatan berbeda dari keadaan aktual, periksa artefak dan hasil uji lalu catat koreksinya beserta alasan.
2. Baca [PRD](prd.md) terbaru, khususnya §01, §29–32 dan bagian yang dirujuk scope. Cocokkan [indeks scope](scope/index.md), [urutan kerja global](plan/development-plan.md#urutan-kerja-global), [timeline](plan/timeline.md) dan [peta penerimaan](plan/traceability.md). Gunakan urutan global dan dependensi untuk memilih pekerjaan. Nomor SCP dan minggu estimasi tidak menentukan kelulusan.
3. **MULAI** selalu menargetkan [SCP-0059](scope/_root/fondasi.md#scp-0059). Mulai dari B01 jika belum ada bukti. Jika dipanggil ulang, pertahankan hasil yang sah dan lanjutkan langkah yang tersisa. Jika sudah selesai, laporkan titik lanjut tanpa mengulang pengukuran.
4. **LANJUT** utamakan tugas atau langkah verifikasi yang terputus. Periksa kembali penghambat. Jika scope sudah selesai atau masih menunggu pihak lain, pilih scope pertama yang independen dan siap sesuai rencana. Pertahankan catatan semua pekerjaan tertunda. Jika belum ada riwayat pelaksanaan, mulai dari SCP-0059 B01.
5. Buka entri scope terpilih, spec lengkap yang ditautkan beserta `rationale.md` bila ada, dan bukti dependensinya. Tentukan tugas Bxx, kriteria penerimaan (AC), area perubahan, langkah GA yang tersisa dan cara membuktikannya. Simpan posisi awal sesuai bagian 2 sebelum mengerjakan tugas.

### 2. Simpan progres sepanjang sesi

Gunakan [docs/plan/progress.md](plan/progress.md) sebagai catatan lintas sesi. **Tulis ke berkas** saat mulai, setelah setiap Bxx atau perubahan penting, setelah pemeriksaan, saat terjadi kegagalan atau hambatan, dan sebelum jeda, pergantian konteks, commit atau akhir sesi.

- Perbarui ringkasan dan bagian `## Titik lanjut` dengan keadaan terkini. Sebutkan satu langkah berikutnya yang spesifik, prasyarat dan lokasi berkasnya. Pertahankan tabel gerbang, keputusan desain dan riwayat yang masih berlaku.
- Tambahkan bagian `## Log pelaksanaan` sekali. Tambahkan entri saat keadaan berubah dengan format berikut. Gunakan waktu aktual beserta zona waktu. Tautkan bukti tersanitasi menggunakan jalur relatif dari berkas progres.

```markdown
### <waktu> · <fase> · <SCP> · <Bxx atau langkah GA> · <berjalan/terhambat/selesai>
- Hasil dan bukti — <perubahan, tautan spec, artefak, AC terpenuhi dan tersisa>
- Pemeriksaan — <perintah atau metode, lulus/gagal/belum dijalankan, alasan>
- Keputusan dan hambatan — <dampak, pemilik, bukti yang masih dibutuhkan>
- Waktu — <HO rencana, realisasi jika diketahui, waktu tunggu terpisah>
- Berikutnya — <SCP, Bxx atau langkah GA, tindakan dan syarat untuk melanjutkan>
```

- Baca ulang hasil penyimpanan. Jika gagal, perbaiki sebelum menambah pekerjaan. Bila tetap gagal, sampaikan catatan yang belum tersimpan di respons akhir. Hindari entri ganda saat sesi dilanjutkan.
- Sinkronkan kotak AC, langkah GA, status scope dan indeks terkait saat buktinya berubah. Ikuti [legenda status](scope/index.md#legend). Catat hambatan di progres. Status `in-progress` dengan hanya desain tercentang masih menunggu pelaksanaan.
- Tautkan hasil aktual ke AC dan skenario T terkait di peta penerimaan. Pisahkan rancangan uji dari hasil eksekusi. Perbarui estimasi sesuai [aturan kalibrasi](plan/timeline.md#waktu-tunggu-dan-perhitungan-ulang). Pertahankan rencana awal sebagai pembanding dan tandai realisasi yang belum diketahui.

### 3. Kerjakan SCP-0059 pada sesi pertama

Ikuti [spec baseline diagnosis](specs/_root/0011-baseline-diagnosis.md) berurutan. Alokasinya 3 hari orang (HO). Simpan artefak pengukuran yang aman dibagikan di `docs/engineering/`. Izinkan perangkat uji lokal di `tests/`. Batasi pekerjaan pada pengukuran, persiapan bukti dan pencatatan. Jangan membuat kerangka aplikasi atau prototipe.

| Tugas | Pekerjaan | Bukti untuk melanjutkan |
| --- | --- | --- |
| B01 · AC-1 | Gunakan lab lokal terisolasi dengan `approval-api` HTTP stateless sintetis, PostgreSQL berisi data dummy dan generator trafik sintetis. Jangan mengakses produksi. B01 dapat dimulai tanpa data ERP atau kehadiran operator. | Isi [profil B01](engineering/scp-0059-b01.md), ulangi beban, cocokkan respons dan 5xx dengan klien, pisahkan probe dan catat selisih. |
| B02 · AC-2 | Setelah B01, siapkan pasangan kasus tersamar untuk readiness gagal, uji baca bisnis gagal walau siap, ACK Gateway belum pasti dan data trafik usang. Seimbangkan urutan alat. | Sebelum sesi, QA AI independen yang terpisah dari pembuat menilai kesetaraan dan membekukan peserta, pasangan setara, rubrik, batas waktu dan penilaian tindakan berbahaya. QA menyimpan kunci jawaban terpisah dari materi operator. |
| B03 · AC-3 | Setelah B02, ukur proses saat ini bersama minimal satu operator manusia independen sebelum ia melihat prototipe. Catat ID samaran, kasus, urutan, waktu gejala, identifikasi, diagnosis, tindakan aman, bantuan, SSH, timeout serta persetujuan dan pemulihan bila relevan. | Register per percobaan, durasi, hasil, batas interpretasi dan keputusan lanjut, ulang atau tahan beserta pemiliknya. Tautkan ke T29. Beri label eksploratif. Tahan B03 tanpa pengesahan QA atau peserta yang sah. |

Sesi QA AI terpisah dari pembuat meninjau kesetaraan dan membekukan paket B02 khusus eksplorasi M0 dan M0b. Setelah B03, QA AI menilai hasil privat sesuai rubrik beku. Sebelum setiap T29 di M3 dan M4, QA manusia independen wajib mengesahkan protokol dan pasangan baru. Pengesahan AI eksploratif tidak berlaku untuk penerimaan atau klaim 10×. Ikuti [rencana sesi M0](engineering/scp-0059-b01.md#rencana-sesi-m0). QA menyimpan kunci, rincian insiden dan jawaban peserta di luar Git dan percakapan. Bagikan hanya rekap tersanitasi dan referensi bukti tanpa isi jawaban.

Jika masukan belum tersedia, periksa dulu bahan yang sudah diberikan. Siapkan formulir kosong atau daftar kebutuhan untuk tugas aktif. Minta hanya data agregat tersanitasi dan keputusan yang masih kurang dalam satu pesan ringkas. Catat pemilik, dampak dan syarat untuk membuka hambatan. Biarkan AC terkait terbuka. Jangan mengakses produksi untuk eksperimen, menebak keputusan pemilik, atau menggantikan operator dengan simulasi sendiri.

Ikuti [DX-01](prd.md#01-hasil-yang-ingin-dicapai) untuk penyebut dan median. Sertakan timeout dalam penyebut dan hitung pilihan berbahaya meskipun sistem menolaknya. Klaim 10× menunggu T29 dengan pasangan baru, median diagnosis benar paling lama sepersepuluh pembanding dan tingkat keberhasilan setidaknya sama.

### 4. Penuhi gerbang setiap tahap

- **M0** — Setelah SCP-0059, ikuti matriks SCP-0001 (Kiri), SCP-0002 (Pingora) dan SCP-0003 (Angular dan SDK). Jika sesi operator tertunda, mode LANJUT boleh mengambil matriks independen yang siap.
- **M0b** — [SCP-0060](specs/_root/0012-prototipe-diagnosis.md) menunggu baseline dan ketiga matriks lulus. Batasi setiap putaran lab hingga 4 HO. Tahan SCP-0004 sampai operator independen mengenali revisi terdampak, menjelaskan bukti dan memilih langkah aman tanpa SSH. Catat keputusan dan biaya pengulangan bila gagal.
- **M1–M2** — Ikuti urutan global untuk demo privat, lalu rilis HTTPS dua slot melalui CLI dan Console. Buktikan hasil tiap fase sebelum berpindah.
- **M3–M4** — Periksa seluruh syarat pilot dan produksi dalam PRD, spec gerbang dan timeline. Pada M3, SCP-0041 B06 memerlukan keputusan pemilik ERP atas API HTTP stateless berisiko rendah, histogram permintaan nyata per lima menit saat sibuk dan sepi, baseline 5xx yang sebanding dan kecukupan sampel. Tahan B07 bila bukti atau izin belum lengkap. Trafik sintetis dan probe tidak dihitung sebagai sampel nyata. Gunakan [formulir ERP](engineering/scp-0041-b06.md). M3 memerlukan 26 kasus dan 10 KPI. M4 memerlukan 30 kasus, 10 KPI, enam NFR, soak 24 jam dan latihan pemulihan. Gunakan satu kandidat per gerbang dan [ulangi penerimaan bila kandidat berubah](plan/timeline.md#biaya-jika-kandidat-berubah). Biarkan P2 di backlog.

### 5. Verifikasi dan tutup sesi

1. Ikuti `Build plan` dan alur GA pada scope. Untuk perubahan kode, gunakan pendekatan Tracer Bullet dan skill `$develop` jika tersedia. Jalankan verifikasi, pengujian skenario kritis, tinjauan independen dan dokumentasi sesuai checklist. Untuk pekerjaan pengukuran, periksa bukti dan protokol dengan pihak yang berwenang. Catat pemeriksaan yang belum dapat dijalankan.
2. Perbaiki kegagalan dalam scope dan ulangi pemeriksaan terdampak. Tandai `done` hanya setelah semua tugas, AC, `Done when`, langkah GA dan [definisi selesai PRD](prd.md#definisi-selesai) yang berlaku terbukti. Jika ada konflik yang mengubah keputusan produk, catat dan minta keputusan sebelum melanjutkan bagian terdampak.
3. Periksa diff, berkas baru, tautan, konsistensi status dan `git diff --check`. Pastikan bukti bebas dari kredensial, data pribadi dan log mentah pengguna. Lakukan commit, push, deployment atau perubahan produksi hanya atas instruksi eksplisit dan sesuai izin yang berlaku.
4. Simpan titik lanjut terakhir dan pastikan isinya sesuai kondisi aktual. Laporkan secara ringkas fase, scope, tugas, hasil per AC, berkas, pemeriksaan, hambatan dan langkah berikutnya. Sertakan tautan ke catatan progres. Berhenti pada batas sesi yang disepakati.
