# srp_main.py
from srp_langgar import DATA
from srp_rapi import PembacaCsv, PenulisCsv, hitung_omzet

data = PembacaCsv(pemisah=",").baca(DATA)
omzet = hitung_omzet(data)
print(PenulisCsv(pemisah=";").tulis(omzet))
print(hitung_omzet(data[:1]))      # perhitungan dapat diuji sendiri
