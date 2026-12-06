# beasiswa_lengkap.py
class PenerimaBeasiswa:
    """Data seorang mahasiswa penerima beasiswa prestasi."""

    ipk_minimum = 3.25

    def __init__(self, nim, nama, semester, ipk,
                 prodi="D4 Teknik Informatika"):
        self.nim = nim
        self.nama = nama
        self.semester = semester
        self.ipk = ipk
        self.prodi = prodi                     # punya nilai bawaan
        self.status = "aktif"                  # tidak dari argumen
        self.angkatan = 2000 + int(nim[:2])    # turunan, aman
        self.sisa_semester = 8 - semester      # turunan, rawan basi

    def masih_layak(self):
        return self.ipk >= self.ipk_minimum


if __name__ == "__main__":
    dina = PenerimaBeasiswa("2241720033", "Dina Maharani", 5, 3.61)
    bayu = PenerimaBeasiswa("2341760012", "Bayu Saputra", 3, 3.52,
                            prodi="D4 Sistem Informasi Bisnis")
    for mhs in (dina, bayu):
        print(mhs.nama, "|", mhs.prodi, "| angkatan", mhs.angkatan)

    dina.semester = 6
    print("semester", dina.semester, "| sisa", dina.sisa_semester)
