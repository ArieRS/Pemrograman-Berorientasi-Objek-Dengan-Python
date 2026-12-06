# keranjang_rapuh.py
class Keranjang:
    def __init__(self):
        self.isi = []

    def tambah(self, barang: str) -> None:
        self.isi.append(barang)

    def tambah_banyak(self, daftar: list[str]) -> None:
        for barang in daftar:
            self.tambah(barang)


class KeranjangTercatat(Keranjang):
    def __init__(self):
        super().__init__()
        self.jumlah_masuk = 0

    def tambah(self, barang: str) -> None:
        self.jumlah_masuk += 1
        super().tambah(barang)

    def tambah_banyak(self, daftar: list[str]) -> None:
        self.jumlah_masuk += len(daftar)
        super().tambah_banyak(daftar)


k = KeranjangTercatat()
k.tambah("gula aren")
k.tambah_banyak(["teh tubruk", "kopi Dampit"])
print(len(k.isi), "barang di keranjang, tercatat", k.jumlah_masuk)
