# tokosejahtera/keranjang.py
from collections.abc import Iterator
from dataclasses import dataclass

from .model import Produk
from .uang import rupiah


@dataclass
class ItemKeranjang:
    produk: Produk
    jumlah: int

    @property
    def subtotal(self) -> int:
        return self.produk.harga * self.jumlah


class Keranjang:
    def __init__(self) -> None:
        self._item: dict[str, ItemKeranjang] = {}

    def tambah(self, produk: Produk, jumlah: int = 1) -> "Keranjang":
        if jumlah <= 0:
            raise ValueError("jumlah harus lebih dari nol")
        if produk.kode in self._item:
            self._item[produk.kode].jumlah += jumlah
        else:
            self._item[produk.kode] = ItemKeranjang(produk, jumlah)
        return self

    def hapus(self, kode: str) -> None:
        del self._item[kode]

    def kosongkan(self) -> None:
        self._item.clear()

    @property
    def subtotal(self) -> int:
        return sum(item.subtotal for item in self)

    def __len__(self) -> int:
        return len(self._item)

    def __iter__(self) -> Iterator[ItemKeranjang]:
        return iter(self._item.values())

    def __contains__(self, produk: object) -> bool:
        return isinstance(produk, Produk) and produk.kode in self._item

    def __repr__(self) -> str:
        return (f"<Keranjang {len(self)} jenis barang, "
                f"subtotal {rupiah(self.subtotal)}>")
