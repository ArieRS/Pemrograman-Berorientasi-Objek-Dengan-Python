# dip_langgar.py
from dataclasses import dataclass


@dataclass
class Pesanan:
    kode: str
    telepon: str
    status: str = "diproses"
    resi: str = ""


class GatewayWhatsApp:
    def kirim(self, tujuan: str, pesan: str) -> None:
        # Versi nyata memanggil API gateway melalui internet. Di sini
        # kita meniru keadaan mesin pengembang yang tidak terhubung.
        raise ConnectionError("gateway WhatsApp tidak dapat dihubungi")


class LayananPesanan:
    def __init__(self) -> None:
        self.notifikasi = GatewayWhatsApp()      # dibuat sendiri

    def tandai_dikirim(self, pesanan: Pesanan, resi: str) -> None:
        pesanan.status, pesanan.resi = "dikirim", resi
        self.notifikasi.kirim(
            pesanan.telepon,
            f"Pesanan {pesanan.kode} dikirim, resi {resi}")
