# antrean_klinik.py
class TiketAntrean:
    """Tiket antrean pasien pada sebuah klinik pratama."""

    nama_klinik = "Klinik Pratama Sumbersari"
    kode_poli = {"umum": "U", "gigi": "G", "kia": "K"}
    nomor_terakhir = 0

    def __init__(self, nama_pasien, poli):
        TiketAntrean.nomor_terakhir += 1
        self.nomor = TiketAntrean.nomor_terakhir
        self.nama_pasien = nama_pasien
        self.poli = poli

    def label(self):
        kode = self.kode_poli[self.poli]
        return f"{kode}-{self.nomor:03d}  {self.nama_pasien}"


if __name__ == "__main__":
    pagi = [TiketAntrean("Lestari", "umum"),
            TiketAntrean("Hendra", "gigi"),
            TiketAntrean("Nur Aini", "kia")]
    for tiket in pagi:
        print(tiket.label())
    print("Tiket terbit:", TiketAntrean.nomor_terakhir)
    print("Milik instans:", vars(pagi[0]))
    print("Milik kelas  :", [k for k in vars(TiketAntrean)
                             if not k.startswith("__")])
