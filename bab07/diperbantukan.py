# diperbantukan.py
class PegawaiDiperbantukan:
    """Pegawai yang sementara bertugas di instansi lain."""

    def __init__(self, pegawai, instansi: str):
        self._pegawai = pegawai
        self.instansi = instansi

    def __getattr__(self, nama: str):
        # Hanya dipanggil bila atribut tidak ditemukan secara biasa.
        return getattr(self._pegawai, nama)

    def ringkasan(self) -> str:
        return f"{self._pegawai.ringkasan()}  [di {self.instansi}]"
