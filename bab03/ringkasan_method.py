# ringkasan_method.py
class PaketWisata:
    def __init__(self, nama, peserta):
        self.nama = nama
        self.peserta = peserta

    def __repr__(self):
        return f"PaketWisata({self.nama!r}, {self.peserta})"

    def ringkasan(self):
        return f"{self.nama} untuk {self.peserta} orang"
