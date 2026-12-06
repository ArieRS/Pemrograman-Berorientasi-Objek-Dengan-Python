# beasiswa_slots.py
class PenerimaBeasiswaRingkas:
    """Versi PenerimaBeasiswa dengan daftar atribut yang tetap."""

    __slots__ = ("nim", "nama", "semester", "ipk")
    ipk_minimum = 3.25

    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim
        self.nama = nama
        self.semester = semester
        self.ipk = ipk

    def masih_layak(self):
        return self.ipk >= self.ipk_minimum
