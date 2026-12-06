# uang.py
from functools import total_ordering


@total_ordering
class Uang:
    """Nilai uang dalam rupiah utuh; tidak dapat diubah."""

    __slots__ = ("_nilai",)

    def __init__(self, nilai: int = 0) -> None:
        if not isinstance(nilai, int):
            raise TypeError("Nilai uang harus bilangan bulat")
        self._nilai = nilai

    @property
    def nilai(self) -> int:
        return self._nilai

    def __repr__(self) -> str:
        return f"Uang({self._nilai})"

    def __str__(self) -> str:
        return f"Rp{self._nilai:,}".replace(",", ".")

    def __format__(self, spek: str) -> str:
        if spek == "jt":
            juta = f"{self._nilai / 1_000_000:.2f}".replace(".", ",")
            return f"Rp{juta} jt"
        return format(str(self), spek)

    # --- kesetaraan, urutan, dan hash ---
    def __eq__(self, lain: object) -> bool:
        if not isinstance(lain, Uang):
            return NotImplemented
        return self._nilai == lain._nilai

    def __lt__(self, lain: object) -> bool:
        if not isinstance(lain, Uang):
            return NotImplemented
        return self._nilai < lain._nilai

    def __hash__(self) -> int:
        return hash(self._nilai)

    # --- aritmetika ---
    def __add__(self, lain: object) -> "Uang":
        if not isinstance(lain, Uang):
            return NotImplemented
        return Uang(self._nilai + lain._nilai)

    def __radd__(self, lain: object) -> "Uang":
        if lain == 0:                  # titik awal sum()
            return self
        return NotImplemented

    def __sub__(self, lain: object) -> "Uang":
        if not isinstance(lain, Uang):
            return NotImplemented
        return Uang(self._nilai - lain._nilai)

    def __mul__(self, faktor: object) -> "Uang":
        if not isinstance(faktor, int):
            return NotImplemented
        return Uang(self._nilai * faktor)

    __rmul__ = __mul__
