# lsp_langgar.py
from datetime import date


class PenarikanDitolak(Exception):
    pass


class Rekening:
    def __init__(self, pemilik: str, saldo: int = 0) -> None:
        self.pemilik = pemilik
        self.saldo = saldo

    def tarik(self, jumlah: int) -> None:
        """Kontrak: selalu berhasil bila jumlah <= saldo."""
        if jumlah > self.saldo:
            raise PenarikanDitolak("saldo tidak cukup")
        self.saldo -= jumlah


class RekeningDeposito(Rekening):
    def __init__(self, pemilik: str, saldo: int,
                 jatuh_tempo: date) -> None:
        super().__init__(pemilik, saldo)
        self.jatuh_tempo = jatuh_tempo

    def tarik(self, jumlah: int) -> None:
        if date.today() < self.jatuh_tempo:     # syarat tambahan
            raise PenarikanDitolak("deposito belum jatuh tempo")
        super().tarik(jumlah)
