# SCP-0002 · Mulai kembali dari B01

Pada 28 Desember 2026 pemilik menyetujui lab lokal terisolasi khusus Gateway. Desain pada scope baris 32 dipertahankan. Tidak ada bukti sebelumnya untuk B01 sampai B05, verifikasi, review, tes atau dokumentasi. Tidak ada percobaan gagal yang tercatat untuk scope ini.

Basis 8856c94 pada lab/scp-0002 terpisah dari perubahan lokal scope lain. Kiri menjalankan Linux aarch64 dengan jaringan eksternal dimatikan pada runtime. Profil ini menggantikan Proxmox untuk eksperimen lokal saja. Langkah pertama adalah membuktikan dua nama dan dua identitas backend dari klien lab.
