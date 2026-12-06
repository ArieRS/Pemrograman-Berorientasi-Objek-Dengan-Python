# tokosejahtera/transaksi.py
from dataclasses import dataclass
from datetime import datetime

from .diskon import Potongan
from .keranjang import ItemKeranjang
from .pembayaran import HasilPembayaran


@dataclass(frozen=True)
class Transaksi:
    nomor: str
    waktu: datetime
    item: tuple[ItemKeranjang, ...]
    subtotal: int
    potongan: Potongan
    pembayaran: HasilPembayaran

    @property
    def total(self) -> int:
        return self.subtotal - self.potongan.jumlah
