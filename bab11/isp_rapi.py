# isp_rapi.py
from typing import Protocol, runtime_checkable

from uang import rupiah


class BisaBayar(Protocol):
    def bayar(self, jumlah: int) -> str: ...


class BisaRefund(Protocol):
    def refund(self, jumlah: int) -> str: ...


@runtime_checkable
class BisaCicil(Protocol):
    def cicilan(self, jumlah: int, bulan: int) -> int: ...


class Tunai:
    def bayar(self, jumlah: int) -> str:
        return f"Diterima tunai {rupiah(jumlah)}"


class Qris:
    def bayar(self, jumlah: int) -> str:
        return f"QRIS dibayar {rupiah(jumlah)}"

    def refund(self, jumlah: int) -> str:
        return f"{rupiah(jumlah)} dikembalikan ke dompet digital"


class KartuKredit:
    def bayar(self, jumlah: int) -> str:
        return f"Kartu didebit {rupiah(jumlah)}"

    def refund(self, jumlah: int) -> str:
        return f"{rupiah(jumlah)} dikembalikan ke kartu"

    def cicilan(self, jumlah: int, bulan: int) -> int:
        return jumlah // bulan
