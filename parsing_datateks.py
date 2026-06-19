import os

def clear_screen():
    #Fungsi untuk membersihkan layar terminal
    os.system('cls' if os.name == 'nt' else 'clear')


# Cetak identitas terlebih dahulu
print("=============================")
print("Nama : Indira Suci Fitriani")
print("NIM  : 552010125006")
print("=============================\n")

# LATIHAN 1 - MEMBACA DAN PARSING FILE
def baca_file(nama_file):
    data = {}

    try:  # Jika file ditemukan (BENAR)
        with open(nama_file, "r") as file:
            for baris in file:
                nim, nilai = baris.strip().split(",")
                data[nim] = float(nilai)

        return data

    except FileNotFoundError:  # Jika file tidak ditemukan (SALAH)
        print("File tidak ditemukan.")
        return {}

# LATIHAN 2 - MENGHITUNG RATA-RATA
def hitung_rata(data):
    if len(data) == 0:
        return 0
    return sum(data.values()) / len(data)

# LATIHAN 3 - MENYIMPAN HASIL KE FILE
def simpan_hasil(nama_file, rata):
    with open(nama_file, "w") as file:
        file.write(f"Rata-rata nilai: {rata}\n")

# INTEGRASI PROGRAM
def main():
    nama_file = input("Masukkan nama file: ")
    data = baca_file(nama_file)

    if data:
        print("Data:", data)
    rata = hitung_rata(data)
    print("Rata-rata:", rata)
    simpan_hasil("hasil.txt", rata)
    print("Hasil disimpan di hasil.txt")

main()