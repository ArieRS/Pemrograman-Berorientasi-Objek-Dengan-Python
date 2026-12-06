# dip_main.py
from dip_langgar import Pesanan
from dip_rapi import LayananPesanan, PengirimTiruan

tiruan = PengirimTiruan()
layanan = LayananPesanan(tiruan)
pesanan = Pesanan("INV-0907", "081200000001")
layanan.tandai_dikirim(pesanan, "JNE0099")

assert pesanan.status == "dikirim"
assert tiruan.terkirim == [
    ("081200000001", "Pesanan INV-0907 dikirim, resi JNE0099")]
print("Uji lulus:", tiruan.terkirim[0][1])
