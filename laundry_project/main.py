from sistem import SistemLaundry
from order import Orderlaundry
from layanan import GosokLaundry, CuciKering, PaketKilat


def main():
    sistem = SistemLaundry()


    while True:
        print("\n ========= SISTEM LAUNDRY ==========")
        print("1. Order ")
        print("2. cek status")
        print("3. keluar")

        pilihan = input("Pilih Menu: ")

        if pilihan == "1":
            nama = input("Masukkan nama: ")
            try:
                berat = float(input("berat: "))
            except:
                print("masukan menggunakan . bukan ,")
                return

            print("\n Pilihan Menu: ")
            print("1. Gosok ")
            print("2. Cuci kering ")
            print("3. Paket kilat ")

            pilih_layanan = input("pilih layanan: ")

            if pilih_layanan == "1":
                layanan = GosokLaundry()

            elif pilih_layanan == "2":
                layanan = CuciKering()

            elif pilih_layanan == "3":
                layanan = PaketKilat()

            else:
                print("layanan Tidak Valid")
                continue

            order = Orderlaundry(nama,berat,layanan)
            sistem.tambah_order(order)

        # Menu cek Status
        elif pilihan == "2":
            nama = input("masukkan nama: ")
            order = sistem.cek_status(nama)

            if order:
                print("Status: ", order.status)
                print("total Harga: ",order.total_harga())
            else:
                print(" order tidak ditemukan!")


        elif pilihan == "3":
            print("Program selesai yeah.")
            break

        else:
            print("Menu tidak valid")

        
if __name__ == "__main__":
  main()
    