# slip_gaji.py
from penggajian import rupiah


class Alamat:
    def __init__(self, jalan: str, kota: str, kode_pos: str):
        self.jalan = jalan
        self.kota = kota
        self.kode_pos = kode_pos

    def __str__(self) -> str:
        return f"{self.jalan}, {self.kota} {self.kode_pos}"


class Potongan:
    def __init__(self, nama: str, persen: float,
                 plafon: int | None = None):
        self.nama = nama
        self.persen = persen
        self.plafon = plafon  # batas atas dasar perhitungan

    def hitung(self, bruto: int) -> int:
        dasar = bruto
        if self.plafon is not None:
            dasar = min(bruto, self.plafon)
        return round(dasar * self.persen / 100)


class SlipGaji:
    def __init__(self, pegawai, periode: str, potongan):
        self.pegawai = pegawai
        self.periode = periode
        self.potongan = list(potongan)

    def cetak(self) -> None:
        bruto = self.pegawai.hitung_gaji()
        print(f"SLIP {self.periode.upper()} | {self.pegawai.nama}")
        print(f"  {'Gaji bruto':<22}{rupiah(bruto):>14}")
        total = 0
        for p in self.potongan:
            nilai = p.hitung(bruto)
            total += nilai
            print(f"  {p.nama:<22}{'-' + rupiah(nilai):>14}")
        print(f"  {'Diterima':<22}{rupiah(bruto - total):>14}")
