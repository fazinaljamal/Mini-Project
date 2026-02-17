class LayananLaundry:
    def hitung_harga(self, berat: float)-> int:
        raise NotImplementedError
    
class GosokLaundry(LayananLaundry):
    def hitung_harga(self, berat: float)-> int:
        return int(berat * 5000)
    
class CuciKering(LayananLaundry):
    def hitung_harga(self, berat):
        return int(berat * 7000)
    
class PaketKilat(LayananLaundry):
    def hitung_harga(self, berat):
        return (berat * 10000)

        


