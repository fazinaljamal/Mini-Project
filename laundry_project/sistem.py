from order import Orderlaundry

class SistemLaundry:
    def __init__(self):
        self.daftar_order = []

    def tambah_order(self, order : Orderlaundry):
        self.daftar_order.append(order)

    def cek_status(self , nama : str):
        for order in self.daftar_order:
            if order.nama.lower() == nama.lower():
                return order
        return None
    

        