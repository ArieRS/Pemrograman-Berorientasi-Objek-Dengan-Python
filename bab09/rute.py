# rute.py
from dataclasses import dataclass


@dataclass(frozen=True)
class Rute:
    asal: str
    tujuan: str


TARIF_RUTE = {Rute("ML", "SGU"): 25_000, Rute("ML", "BL"): 18_000}
