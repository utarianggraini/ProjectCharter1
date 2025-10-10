# Aplikasi Manajemen Data Debitur

Hai! Ini adalah aplikasi sederhana untuk membantu kamu mengelola data calon debitur. Dengan aplikasi ini, kamu bisa menambahkan data baru, melihat daftar debitur, mengupdate, menghapus, memfilter berdasarkan skor risiko, dan juga mengekspor data ke file PDF.

Fitur utama:
- Menambah data debitur baru dengan validasi input NIK dan data keuangan.
- Tampilkan semua data dalam tabel yang rapi dan jelas.
- Update penghasilan dan pengeluaran berdasarkan ID debitur.
- Hapus data debitur yang sudah nggak diperlukan.
- Filter data berdasarkan skor risiko: Low, Medium, High.
- Export data lengkap ke file PDF yang siap cetak atau disimpan.

Cara pakai:
1. Pastikan Python versi 3 ke atas sudah terinstall di komputer kamu.
2. Install library yang dibutuhkan dengan perintah:
   pip install prettytable reportlab
3. Jalankan program lewat terminal dengan:
   python nama_file.py
4. Ikuti petunjuk menu yang muncul, masukkan pilihan sesuai yang ingin dikerjakan.

Data disimpan dalam bentuk list yang berisi dictionary seperti ini:

{
  "id": "D001",
  "nama": "Andi",
  "nik": "3201234567890001",
  "pekerjaan": "Karyawan",
  "penghasilan": 8000000,
  "pengeluaran": 4000000,
  "pinjaman": 50000000,
  "tenor": 24,
  "bunga": 10,
  "skor_risiko": "Medium"
}

Library yang digunakan:
- prettytable: untuk menampilkan tabel di terminal dengan rapi.
- reportlab: untuk membuat file PDF.

Lisensi:
Program ini open source, kamu bebas gunakan dan modifikasi sesuai kebutuhan.

Kontribusi:
Ingin memperbaiki atau menambah fitur? Silakan fork repository dan kirim pull request.

Terima kasih sudah melihat aplikasi ini!
