# tests/test_model.py
import dataclasses

import pytest

from tokosejahtera.kesalahan import KesalahanToko, StokTidakCukup
from tokosejahtera.model import Produk, StokProduk


def test_harga_harus_positif():
    with pytest.raises(ValueError, match="harus positif"):
        Produk("X01", "Barang Gratis", 0)


def test_produk_tidak_dapat_diubah(kopi):
    with pytest.raises(dataclasses.FrozenInstanceError):
        kopi.harga = 1


def test_stok_negatif_ditolak(kopi):
    with pytest.raises(ValueError):
        StokProduk(kopi, -1)


def test_ambil_melebihi_stok(kopi):
    stok = StokProduk(kopi, 2)
    with pytest.raises(KesalahanToko) as info:
        stok.ambil(3)
    assert isinstance(info.value, StokTidakCukup)
    assert stok.jumlah == 2
