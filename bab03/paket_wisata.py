# paket_wisata.py
def format_rupiah(nilai):
    return f"Rp{nilai:,}".replace(",", ".")


class PaketWisata:
    def __init__(self, nama, peserta=1):
        self.nama = nama
        self.peserta = peserta
        self.layanan = {}

    def __repr__(self):
        return (f"<PaketWisata {self.nama!r}: {self.peserta} orang, "
                f"{len(self.layanan)} layanan>")

    def tambah_layanan(self, nama_layanan, tarif):
        if tarif <= 0:
            raise ValueError("Tarif layanan harus positif")
        if nama_layanan in self.layanan:
            raise ValueError(f"Layanan {nama_layanan!r} sudah ada")
        self.layanan[nama_layanan] = tarif

    def hapus_layanan(self, nama_layanan):
        if nama_layanan not in self.layanan:
            raise ValueError(f"Layanan {nama_layanan!r} tidak ada")
        del self.layanan[nama_layanan]

    def harga_per_orang(self):
        return sum(self.layanan.values())

    def harga_dasar(self):
        return self.harga_per_orang() * self.peserta

    TARIF_PPN = 0.11
    _KATALOG = {
        "bromo": ("Bromo Sunrise", {"jip 4x4": 350_000,
                  "tiket masuk": 54_500, "pemandu": 100_000}),
        "ijen": ("Kawah Ijen", {"pemandu": 150_000,
                 "masker gas": 35_000, "tiket masuk": 15_000}),
        "malang": ("Kota Malang", {"antar-jemput": 120_000,
                   "tiket museum": 50_000}),
    }

    @classmethod
    def dari_katalog(cls, kode, peserta=1):
        if kode not in cls._KATALOG:
            raise ValueError(f"Kode paket {kode!r} tidak dikenal")
        nama, daftar_layanan = cls._KATALOG[kode]
        paket = cls(nama, peserta)
        for nama_layanan, tarif in daftar_layanan.items():
            paket.tambah_layanan(nama_layanan, tarif)
        return paket

    @classmethod
    def atur_tarif_ppn(cls, tarif):
        if not 0 <= tarif < 1:
            raise ValueError("Tarif PPN harus di antara 0 dan 1")
        cls.TARIF_PPN = tarif

    @staticmethod
    def bulatkan(nilai, kelipatan=1_000):
        return round(nilai / kelipatan) * kelipatan

    def harga_total(self):
        dengan_ppn = self.harga_dasar() * (1 + self.TARIF_PPN)
        return self.bulatkan(dengan_ppn)

    def rincian(self):
        baris = [f"{self.nama} ({self.peserta} orang)"]
        for nama_layanan, tarif in self.layanan.items():
            harga = format_rupiah(tarif)
            baris.append(f"  {nama_layanan:<16}{harga:>12}")
        total = format_rupiah(self.harga_total())
        baris.append(f"  {'Total + PPN':<16}{total:>12}")
        return "\n".join(baris)
