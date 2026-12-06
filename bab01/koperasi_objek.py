# koperasi_objek.py
def rupiah(nilai):
    return f"Rp{nilai:,}".replace(",", ".")


class SimpananAnggota:
    def __init__(self, nomor, nama):
        self.nomor = nomor
        self.nama = nama
        self.saldo = 0
        self.riwayat = []

    def setor(self, jumlah):
        self.saldo += jumlah
        self.riwayat.append(("setor", jumlah))

    def tarik(self, jumlah):
        if jumlah > self.saldo:
            print(f"Tarik {rupiah(jumlah)} ditolak: saldo kurang")
            return
        self.saldo -= jumlah
        self.riwayat.append(("tarik", jumlah))


sari = SimpananAnggota("KSP-0107", "Sari Wulandari")
sari.setor(750_000)
sari.tarik(200_000)
sari.tarik(900_000)
print(sari.nama, rupiah(sari.saldo))
print("Riwayat:", sari.riwayat)
