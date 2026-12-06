# tiket.py
class Tiket:
    def __init__(self, harga_dasar: int):
        self.harga_dasar = harga_dasar

    def harga(self) -> int:
        print("  Tiket       : ambil harga dasar")
        return self.harga_dasar


class TiketKereta(Tiket):
    def harga(self) -> int:
        print("  TiketKereta : tambah biaya pesan Rp7.500")
        return super().harga() + 7_500


class TiketDiskon(Tiket):
    def harga(self) -> int:
        print("  TiketDiskon : potong 20%")
        return super().harga() * 80 // 100


class TiketKeretaDiskon(TiketKereta, TiketDiskon):
    pass


if __name__ == "__main__":
    tiket = TiketKeretaDiskon(120_000)
    print("Harga akhir:", tiket.harga())
    print(", ".join(k.__name__ for k in TiketKeretaDiskon.__mro__))
