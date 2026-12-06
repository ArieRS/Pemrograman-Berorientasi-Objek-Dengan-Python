# stasiun.py
class Stasiun:
    _terdaftar = {}

    def __new__(cls, kode, nama=None):
        kode = kode.strip().upper()
        if kode not in cls._terdaftar:
            objek = super().__new__(cls)
            objek.kode = kode
            objek.nama = nama or kode
            cls._terdaftar[kode] = objek
        return cls._terdaftar[kode]

    def __repr__(self):
        return f"Stasiun({self.kode!r}, {self.nama!r})"
