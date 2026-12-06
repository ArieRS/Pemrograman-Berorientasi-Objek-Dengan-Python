# tokosejahtera/struk.py
from .transaksi import Transaksi
from .uang import rupiah


class PencetakStruk:
    def __init__(self, nama_toko: str, alamat: str, lebar: int = 40):
        self.nama_toko = nama_toko
        self.alamat = alamat
        self.lebar = lebar

    def _tengah(self, teks: str) -> str:
        return teks.center(self.lebar).rstrip()

    def _baris(self, kiri: str, kanan: str) -> str:
        ruang = self.lebar - len(kanan) - 1     # minimal satu spasi
        return f"{kiri[:ruang]:<{ruang}} {kanan}"

    def cetak(self, trx: Transaksi) -> str:
        garis = "-" * self.lebar
        hasil = [self._tengah(self.nama_toko.upper()),
                 self._tengah(self.alamat), garis,
                 self._baris(trx.nomor, f"{trx.waktu:%d-%m-%Y %H:%M}"),
                 garis]
        for item in trx.item:
            hasil.append(item.produk.nama)
            hasil.append(self._baris(
                f"  {item.jumlah} x {rupiah(item.produk.harga)}",
                rupiah(item.subtotal)))
        hasil += [garis, self._baris("Subtotal", rupiah(trx.subtotal))]
        if trx.potongan.jumlah:
            hasil.append(self._baris(trx.potongan.keterangan,
                                     rupiah(-trx.potongan.jumlah)))
        hasil.append(self._baris("TOTAL", rupiah(trx.total)))
        hasil += self._rincian_bayar(trx)
        hasil += [garis, self._tengah("Terima kasih, sampai jumpa!")]
        return "\n".join(hasil)

    def _rincian_bayar(self, trx: Transaksi) -> list[str]:
        bayar = trx.pembayaran
        label = bayar.metode
        if bayar.referensi != "-":
            label += f" {bayar.referensi}"
        baris = [self._baris(label, rupiah(bayar.dibayar))]
        if bayar.kembalian:
            baris.append(self._baris("Kembalian",
                                     rupiah(bayar.kembalian)))
        return baris
