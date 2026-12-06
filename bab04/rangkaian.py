# rangkaian.py
class Rangkaian:
    def __init__(self, nama):
        self.nama = nama
        self.gerbong = []

    def sambung(self, gerbong):
        self.gerbong.append(gerbong)
        gerbong.rangkaian = self

    def __del__(self):
        print(f"Rangkaian {self.nama} dihapus dari memori")


class Gerbong:
    def __init__(self, nomor):
        self.nomor = nomor
        self.rangkaian = None
