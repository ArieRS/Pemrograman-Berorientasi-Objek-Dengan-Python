# kartu_mitra.py
from metode_pembayaran import MetodePembayaran


class KartuKreditMitra:
    """Anggap saja kelas ini berasal dari pustaka pihak ketiga."""

    nama = "Kartu Kredit"

    def bayar(self, jumlah: int) -> str:
        return "EDC-0042"


MetodePembayaran.register(KartuKreditMitra)
