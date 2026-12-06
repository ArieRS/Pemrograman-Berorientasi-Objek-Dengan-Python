# menu.py
class MenuWarung:
    def __init__(self, nama: str, harga: int) -> None:
        self.nama = nama
        self.harga = harga        # melewati setter di bawah

    @property
    def harga(self) -> int:
        return self._harga

    @harga.setter
    def harga(self, nilai: int) -> None:
        if not isinstance(nilai, int):
            raise TypeError("Harga harus bilangan bulat")
        if nilai < 1_000 or nilai % 500 != 0:
            raise ValueError("Harga minimal Rp1.000, kelipatan Rp500")
        self._harga = nilai
