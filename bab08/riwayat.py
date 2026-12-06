# riwayat.py
from collections.abc import Sequence


class RiwayatTransaksi(Sequence):
    """Mutasi kartu uang elektronik: negatif = keluar."""

    def __init__(self, nomor_kartu: str, mutasi: list[int]):
        self.nomor_kartu = nomor_kartu
        self._mutasi = list(mutasi)

    def __getitem__(self, indeks):
        return self._mutasi[indeks]

    def __len__(self) -> int:
        return len(self._mutasi)
