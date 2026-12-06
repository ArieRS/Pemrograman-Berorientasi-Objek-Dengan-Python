# kesalahan_toko.py
class KesalahanToko(Exception):
    """Induk semua galat yang lahir dari aturan bisnis toko."""


class ProdukTidakDikenal(KesalahanToko):
    def __init__(self, kode: str):
        super().__init__(f"produk {kode!r} tidak terdaftar")
        self.kode = kode


class StokTidakCukup(KesalahanToko):
    def __init__(self, kode: str, diminta: int, tersedia: int):
        super().__init__(
            f"stok {kode} tinggal {tersedia}, diminta {diminta}")
        self.kode = kode
        self.diminta = diminta
        self.tersedia = tersedia


class PembayaranGagal(KesalahanToko):
    """Saldo kurang, kanal pembayaran menolak, dan sejenisnya."""
