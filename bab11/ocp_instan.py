# ocp_instan.py
from ocp_rapi import Ekspres, LayananKirim, Reguler, ringkasan


class Instan(LayananKirim):
    """Layanan baru: tidak ada baris lama yang disunting."""

    nama = "instan"

    def ongkos(self, berat_kg: int) -> int:
        return 25_000 + 2_500 * berat_kg

    def estimasi(self) -> str:
        return "hari ini"


for layanan in (Reguler(), Ekspres(), Instan()):
    print(ringkasan(layanan, 4))
