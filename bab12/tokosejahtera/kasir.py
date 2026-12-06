# tokosejahtera/kasir.py
from collections.abc import Callable
from dataclasses import replace
from datetime import datetime

from .diskon import StrategiDiskon, TanpaDiskon
from .inventori import Inventori
from .kesalahan import KeranjangKosong
from .keranjang import Keranjang
from .pembayaran import MetodePembayaran
from .transaksi import Transaksi


class Kasir:
    def __init__(self, inventori: Inventori,
                 diskon: StrategiDiskon | None = None,
                 jam: Callable[[], datetime] = datetime.now):
        self._inventori = inventori
        self.diskon = diskon or TanpaDiskon()
        self._jam = jam
        self._riwayat: list[Transaksi] = []

    def checkout(self, keranjang: Keranjang,
                 metode: MetodePembayaran) -> Transaksi:
        if not keranjang:
            raise KeranjangKosong("keranjang masih kosong")
        for item in keranjang:                      # 1. cek stok
            self._inventori.pastikan_tersedia(item.produk.kode,
                                              item.jumlah)
        subtotal = keranjang.subtotal               # 2. diskon
        potongan = self.diskon.hitung(keranjang)
        if potongan.jumlah > subtotal:
            potongan = replace(potongan, jumlah=subtotal)
        hasil = metode.bayar(subtotal - potongan.jumlah)  # 3. bayar
        for item in keranjang:                      # 4. stok keluar
            self._inventori.keluarkan(item.produk.kode, item.jumlah)
        transaksi = Transaksi(                      # 5. catat
            nomor=f"TRX-{len(self._riwayat) + 1:04d}",
            waktu=self._jam(),
            item=tuple(replace(item) for item in keranjang),
            subtotal=subtotal, potongan=potongan, pembayaran=hasil)
        self._riwayat.append(transaksi)
        keranjang.kosongkan()
        return transaksi

    @property
    def riwayat(self) -> tuple[Transaksi, ...]:
        return tuple(self._riwayat)

    def total_penjualan(self) -> int:
        return sum(t.total for t in self._riwayat)
