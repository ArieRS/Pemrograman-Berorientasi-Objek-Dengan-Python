# stasiun_manual.py
class Stasiun:
    """Data stasiun kereta, ditulis tanpa data class."""

    def __init__(self, kode, nama, kota, ketinggian_mdpl):
        self.kode = kode
        self.nama = nama
        self.kota = kota
        self.ketinggian_mdpl = ketinggian_mdpl  # field baru

    def __repr__(self):
        return (f"Stasiun(kode={self.kode!r}, nama={self.nama!r}, "
                f"kota={self.kota!r})")

    def __eq__(self, lain):
        if not isinstance(lain, Stasiun):
            return NotImplemented
        return ((self.kode, self.nama, self.kota)
                == (lain.kode, lain.nama, lain.kota))
