from layanan import LayananLaundry

class Orderlaundry:
    def __init__(self, nama: str , berat: float, layanan: LayananLaundry):
        self.nama = nama
        self.berat = berat
        self.layanan = layanan
        self.__status = "diterima"

    @property
    def status(self):
        return self.__status

    def Update_Status(self, status_baru : str) -> None:
        self.__status = status_baru

    def total_harga(self):
        return self.layanan.hitung_harga(self.berat)

