# Aplikasi Manajemen Data Debitur

Hai! Ini adalah aplikasi sederhana untuk membantu kamu mengelola data calon debitur. Dengan aplikasi ini, kamu bisa menambahkan data baru, melihat daftar debitur, mengupdate, menghapus, memfilter berdasarkan skor risiko, dan juga mengekspor data ke file PDF.

**Permasalahan Utama:**

Sebelum aplikasi ini dibuat, ditemukan beberapa masalah umum dalam proses analisis calon debitur:

**1.Input dan pengelolaan data masih manual.**
Banyak data calon debitur dikumpulkan dalam bentuk spreadsheet, sehingga rawan kesalahan dan sulit dikontrol.

**2.Tidak ada sistem validasi otomatis.**
Kesalahan seperti NIK tidak valid atau data keuangan tidak masuk akal (misal penghasilan negatif) sering terjadi.

**3.Sulit menilai risiko kredit secara cepat.**
Perhitungan Debt to Income Ratio sering dilakukan manual, memakan waktu lama, dan tidak konsisten antar-analis.

**4.Tidak ada laporan otomatis.**
Setiap laporan kredit harus dibuat ulang dari awal dalam format Word atau Excel.

**5.Proses update dan penghapusan data tidak terstruktur.**
Sehingga data lama sering tertukar dengan data baru.

Untuk menyelesaikan masalah-masalah di atas, dibuatlah aplikasi Manajemen Data Debitur dengan fitur-fitur yang saling terhubung dalam satu sistem otomatis.

**Tujuan Sistem** Sistem ini dibuat untuk membantu bank atau lembaga keuangan dalam mengelola data calon debitur serta menilai tingkat risiko kredit yang dimiliki setiap nasabah.
Tujuan utama sistem ini adalah memberikan kemudahan bagi analis atau admin dalam mengelola data debitur dan menghasilkan penilaian risiko secara otomatis berdasarkan data keuangan.

**Fitur utama:**
- Menambah data debitur baru dengan validasi input NIK dan data keuangan.
- Tampilkan semua data dalam tabel yang rapi dan jelas.
- Update penghasilan dan pengeluaran berdasarkan ID debitur.
- Hapus data debitur yang sudah nggak diperlukan.
- Filter data berdasarkan skor risiko: Low, Medium, High.
- Export data lengkap ke file PDF yang siap cetak atau disimpan.

**Data yang Dikelola:**
  
  1.Sistem ini mengelola beberapa jenis data utama

  2.Data Debitur/Nasabah – berisi identitas seperti nama, NIK, pekerjaan, dan penghasilan.

  3.Data Keuangan – meliputi pengeluaran, pinjaman, bunga, dan tenor pinjaman.
    Skor Risiko Kredit – hasil dari perhitungan rasio antara pengeluaran dan penghasilan (Debt to Income Ratio), yang dikategorikan menjadi:
    - Low Risk
    - Medium Risk
    - High Risk


**Alur Kerja Sistem:**

**1. Menambah Data Debitur**

1.Admin membuka menu “Tambah Data”.

2.Mengisi form berisi nama, NIK, pekerjaan, penghasilan, dan pengeluaran.

3.Sistem melakukan validasi NIK dan angka input.

4.Sistem otomatis menghitung skor risiko berdasarkan perbandingan pengeluaran dan penghasilan.

5.Data disimpan ke daftar debitur


**2. Melihat dan Memfilter Data**

1.Admin membuka menu “Tampilkan Data”.

2.Semua data debitur muncul dalam tabel rapi.

3.Jika dibutuhkan, admin dapat memilih filter (Low/Medium/High Risk) untuk menampilkan data sesuai kategori risiko.


**3. Mengupdate Data**

1.Admin memilih ID debitur yang ingin diperbarui.

2.Memasukkan nilai penghasilan/pengeluaran baru.

3.Sistem otomatis menghitung ulang skor risiko dan memperbarui tabel utama.


**4. Menghapus Data**

1.Admin memilih ID debitur yang ingin dihapus.

2.Sistem menampilkan konfirmasi “Yakin ingin menghapus data ini?”

3.Jika dikonfirmasi, data dihapus dari sistem.


**5.Mengekspor Data ke PDF**

1.Admin memilih menu “Export ke PDF”.

2.Sistem mengambil semua data debitur dan menyusunnya dalam laporan tabel.

3.File PDF disimpan dengan nama data_debitur.pdf di folder project.

4.Admin dapat langsung membuka atau mengunduh laporan tersebut.


**Manfaat Aplikasi:**

1.Membantu menganalisis risiko kredit calon debitur secara cepat dan akurat.

2.Menyediakan laporan data dalam format rapi dan profesional.

3.Mempermudah admin atau analis kredit dalam memantau dan memperbarui data nasabah.

4.Dapat dijadikan dasar pengembangan menuju sistem penilaian kredit yang lebih kompleks.


**Hasil Output:**

Aplikasi ini menghasilkan **dua jenis output utama**.

Pertama, **output di sistem**, yaitu tampilan data calon debitur dalam tabel rapi berisi informasi seperti nama, NIK, penghasilan, pengeluaran, dan skor risiko yang dihitung otomatis. Setiap tindakan seperti tambah, update, hapus, atau filter akan menampilkan notifikasi status agar pengguna tahu hasil prosesnya.

Kedua, **output dalam bentuk file PDF**, yaitu laporan lengkap semua data debitur yang dapat langsung disimpan, dicetak, atau digunakan untuk pelaporan resmi. File ini bernama data_debitur.pdf dan berisi data identitas, keuangan, serta kategori risiko masing-masing debitur.

Dengan output ini, pengguna dapat memantau, menganalisis, dan mendokumentasikan data calon debitur secara cepat dan tepat.

Terima kasih sudah melihat aplikasi ini!
