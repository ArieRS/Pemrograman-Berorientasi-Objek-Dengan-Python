# tokosejahtera/pembayaran.py
from abc import ABC, abstractmethod
from dataclasses import dataclass

from .kesalahan import PembayaranGagal
from .uang import rupiah


@dataclass(frozen=True)
class HasilPembayaran:
    metode: str
    dibayar: int
    kembalian: int = 0
    referensi: str = "-"


class MetodePembayaran(ABC):
    nama = "?"

    def bayar(self, tagihan: int) -> HasilPembayaran:
        if tagihan < 0:
            raise ValueError("tagihan tidak boleh negatif")
        return self._proses(tagihan)

    @abstractmethod
    def _proses(self, tagihan: int) -> HasilPembayaran: ...


class Tunai(MetodePembayaran):
    nama = "Tunai"

    def __init__(self, uang_diterima: int):
        self.uang_diterima = uang_diterima

    def _proses(self, tagihan: int) -> HasilPembayaran:
        kurang = tagihan - self.uang_diterima
        if kurang > 0:
            raise PembayaranGagal(f"uang tunai kurang {rupiah(kurang)}")
        return HasilPembayaran(self.nama, self.uang_diterima,
                               kembalian=-kurang)


class KartuEMoney(MetodePembayaran):
    nama = "E-Money"

    def __init__(self, nomor_kartu: str, saldo: int):
        self.nomor_kartu = nomor_kartu
        self.saldo = saldo

    def _proses(self, tagihan: int) -> HasilPembayaran:
        if tagihan > self.saldo:
            raise PembayaranGagal(
                f"saldo e-money {rupiah(self.saldo)} tidak cukup")
        self.saldo -= tagihan
        return HasilPembayaran(self.nama, tagihan,
                               referensi="*" + self.nomor_kartu[-4:])


class QRIS(MetodePembayaran):
    nama = "QRIS"
    _nomor_terakhir = 0          # atribut kelas: penghitung bersama

    def _proses(self, tagihan: int) -> HasilPembayaran:
        QRIS._nomor_terakhir += 1
        referensi = f"QR{QRIS._nomor_terakhir:06d}"
        return HasilPembayaran(self.nama, tagihan, referensi=referensi)
