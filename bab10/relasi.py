# relasi.py
from typing import Protocol


class KebijakanDenda(Protocol):          # antarmuka (kontrak)
    def hitung(self, hari_terlambat: int) -> int: ...


class DendaHarian:                       # realisasi KebijakanDenda
    def __init__(self, tarif: int):
        self.tarif = tarif

    def hitung(self, hari_terlambat: int) -> int:
        return max(hari_terlambat, 0) * self.tarif


class RekapDenda:
    def total(self, kebijakan: KebijakanDenda,   # dependensi
              daftar_hari: list[int]) -> int:
        return sum(kebijakan.hitung(hari) for hari in daftar_hari)


total = RekapDenda().total(DendaHarian(1_000), [0, 3, 10])
print(f"Total denda: Rp{total:,}".replace(",", "."))
