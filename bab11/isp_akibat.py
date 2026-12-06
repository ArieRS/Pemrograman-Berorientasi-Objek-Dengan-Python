# isp_akibat.py
from isp_langgar import KanalPembayaran, KartuKredit, Tunai
from uang import rupiah


def tampilkan_opsi(daftar: list[KanalPembayaran], total: int) -> None:
    for kanal in daftar:
        per_bulan = rupiah(kanal.cicilan(total, 6))
        print(f"{type(kanal).__name__}: cicilan 6x {per_bulan}")


tampilkan_opsi([KartuKredit(), Tunai()], total=1_800_000)
