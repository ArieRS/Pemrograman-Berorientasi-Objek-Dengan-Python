# tiket_turunan.py
from dataclasses import dataclass, field


@dataclass
class Tiket:
    kode: str
    harga: int


@dataclass
class TiketPromo(Tiket):
    diskon: int = 0


@dataclass
class TiketWisata(TiketPromo):
    tujuan: str = field(kw_only=True)
