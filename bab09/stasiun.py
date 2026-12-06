# stasiun.py
from dataclasses import dataclass


@dataclass
class Stasiun:
    """Data stasiun kereta."""

    kode: str
    nama: str
    kota: str
    ketinggian_mdpl: int
