# menu_gaya_java.py
class MenuWarung:
    def __init__(self, nama, harga):
        self.nama = nama
        self.set_harga(harga)

    def get_harga(self):
        return self._harga

    def set_harga(self, nilai):
        if nilai < 1_000:
            raise ValueError("Harga minimal Rp1.000")
        self._harga = nilai
