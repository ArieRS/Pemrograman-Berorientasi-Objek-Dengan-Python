# srp_akibat.py
from srp_langgar import DATA, LaporanPenjualan

# Permintaan bagian akuntansi: kolom keluaran dipisah titik koma.
LaporanPenjualan.PEMISAH = ";"
print(LaporanPenjualan(DATA).buat())
