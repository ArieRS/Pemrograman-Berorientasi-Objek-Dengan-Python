# kartu.py
class KartuUangElektronik:
    def __init__(self, nomor):
        self.nomor = nomor

    def __del__(self):
        print(f"Kartu {self.nomor} dihapus dari memori")
