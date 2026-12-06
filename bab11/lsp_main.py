# lsp_main.py
from datetime import date

from lsp_rapi import Deposito, Tabungan
from uang import rupiah

sari = Tabungan("Sari", 500_000)
sari.tarik(150_000)                     # iuran bulan ini
print("Saldo Sari:", rupiah(sari.saldo))

wati = Deposito("Wati", 10_000_000, date(2031, 6, 30))
print("Pencairan:", rupiah(wati.cairkan(date(2031, 7, 1))))
print("Tanpa .tarik():", not hasattr(wati, "tarik"))
