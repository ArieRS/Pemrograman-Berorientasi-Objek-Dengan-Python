# kartu_v1.py
class KartuEmoney:
    BATAS_SALDO = 2_000_000

    def __init__(self, nomor):
        self.nomor = nomor
        self.saldo = 0
        self.riwayat = []

    def isi_ulang(self, jumlah):
        if self.saldo + jumlah > self.BATAS_SALDO:
            raise ValueError("Saldo melebihi batas kartu")
        self.saldo += jumlah
        self.riwayat.append(jumlah)

    def bayar(self, jumlah):
        if jumlah > self.saldo:
            raise ValueError("Saldo tidak cukup")
        self.saldo -= jumlah
        self.riwayat.append(-jumlah)
