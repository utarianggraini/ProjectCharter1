from prettytable import PrettyTable  # untuk menampilkan tabel data di console
from reportlab.lib.pagesizes import letter  # ukuran halaman PDF dari reportlab
from reportlab.pdfgen import canvas  # untuk membuat PDF
import os  # modul untuk operasi file/OS

# Data dummy calon debitur sebagai contoh awal
data_debitur = [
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
]

# Menambah data debitur baru
def tambah_debitur(data_debitur):
    print("\n=== Tambah Data Debitur ===")
    nama = input("Nama Debitur: ")

    # Validasi NIK agar 16 digit angka dan bukan semua nol
    while True:
        nik = input("NIK: ")
        if len(nik) == 16 and nik.isdigit() and not nik == "0"*16:
            break
        print("NIK harus 16 digit angka dan tidak boleh seluruhnya angka 0! Ulangi input.")

    pekerjaan = input("Pekerjaan: ")

    # Validasi penghasilan dan pengeluaran harus angka dan lebih dari 0
    while True:
        try:
            penghasilan = int(input("Penghasilan: "))
            pengeluaran = int(input("Pengeluaran: "))
            if penghasilan <= 0:
                print("Penghasilan harus lebih dari 0! Ulangi input.")
                continue
            if pengeluaran <= 0:
                print("Pengeluaran harus lebih dari 0! Ulangi input.")
                continue
            break
        except ValueError:
            print("Input harus berupa angka! Ulangi input.")

    # Input pinjaman, tenor, bunga
    try:
        pinjaman = int(input("Jumlah Pinjaman: "))
        tenor = int(input("Tenor (bulan): "))
        bunga = float(input("Bunga (%): "))
    except ValueError:
        print("Input harus berupa angka! Data tidak disimpan.\n")
        return

    # Cek nilai negatif
    if pinjaman < 0 or tenor <= 0 or bunga < 0 or pengeluaran < 0:
        print("Nilai tidak boleh negatif! Data tidak disimpan.\n")
        return

    # Hitung DTI dan tentukan skor risiko
    dti = pengeluaran / penghasilan
    if dti < 0.3: 
        skor = "Low"
    elif dti < 0.6:
        skor = "Medium"
    else:
        skor = "High"

    # Buat ID baru berdasarkan jumlah data
    id_baru = f"D{len(data_debitur)+1:03d}"
    debitur_baru = {
        "id": id_baru,
        "nama": nama,
        "nik": nik,
        "pekerjaan": pekerjaan,
        "penghasilan": penghasilan,
        "pengeluaran": pengeluaran,
        "pinjaman": pinjaman,
        "tenor": tenor,
        "bunga": bunga,
        "skor_risiko": skor
    }
    data_debitur.append(debitur_baru)
    print("Data debitur berhasil ditambahkan!\n")

# Menampilkan semua data debitur
def lihat_data(data_debitur):
    print("\n=== Daftar Data Debitur ===")
    tampilkan_tabel(data_debitur)

# Filter data debitur berdasarkan skor risiko
def filter_skor_risiko(data_debitur):
    skor_dicari = input("Masukkan skor risiko (Low/Medium/High): ").capitalize()
    hasil_filter = [d for d in data_debitur if d["skor_risiko"] == skor_dicari]
    if hasil_filter:
        print(f"\nData Debitur dengan Skor Risiko: {skor_dicari}")
        tampilkan_tabel(hasil_filter)
    else:
        print(f"Tidak ada data dengan skor risiko '{skor_dicari}'.\n")

# Menampilkan data dalam bentuk tabel menggunakan PrettyTable
def tampilkan_tabel(data):
    if not data:
        print("Belum ada data debitur.\n")
        return
    table = PrettyTable()
    table.field_names = ["ID", "Nama", "NIK", "Pekerjaan", "Penghasilan",
                         "Pengeluaran", "Pinjaman", "Tenor", "Bunga (%)",
                         "Skor Risiko", "DTI"]
    for d in data:
        dti = d["pengeluaran"] / d["penghasilan"] if d["penghasilan"] > 0 else 0
        table.add_row([
            d["id"], d["nama"], d["nik"], d["pekerjaan"],
            d["penghasilan"], d["pengeluaran"], d["pinjaman"],
            d["tenor"], d["bunga"], d["skor_risiko"],
            f"{dti:.2f}"
        ])
    print(table)

