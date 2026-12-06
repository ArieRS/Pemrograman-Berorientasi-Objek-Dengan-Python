# dip_rapi.py
from typing import Protocol

from dip_langgar import Pesanan


class Pengirim(Protocol):
    def kirim(self, tujuan: str, pesan: str) -> None: ...


class LayananPesanan:
    def __init__(self, pengirim: Pengirim) -> None:
        self.pengirim = pengirim                 # disuntikkan

    def tandai_dikirim(self, pesanan: Pesanan, resi: str) -> None:
        pesanan.status, pesanan.resi = "dikirim", resi
        self.pengirim.kirim(
            pesanan.telepon,
            f"Pesanan {pesanan.kode} dikirim, resi {resi}")


class PengirimTiruan:
    """Pengganti untuk pengujian: mencatat, tidak mengirim."""

    def __init__(self) -> None:
        self.terkirim: list[tuple[str, str]] = []

    def kirim(self, tujuan: str, pesan: str) -> None:
        self.terkirim.append((tujuan, pesan))
