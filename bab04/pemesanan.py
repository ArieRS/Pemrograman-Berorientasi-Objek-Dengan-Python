# pemesanan.py
class Pemesanan:
    def __init__(self, kode, penumpang=None):
        self.kode = kode
        if penumpang is None:
            self.penumpang = []
        else:
            self.penumpang = list(penumpang)

    def tambah_penumpang(self, nama):
        self.penumpang.append(nama)
