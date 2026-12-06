# penggajian.py
def rupiah(nilai: int) -> str:
    return f"Rp{nilai:,}".replace(",", ".")


class Pegawai:
    """Data dan perilaku yang dimiliki semua jenis pegawai."""

    def __init__(self, nama: str, nip: str, alamat=None):
        self.nama = nama
        self.nip = nip
        self.alamat = alamat

    def hitung_gaji(self) -> int:
        raise NotImplementedError(
            f"{type(self).__name__} belum punya hitung_gaji()")

    def ringkasan(self) -> str:
        gaji = rupiah(self.hitung_gaji())
        return f"{self.nip}  {self.nama:<20}{gaji:>13}"


class PegawaiTetap(Pegawai):
    def __init__(self, nama, nip, gaji_pokok, tunjangan=0, **opsi):
        super().__init__(nama, nip, **opsi)
        self.gaji_pokok = gaji_pokok
        self.tunjangan = tunjangan

    def hitung_gaji(self) -> int:
        return self.gaji_pokok + self.tunjangan


class PegawaiKontrak(Pegawai):
    def __init__(self, nama, nip, upah_harian, hari_hadir, **opsi):
        super().__init__(nama, nip, **opsi)
        self.upah_harian = upah_harian
        self.hari_hadir = hari_hadir

    def hitung_gaji(self) -> int:
        return self.upah_harian * self.hari_hadir


class Konsultan(Pegawai):
    BATAS_JAM = 60  # jam maksimum yang dibayar per bulan

    def __init__(self, nama, nip, tarif_per_jam, jam, **opsi):
        super().__init__(nama, nip, **opsi)
        self.tarif_per_jam = tarif_per_jam
        self.jam = jam

    def hitung_gaji(self) -> int:
        return self.tarif_per_jam * min(self.jam, self.BATAS_JAM)

    def ringkasan(self) -> str:
        dasar = super().ringkasan()
        if self.jam > self.BATAS_JAM:
            dasar += f"  ({self.jam} jam, dibayar {self.BATAS_JAM})"
        return dasar
