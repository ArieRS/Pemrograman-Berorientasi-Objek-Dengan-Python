# pesanan_tiket.py
from dataclasses import dataclass, field
from typing import ClassVar


def rupiah(nilai: int) -> str:
    return f"Rp{nilai:,}".replace(",", ".")


@dataclass
class PesananTiket:
    TARIF_KELAS: ClassVar[dict[str, int]] = {
        "ekonomi": 75_000, "bisnis": 180_000, "eksekutif": 350_000}

    kereta: str
    asal: str
    tujuan: str
    kelas: str = "ekonomi"
    penumpang: list[str] = field(default_factory=list)
    kode_promo: str = field(default="", repr=False, compare=False)
    tarif: int = field(init=False)

    def __post_init__(self) -> None:
        if self.kelas not in self.TARIF_KELAS:
            raise ValueError(f"Kelas tidak dikenal: {self.kelas!r}")
        self.tarif = self.TARIF_KELAS[self.kelas]

    @property
    def total(self) -> int:
        return self.tarif * len(self.penumpang)
