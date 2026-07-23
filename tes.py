# --- FUNGSI Masing-Masing Menu ---

def cek_genap_ganjil():
    while True:
        angka = int(input("\nMasukkan angka: "))  # input angka dari user
        if angka % 2 == 0:
            print("Angka genap")
        else:
            print("Angka ganjil")
        
        # Validasi pilihan y/n
        while True:
            ulang = input("Apakah ingin mengecek angka lagi? (y/n): ").lower()
            if ulang in ['y', 'n']:
                break  # Keluar dari validasi jika input sudah 'y' atau 'n'
            else:
                print("Pilihan tidak valid. Silakan masukkan y atau n.")

        if ulang == 'n':
            break  # Keluar dari sub-menu dan kembali ke menu utama


def hitung_luas_persegi_panjang():
    while True:
        panjang = int(input("\nMasukkan panjang: "))
        lebar = int(input("Masukkan lebar: "))
        luas = panjang * lebar
        print("Luas persegi panjang adalah:", luas)
        
        # Validasi pilihan y/n
        while True:
            ulang = input("Apakah ingin menghitung luas lagi? (y/n): ").lower()
            if ulang in ['y', 'n']:
                break  # Keluar dari validasi jika input sudah 'y' atau 'n'
            else:
                print("Pilihan tidak valid. Silakan masukkan y atau n.")

        if ulang == 'n':
            break  # Keluar dari sub-menu dan kembali ke menu utama


def tampilkan_menu():
    print("\n=====Menu=====")
    print("1. Cek Angka Genap atau Ganjil")
    print("2. Hitung Luas Persegi Panjang")
    print("3. Keluar")


# --- PROGRAM UTAMA ---

while True:
    tampilkan_menu()
    pilihan = input("Masukkan pilihan (1/2/3): ")

    if pilihan == "1":
        cek_genap_ganjil()

    elif pilihan == "2":
        hitung_luas_persegi_panjang()

    elif pilihan == "3":
        print("Terima kasih telah menggunakan program ini.")
        break  # Menghentikan seluruh program

    else:
        print("Pilihan tidak valid. Silakan pilih 1, 2, atau 3.")