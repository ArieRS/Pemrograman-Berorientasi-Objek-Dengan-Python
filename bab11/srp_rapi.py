# srp_rapi.py
from dataclasses import dataclass


@dataclass(frozen=True)
class Penjualan:
    produk: str
    jumlah: int
    harga: int


class PembacaCsv:
    def __init__(self, pemisah: str = ",") -> None:
        self.pemisah = pemisah

    def baca(self, teks: str) -> list[Penjualan]:
        hasil = []
        for baris in teks.strip().splitlines():
            produk, jumlah, harga = baris.split(self.pemisah)
            hasil.append(Penjualan(produk, int(jumlah), int(harga)))
        return hasil


def hitung_omzet(data: list[Penjualan]) -> dict[str, int]:
    omzet: dict[str, int] = {}
    for p in data:
        omzet[p.produk] = omzet.get(p.produk, 0) + p.jumlah * p.harga
    return omzet


class PenulisCsv:
    def __init__(self, pemisah: str = ",") -> None:
        self.pemisah = pemisah

    def tulis(self, omzet: dict[str, int]) -> str:
        p = self.pemisah
        baris = [f"produk{p}omzet"]
        baris += [f"{nama}{p}{nilai}" for nama, nilai in omzet.items()]
        return "\n".join(baris)
