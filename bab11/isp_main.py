# isp_main.py
from isp_rapi import BisaBayar, BisaCicil, KartuKredit, Qris, Tunai
from uang import rupiah


def tampilkan_opsi(daftar: list[BisaBayar], total: int) -> None:
    for kanal in daftar:
        opsi = "bayar penuh"
        if isinstance(kanal, BisaCicil):
            per_bulan = rupiah(kanal.cicilan(total, 6))
            opsi += f" atau cicilan 6x {per_bulan}"
        print(f"{type(kanal).__name__}: {opsi}")


tampilkan_opsi([KartuKredit(), Tunai(), Qris()], total=1_800_000)
