class TiketKeliru:
    nomor_terakhir = 0
    def __init__(self, nama_pasien):
        self.nomor_terakhir += 1
        self.nomor = self.nomor_terakhir
        self.nama_pasien = nama_pasien

[TiketKeliru(n).nomor for n in ("Lestari", "Hendra", "Nur Aini")]
TiketKeliru.nomor_terakhir
