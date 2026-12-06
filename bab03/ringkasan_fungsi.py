# ringkasan_fungsi.py
class PaketWisata:
    def __init__(self, nama, peserta):
        self.nama = nama
        self.peserta = peserta


def ringkasan(paket):
    return f"{paket.nama} untuk {paket.peserta} orang"


paket = PaketWisata("Kota Batu", 4)
print(ringkasan(paket))
