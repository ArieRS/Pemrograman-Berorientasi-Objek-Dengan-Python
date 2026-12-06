# tests/test_kasir.py
import pytest

from tokosejahtera.kesalahan import (KeranjangKosong, PembayaranGagal,
                                     StokTidakCukup)
from tokosejahtera.keranjang import Keranjang
from tokosejahtera.pembayaran import KartuEMoney, Tunai


def test_checkout_berhasil(kasir, inventori, kopi):
    trx = kasir.checkout(Keranjang().tambah(kopi, 3), Tunai(100_000))
    assert trx.total == 96_000
    assert trx.pembayaran.kembalian == 4_000
    assert inventori["KDP02"].jumlah == 7


def test_stok_kurang_tidak_memotong_saldo(kasir, inventori, gula):
    kartu = KartuEMoney("6032000011112222", saldo=500_000)
    with pytest.raises(StokTidakCukup):
        kasir.checkout(Keranjang().tambah(gula, 5), kartu)
    assert kartu.saldo == 500_000
    assert inventori["GLP01"].jumlah == 2


def test_pembayaran_gagal_tidak_mengurangi_stok(kasir, inventori,
                                                 kopi):
    keranjang = Keranjang().tambah(kopi, 2)
    with pytest.raises(PembayaranGagal):
        kasir.checkout(keranjang, Tunai(10_000))
    assert inventori["KDP02"].jumlah == 10
    assert len(keranjang) == 1          # keranjang masih utuh
    assert kasir.riwayat == ()


def test_keranjang_kosong_ditolak(kasir):
    with pytest.raises(KeranjangKosong):
        kasir.checkout(Keranjang(), Tunai(0))
