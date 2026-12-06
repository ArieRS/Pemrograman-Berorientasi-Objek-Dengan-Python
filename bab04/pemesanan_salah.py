# pemesanan_salah.py
class Pemesanan:
    def __init__(self, kode, penumpang=[]):
        self.kode = kode
        self.penumpang = penumpang

    def tambah_penumpang(self, nama):
        self.penumpang.append(nama)
