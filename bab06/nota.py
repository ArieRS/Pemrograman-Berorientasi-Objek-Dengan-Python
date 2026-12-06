# nota.py
from contextlib import contextmanager

from uang import Uang


class Nota:
    TARIF_PPN = 11                       # persen

    def __init__(self, subtotal: Uang) -> None:
        self.subtotal = subtotal

    def total(self) -> Uang:
        ppn = Uang(self.subtotal.nilai * self.TARIF_PPN // 100)
        return self.subtotal + ppn


@contextmanager
def tarif_sementara(kelas: type, persen: int):
    lama = kelas.TARIF_PPN
    kelas.TARIF_PPN = persen             # bagian __enter__
    try:
        yield kelas
    finally:
        kelas.TARIF_PPN = lama           # bagian __exit__
