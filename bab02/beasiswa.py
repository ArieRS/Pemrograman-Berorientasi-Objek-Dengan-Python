# beasiswa.py
class PenerimaBeasiswa:
    """Data seorang mahasiswa penerima beasiswa prestasi."""

    ipk_minimum = 3.25

    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim
        self.nama = nama
        self.semester = semester
        self.ipk = ipk

    def masih_layak(self):
        return self.ipk >= self.ipk_minimum
