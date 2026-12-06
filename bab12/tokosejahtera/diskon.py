# tokosejahtera/diskon.py
from dataclasses import dataclass
from typing import Protocol

from .keranjang import Keranjang


@dataclass(frozen=True)
class Potongan:
    jumlah: int
    keterangan: str


class StrategiDiskon(Protocol):
    def hitung(self, keranjang: Keranjang) -> Potongan: ...


class TanpaDiskon:
    def hitung(self, keranjang: Keranjang) -> Potongan:
        return Potongan(0, "Tanpa diskon")


class DiskonPersen:
    def __init__(self, persen: int, minimal_belanja: int = 0):
        if not 0 < persen <= 100:
            raise ValueError("persen harus 1..100")
        self.persen = persen
        self.minimal_belanja = minimal_belanja

    def hitung(self, keranjang: Keranjang) -> Potongan:
        keterangan = f"Diskon belanja {self.persen}%"
        if keranjang.subtotal < self.minimal_belanja:
            return Potongan(0, keterangan)
        jumlah = keranjang.subtotal * self.persen // 100
        return Potongan(jumlah, keterangan)


class DiskonKategori:
    def __init__(self, kategori: str, persen: int):
        self.kategori = kategori
        self.persen = persen

    def hitung(self, keranjang: Keranjang) -> Potongan:
        dasar = sum(item.subtotal for item in keranjang
                    if item.produk.kategori == self.kategori)
        return Potongan(dasar * self.persen // 100,
                        f"Diskon {self.kategori} {self.persen}%")


class DiskonTerbesar:
    """Memilih potongan terbesar dari beberapa strategi."""

    def __init__(self, *strategi: StrategiDiskon):
        self._strategi = strategi

    def hitung(self, keranjang: Keranjang) -> Potongan:
        return max((s.hitung(keranjang) for s in self._strategi),
                   key=lambda potongan: potongan.jumlah)
