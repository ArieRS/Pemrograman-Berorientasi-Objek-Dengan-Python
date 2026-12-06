# ocp_rapi.py
from abc import ABC, abstractmethod

from uang import rupiah


class LayananKirim(ABC):
    nama = "?"

    @abstractmethod
    def ongkos(self, berat_kg: int) -> int: ...

    @abstractmethod
    def estimasi(self) -> str: ...


class Reguler(LayananKirim):
    nama = "reguler"

    def ongkos(self, berat_kg: int) -> int:
        return 9_000 * berat_kg

    def estimasi(self) -> str:
        return "2-3 hari"


class Ekspres(LayananKirim):
    nama = "ekspres"

    def ongkos(self, berat_kg: int) -> int:
        return 15_000 * berat_kg + 5_000

    def estimasi(self) -> str:
        return "1 hari"


def ringkasan(layanan: LayananKirim, berat_kg: int) -> str:
    biaya = rupiah(layanan.ongkos(berat_kg))
    return f"{layanan.nama:<8} {biaya:>10}  {layanan.estimasi()}"
