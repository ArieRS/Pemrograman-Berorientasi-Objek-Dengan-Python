# perluasan_diskon.py
from tokosejahtera.diskon import DiskonPersen, DiskonTerbesar, Potongan
from tokosejahtera.inventori import Inventori
from tokosejahtera.kasir import Kasir
from tokosejahtera.keranjang import Keranjang
from tokosejahtera.model import Produk
from tokosejahtera.pembayaran import QRIS
from tokosejahtera.uang import rupiah


class DiskonGrosir:
    """Potongan per unit bila satu jenis barang dibeli banyak."""

    def __init__(self, minimal_unit: int, potongan_per_unit: int):
        self.minimal_unit = minimal_unit
        self.potongan_per_unit = potongan_per_unit

    def hitung(self, keranjang: Keranjang) -> Potongan:
        jumlah = sum(self.potongan_per_unit * item.jumlah
                     for item in keranjang
                     if item.jumlah >= self.minimal_unit)
        return Potongan(jumlah, f"Grosir >= {self.minimal_unit} unit")


gula = Produk("GLP01", "Gula Pasir 1 kg", 17_500, "sembako")
inventori = Inventori()
inventori.daftarkan(gula, 50)
promo = DiskonTerbesar(DiskonPersen(5), DiskonGrosir(10, 1_000))
kasir = Kasir(inventori, promo)
for banyak in (4, 12):
    trx = kasir.checkout(Keranjang().tambah(gula, banyak), QRIS())
    print(f"{banyak:>2} kg: {trx.potongan.keterangan:<19}"
          f"potongan {rupiah(trx.potongan.jumlah):>8}, "
          f"bayar {rupiah(trx.total)}")
