# rencana.py
class RencanaPerjalanan:
    def __init__(self, kota):
        self.kota = kota
        self.tujuan = []

    def __repr__(self):
        return f"RencanaPerjalanan({self.kota!r}, {self.tujuan})"

    def kunjungi(self, tempat):
        self.tujuan.append(tempat)
        return self


class RencanaTetap:
    def __init__(self, kota, tujuan=()):
        self.kota = kota
        self.tujuan = tuple(tujuan)

    def __repr__(self):
        return f"RencanaTetap({self.kota!r}, {self.tujuan})"

    def kunjungi(self, tempat):
        return type(self)(self.kota, self.tujuan + (tempat,))
