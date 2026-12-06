# srp_langgar.py
class LaporanPenjualan:
    """Membaca CSV, menghitung omzet, dan menulis CSV sekaligus."""

    PEMISAH = ","

    def __init__(self, teks_csv: str) -> None:
        self.teks_csv = teks_csv

    def buat(self) -> str:
        omzet: dict[str, int] = {}
        for baris in self.teks_csv.strip().splitlines():
            produk, jumlah, harga = baris.split(self.PEMISAH)
            omzet[produk] = (omzet.get(produk, 0)
                             + int(jumlah) * int(harga))
        keluaran = [f"produk{self.PEMISAH}omzet"]
        for produk, nilai in omzet.items():
            keluaran.append(f"{produk}{self.PEMISAH}{nilai}")
        return "\n".join(keluaran)


DATA = """\
Keripik tempe,12,15000
Kopi Dampit,5,48000
Keripik tempe,3,15000
"""
