# diskon.py
from uang import Uang


class KalkulatorDiskon:
    """Objek yang dapat dipanggil seperti fungsi harga -> harga."""

    def __init__(self, persen: int, maks: Uang | None = None) -> None:
        self.persen = persen
        self.maks = maks
        self.dipakai = 0

    def __call__(self, harga: Uang) -> Uang:
        potongan = Uang(harga.nilai * self.persen // 100)
        if self.maks is not None and potongan > self.maks:
            potongan = self.maks
        self.dipakai += 1
        return harga - potongan

    def __repr__(self) -> str:
        return f"KalkulatorDiskon({self.persen}%, maks={self.maks})"
