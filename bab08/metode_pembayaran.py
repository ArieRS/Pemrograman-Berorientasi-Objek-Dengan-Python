# metode_pembayaran.py
from abc import ABC, abstractmethod


def rupiah(nilai: int) -> str:
    return f"Rp{nilai:,}".replace(",", ".")


class MetodePembayaran(ABC):
    """Kontrak bagi setiap alat bayar yang diterima kasir."""

    @property
    @abstractmethod
    def nama(self) -> str:
        """Nama kanal yang tercetak di struk."""

    @abstractmethod
    def bayar(self, jumlah: int) -> str:
        """Memproses pembayaran dan mengembalikan referensi."""

    def bayar_dan_catat(self, jumlah: int, jurnal: list[str]) -> None:
        referensi = self.bayar(jumlah)  # memanggil versi kelas anak
        jurnal.append(
            f"{self.nama:<20}{rupiah(jumlah):>11}  {referensi}")
