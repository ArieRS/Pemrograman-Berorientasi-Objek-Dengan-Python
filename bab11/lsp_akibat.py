# lsp_akibat.py
from datetime import date

from lsp_langgar import Rekening, RekeningDeposito


def autodebet_iuran(daftar: list[Rekening], iuran: int) -> None:
    for rek in daftar:
        if rek.saldo >= iuran:         # cukup menurut kontrak Rekening
            rek.tarik(iuran)
            print(f"{rek.pemilik}: iuran terbayar")
        else:
            print(f"{rek.pemilik}: saldo kurang, ditunda")


autodebet_iuran([
    Rekening("Sari", 500_000),
    Rekening("Joko", 20_000),
    RekeningDeposito("Wati", 10_000_000, date(2031, 6, 30)),
], iuran=150_000)
