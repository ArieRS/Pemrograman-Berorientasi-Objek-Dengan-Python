# dip_akibat.py
from dip_langgar import LayananPesanan, Pesanan

# Uji aturan bisnis: status harus berubah menjadi "dikirim".
pesanan = Pesanan("INV-0907", "081200000001")
LayananPesanan().tandai_dikirim(pesanan, "JNE0099")
assert pesanan.status == "dikirim"
print("Uji lulus")
