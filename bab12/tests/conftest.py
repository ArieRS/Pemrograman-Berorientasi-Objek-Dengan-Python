# tests/conftest.py
from datetime import datetime

import pytest

from tokosejahtera.inventori import Inventori
from tokosejahtera.kasir import Kasir
from tokosejahtera.model import Produk


@pytest.fixture
def kopi() -> Produk:
    return Produk("KDP02", "Kopi Dampit 200 g", 32_000, "kopi")


@pytest.fixture
def gula() -> Produk:
    return Produk("GLP01", "Gula Pasir 1 kg", 17_500, "sembako")


@pytest.fixture
def inventori(kopi, gula) -> Inventori:
    inv = Inventori()
    inv.daftarkan(kopi, 10)
    inv.daftarkan(gula, 2)
    return inv


@pytest.fixture
def kasir(inventori) -> Kasir:
    return Kasir(inventori, jam=lambda: datetime(2026, 3, 2, 10, 0))
