# tokosejahtera/inventori.py
from collections.abc import Iterator

from .kesalahan import ProdukTidakDikenal, StokTidakCukup
from .model import Produk, StokProduk


class Inventori:
    """Kumpulan StokProduk yang diakses lewat kode produk."""

    def __init__(self) -> None:
        self._stok: dict[str, StokProduk] = {}

    def daftarkan(self, produk: Produk, jumlah: int = 0) -> None:
        self._stok[produk.kode] = StokProduk(produk, jumlah)

    def __getitem__(self, kode: str) -> StokProduk:
        try:
            return self._stok[kode]
        except KeyError:
            raise ProdukTidakDikenal(kode) from None

    def __contains__(self, kode: object) -> bool:
        return kode in self._stok

    def __len__(self) -> int:
        return len(self._stok)

    def __iter__(self) -> Iterator[StokProduk]:
        return iter(self._stok.values())

    def pastikan_tersedia(self, kode: str, jumlah: int) -> None:
        stok = self[kode]
        if jumlah > stok.jumlah:
            raise StokTidakCukup(stok.produk.nama, jumlah, stok.jumlah)

    def keluarkan(self, kode: str, jumlah: int) -> None:
        self[kode].ambil(jumlah)

    def tambah_stok(self, kode: str, jumlah: int) -> None:
        self[kode].jumlah += jumlah

    def menipis(self, batas: int = 5) -> list[StokProduk]:
        return [s for s in self if s.jumlah <= batas]
