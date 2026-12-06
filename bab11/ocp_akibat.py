# ocp_akibat.py
from ocp_langgar import estimasi, ongkos_kirim
from uang import rupiah

for layanan in ("reguler", "ekspres", "instan"):
    biaya = rupiah(ongkos_kirim(layanan, 4))
    print(f"{layanan:<8} {biaya:>10}  {estimasi(layanan)}")
