def pesan_makanan_minuman():
    """
    Program pemesanan makanan dan minuman sederhana menggunakan
    struktur kontrol if-elif-else yang mensimulasikan switch case.
    """

    print("=== MENU MAKANAN & MINUMAN ===")
    print("1. Nasi Goreng   - Rp 20.000")
    print("2. Mie Ayam      - Rp 18.000")
    print("3. Kopi Susu    - Rp 15.000")
    print("4. Teh Es       - Rp 10.000")
    print("-------------------------------")

    try:
        pilihan = int(input("Masukkan pilihan Anda (1-4): "))

        # Mensimulasikan switch case menggunakan if-elif-else
        if pilihan == 1:
            nama_item = "Nasi Goreng"
            harga = 20000
            print(f"\nAnda memilih {nama_item}. Harga: Rp {harga:,}")
        elif pilihan == 2:
            nama_item = "Mie Ayam"
            harga = 18000
            print(f"\nAnda memilih {nama_item}. Harga: Rp {harga:,}")
        elif pilihan == 3:
            nama_item = "Kopi Susu"
            harga = 15000
            print(f"\nAnda memilih {nama_item}. Harga: Rp {harga:,}")
        elif pilihan == 4:
            nama_item = "Teh Es"
            harga = 10000
            print(f"\nAnda memilih {nama_item}. Harga: Rp {harga:,}")
        else:
            print("\nPilihan tidak valid. Mohon masukkan angka 1-4.")
            # Anda bisa menambahkan logika lain di sini jika pilihan tidak valid,
            # misalnya meminta input ulang.

    except ValueError:
        print("\nInput tidak valid. Harap masukkan hanya angka.")

# Panggil fungsi untuk menjalankan program
if __name__ == "__main__":
    pesan_makanan_minuman()
