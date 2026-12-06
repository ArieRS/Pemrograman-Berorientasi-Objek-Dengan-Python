# kartu_pelajar.py
class KartuAnggota:
    def __init__(self, nomor: str) -> None:
        self.nomor = nomor
        self.__kode = "UMUM"  # menjadi _KartuAnggota__kode

    def kategori(self) -> str:
        return self.__kode


class KartuPelajar(KartuAnggota):
    def __init__(self, nomor: str, sekolah: str) -> None:
        super().__init__(nomor)
        self.sekolah = sekolah
        self.__kode = "SMK-MLG"  # menjadi _KartuPelajar__kode

    def kode_sekolah(self) -> str:
        return self.__kode
