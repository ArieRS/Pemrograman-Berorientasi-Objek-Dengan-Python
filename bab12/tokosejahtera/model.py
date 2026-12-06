# tokosejahtera/model.py
from dataclasses import dataclass

from .kesalahan import StokTidakCukup


@dataclass(frozen=True, slots=True)
class Produk:
    kode: str
    nama: str
    harga: int
    kategori: str = "umum"

    def __post_init__(self) -> None:
        if self.harga <= 0:
            raise ValueError(f"harga {self.nama} harus positif")


class StokProduk:
    """Satu produk beserta jumlahnya di gudang toko."""

    def __init__(self, produk: Produk, jumlah: int = 0):
        self.produk = produk
        self.jumlah = jumlah          # melewati setter

    @property
    def jumlah(self) -> int:
        return self._jumlah

    @jumlah.setter
    def jumlah(self, nilai: int) -> None:
        if not isinstance(nilai, int) or nilai < 0:
            raise ValueError(f"stok tidak sah: {nilai!r}")
        self._jumlah = nilai

    def ambil(self, banyak: int) -> None:
        if banyak > self._jumlah:
            raise StokTidakCukup(self.produk.nama, banyak,
                                 self._jumlah)
        self.jumlah -= banyak

    def __repr__(self) -> str:
        return f"StokProduk({self.produk.kode!r}, jumlah={self.jumlah})"
