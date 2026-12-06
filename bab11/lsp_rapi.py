# lsp_rapi.py
from datetime import date

from lsp_langgar import PenarikanDitolak


class Simpanan:
    def __init__(self, pemilik: str, saldo: int = 0) -> None:
        self.pemilik = pemilik
        self.saldo = saldo

    def setor(self, jumlah: int) -> None:
        self.saldo += jumlah


class Tabungan(Simpanan):
    def tarik(self, jumlah: int) -> None:
        if jumlah > self.saldo:
            raise PenarikanDitolak("saldo tidak cukup")
        self.saldo -= jumlah


class Deposito(Simpanan):
    def __init__(self, pemilik: str, saldo: int,
                 jatuh_tempo: date) -> None:
        super().__init__(pemilik, saldo)
        self.jatuh_tempo = jatuh_tempo

    def cairkan(self, tanggal: date) -> int:
        if tanggal < self.jatuh_tempo:
            raise PenarikanDitolak("deposito belum jatuh tempo")
        jumlah, self.saldo = self.saldo, 0
        return jumlah
