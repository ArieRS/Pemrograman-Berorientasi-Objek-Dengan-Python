# tokosejahtera/kesalahan.py
class KesalahanToko(Exception):
    """Induk semua galat aturan bisnis Toko Sejahtera."""


class ProdukTidakDikenal(KesalahanToko, LookupError):
    def __init__(self, kode: str):
        super().__init__(f"produk {kode!r} tidak terdaftar")
        self.kode = kode


class StokTidakCukup(KesalahanToko):
    def __init__(self, nama: str, diminta: int, tersedia: int):
        super().__init__(
            f"stok {nama} tinggal {tersedia}, diminta {diminta}")
        self.nama = nama
        self.diminta = diminta
        self.tersedia = tersedia


class KeranjangKosong(KesalahanToko):
    """Checkout dicoba tanpa satu barang pun."""


class PembayaranGagal(KesalahanToko):
    """Metode pembayaran menolak tagihan."""
