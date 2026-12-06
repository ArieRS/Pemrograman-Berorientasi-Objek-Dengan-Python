# protokol_bayar.py
from typing import Protocol, runtime_checkable


@runtime_checkable
class BisaMembayar(Protocol):
    def bayar(self, jumlah: int) -> str: ...


class Qris:                      # tidak mewarisi BisaMembayar
    def bayar(self, jumlah: int) -> str:
        return "QRIS-7781"


class KuponBelanja:
    def tukar(self, kode: str) -> int:
        return 25_000


def tutup_transaksi(metode: BisaMembayar, total: int) -> str:
    return metode.bayar(total)


if __name__ == "__main__":
    print(tutup_transaksi(Qris(), 87_500))
    print(isinstance(Qris(), BisaMembayar))
    print(isinstance(KuponBelanja(), BisaMembayar))
