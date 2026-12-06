# tests/test_keranjang_diskon.py
import pytest

from tokosejahtera.diskon import (DiskonKategori, DiskonPersen,
                                  DiskonTerbesar)
from tokosejahtera.keranjang import Keranjang


def test_produk_sama_digabung(kopi):
    keranjang = Keranjang().tambah(kopi).tambah(kopi, 2)
    assert len(keranjang) == 1
    assert kopi in keranjang
    assert keranjang.subtotal == 96_000


@pytest.mark.parametrize("jumlah_kopi, potongan", [
    (3, 0),          # Rp96.000: di bawah minimal belanja
    (4, 12_800),     # Rp128.000: kena 10%
])
def test_diskon_persen_minimal(kopi, jumlah_kopi, potongan):
    keranjang = Keranjang().tambah(kopi, jumlah_kopi)
    diskon = DiskonPersen(10, minimal_belanja=100_000)
    assert diskon.hitung(keranjang).jumlah == potongan


def test_diskon_terbesar_memilih_yang_paling_untung(kopi, gula):
    keranjang = Keranjang().tambah(kopi).tambah(gula)
    promo = DiskonTerbesar(DiskonPersen(5),
                           DiskonKategori("kopi", 15))
    hasil = promo.hitung(keranjang)
    assert hasil.jumlah == 4_800
    assert hasil.keterangan == "Diskon kopi 15%"