# Mengupdate penghasilan dan pengeluaran debitur berdasarkan ID
def update_debitur(data_debitur, id_debitur):
    for d in data_debitur:
        if d["id"] == id_debitur:
            try:
                d["penghasilan"] = int(input("Update Penghasilan: "))
                d["pengeluaran"] = int(input("Update Pengeluaran: "))
            except ValueError:
                print("Input harus berupa angka!\n")
                return
            if d["penghasilan"] <= 0:
                print("Penghasilan harus lebih dari 0!\n")
                return
            print("Data berhasil diperbarui!\n")
            return
    print("Debitur tidak ditemukan.\n")

# Menghapus data debitur berdasarkan ID
def hapus_debitur(data_debitur, id_debitur):
    for d in data_debitur:
        if d["id"] == id_debitur:
            data_debitur.remove(d)
            print("Data berhasil dihapus!\n")
            return
    print("Debitur tidak ditemukan.\n")

# Mengexport data debitur ke PDF menggunakan reportlab
def export_pdf(data_debitur, nama_file="data_debitur.pdf"):
    try:
        nama_file = os.path.join(os.path.dirname(__file__), nama_file)  # lokasi file berdasar script
    except NameError:
        nama_file = nama_file
    if not data_debitur:
        print("Tidak ada data untuk diexport.\n")
        return
    c = canvas.Canvas(nama_file, pagesize=letter)
    width, height = letter
    c.setFont("Helvetica-Bold", 14)
    c.drawString(200, height - 50, "DATA DEBITUR")
    c.setFont("Helvetica", 10)
    y = height - 80
    headers = ["ID", "Nama", "NIK", "Pekerjaan", "Penghasilan", "Pengeluaran", "Pinjaman", "Tenor", "Bunga", "Skor Risiko"]
    c.drawString(50, y, " | ".join(headers))
    y -= 20
    for d in data_debitur:
        row = [
            d["id"], d["nama"], d["nik"], d["pekerjaan"],
            str(d["penghasilan"]), str(d["pengeluaran"]),
            str(d["pinjaman"]), str(d["tenor"]),
            str(d["bunga"]), d["skor_risiko"]
        ]
        c.drawString(50, y, " | ".join(row))
        y -= 15
        if y < 50:  # jika posisi mendekati bawah halaman, buat halaman baru
            c.showPage()
            c.setFont("Helvetica", 10)
            y = height - 50
    c.save()
    print(f"Data berhasil diexport ke file {nama_file}\n")
    try:
        os.startfile(nama_file)  # coba buka otomatis jika OS mendukung
    except Exception as e:
        print(f"Gagal membuka file otomatis: {e}")

# Menu utama program
def main():
    while True:
        print("\n===== MENU MANAJEMEN DATA DEBITUR =====")
        print("1. Tambah Debitur")
        print("2. Lihat Semua Data")
        print("3. Update Data")
        print("4. Hapus Data")
        print("5. Filter Berdasarkan Skor Risiko")
        print("6. Export Data ke PDF")
        print("7. Keluar")
        print("=======================================")
        pilihan = input("Pilih menu: ")
        if pilihan == "1":
            tambah_debitur(data_debitur)
        elif pilihan == "2":
            lihat_data(data_debitur)
        elif pilihan == "3":
            id_d = input("Masukkan ID Debitur: ")
            update_debitur(data_debitur, id_d)
        elif pilihan == "4":
            id_d = input("Masukkan ID Debitur: ")
            hapus_debitur(data_debitur, id_d)
        elif pilihan == "5":
            filter_skor_risiko(data_debitur)
        elif pilihan == "6":
            export_pdf(data_debitur)
        elif pilihan == "7":
            print("Terima kasih! Program selesai.")
            break
        else:
            print("Pilihan tidak valid.\n")

# Pastikan program hanya berjalan jika file ini dieksekusi langsung
if __name__ == "__main__":
    main()
