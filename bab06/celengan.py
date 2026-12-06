# celengan.py
from uang import Uang


class Celengan:
    """Wadah setoran yang dapat diubah di tempat."""

    def __init__(self) -> None:
        self.setoran: list[Uang] = []

    def __iadd__(self, jumlah: object) -> "Celengan":
        if not isinstance(jumlah, Uang):
            return NotImplemented
        self.setoran.append(jumlah)
        return self                    # wajib mengembalikan self

    @property
    def total(self) -> Uang:
        return sum(self.setoran, Uang(0))
