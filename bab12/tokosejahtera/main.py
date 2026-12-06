# tokosejahtera/main.py
from datetime import datetime, timedelta

from .diskon import DiskonKategori, DiskonPersen, DiskonTerbesar
from .inventori import Inventori
from .kasir import Kasir
from .kesalahan import KesalahanToko
from .keranjang import Keranjang
from .model import Produk
from .pembayaran import QRIS, KartuEMoney, Tunai
from .struk import PencetakStruk
from .uang import rupiah

KATALOG = [
    (Produk("BRS05", "Beras Malang 5 kg", 72_500, "sembako"), 20),
    (Produk("MYK01", "Minyak Goreng 1 L", 18_000, "sembako"), 30),
    (Produk("KDP02", "Kopi Dampit 200 g", 32_000, "kopi"), 12),
    (Produk("KRP01", "Keripik Tempe Sanan", 15_000, "camilan"), 8),
    (Produk("APL01", "Apel Batu 1 kg", 28_000, "buah"), 3),
]


class JamSimulasi:
    """Jam palsu yang maju 7 menit setiap kali dipanggil."""

    def __init__(self, mulai: datetime):
        self._sekarang = mulai

    def __call__(self) -> datetime:
        self._sekarang += timedelta(minutes=7)
        return self._sekarang


def main() -> None:
    inventori = Inventori()
    for produk, jumlah in KATALOG:
        inventori.daftarkan(produk, jumlah)
    produk = {s.produk.kode: s.produk for s in inventori}
    promo = DiskonTerbesar(DiskonPersen(10, minimal_belanja=200_000),
                           DiskonKategori("kopi", 15))
    kasir = Kasir(inventori, promo,
                  jam=JamSimulasi(datetime(2026, 3, 2, 9, 0)))
    struk = PencetakStruk("Toko Sejahtera", "Jl. Kenanga 12, Malang")

    print("== Transaksi 1: belanja bulanan, bayar tunai ==")
    k1 = Keranjang()
    k1.tambah(produk["BRS05"], 2).tambah(produk["MYK01"], 2)
    k1.tambah(produk["KDP02"], 2)
    print(k1)
    print(struk.cetak(kasir.checkout(k1, Tunai(250_000))))

    print("\n== Transaksi 2: apel melebihi stok ==")
    k2 = Keranjang().tambah(produk["APL01"], 5)
    try:
        kasir.checkout(k2, Tunai(200_000))
    except KesalahanToko as galat:
        print(f"Dibatalkan ({type(galat).__name__}): {galat}")

    print("\n== Transaksi 3: saldo e-money kurang, ganti QRIS ==")
    k3 = Keranjang().tambah(produk["KRP01"], 4)
    k3.tambah(produk["KDP02"])
    kartu = KartuEMoney("6032984412345678", saldo=50_000)
    try:
        kasir.checkout(k3, kartu)
    except KesalahanToko as galat:
        print(f"Ditolak ({type(galat).__name__}): {galat}")
        print("Stok keripik tetap:", inventori["KRP01"].jumlah)
        print(struk.cetak(kasir.checkout(k3, QRIS())))

    print("\n== Ringkasan hari ini ==")
    print("Jumlah transaksi:", len(kasir.riwayat))
    print("Total penjualan :", rupiah(kasir.total_penjualan()))
    for stok in inventori.menipis(batas=5):
        print(f"Stok menipis   : {stok.produk.nama} ({stok.jumlah})")


if __name__ == "__main__":
    main()
