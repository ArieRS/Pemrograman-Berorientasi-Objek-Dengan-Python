# isp_langgar.py
from abc import ABC, abstractmethod

from uang import rupiah


class KanalPembayaran(ABC):
    @abstractmethod
    def bayar(self, jumlah: int) -> str: ...

    @abstractmethod
    def refund(self, jumlah: int) -> str: ...

    @abstractmethod
    def cicilan(self, jumlah: int, bulan: int) -> int: ...


class KartuKredit(KanalPembayaran):
    def bayar(self, jumlah: int) -> str:
        return f"Kartu didebit {rupiah(jumlah)}"

    def refund(self, jumlah: int) -> str:
        return f"{rupiah(jumlah)} dikembalikan ke kartu"

    def cicilan(self, jumlah: int, bulan: int) -> int:
        return jumlah // bulan


class Tunai(KanalPembayaran):
    def bayar(self, jumlah: int) -> str:
        return f"Diterima tunai {rupiah(jumlah)}"

    def refund(self, jumlah: int) -> str:
        raise NotImplementedError("tunai tidak punya refund otomatis")

    def cicilan(self, jumlah: int, bulan: int) -> int:
        raise NotImplementedError("tunai tidak dapat dicicil")
