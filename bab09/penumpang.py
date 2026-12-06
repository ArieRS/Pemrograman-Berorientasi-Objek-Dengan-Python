# penumpang.py
from dataclasses import dataclass, field


@dataclass(slots=True, kw_only=True)
class Penumpang:
    nama: str
    nik: str = field(repr=False)
    lansia: bool = False
    kursi: str
