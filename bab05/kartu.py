# kartu.py
class KartuEmoney:
    """Kartu prabayar: saldo hanya berubah lewat transaksi."""

    BATAS_SALDO = 2_000_000

    def __init__(self, nomor: str) -> None:
        self.nomor = nomor
        self._saldo = 0
        self._riwayat: list[int] = []

    @property
    def saldo(self) -> int:
        return self._saldo

    def isi_ulang(self, jumlah: int) -> None:
        self._periksa(jumlah)
        if self._saldo + jumlah > self.BATAS_SALDO:
            raise ValueError("Saldo melebihi batas kartu")
        self._catat(jumlah)

    def bayar(self, jumlah: int) -> None:
        self._periksa(jumlah)
        if jumlah > self._saldo:
            raise ValueError("Saldo tidak cukup")
        self._catat(-jumlah)

    def mutasi(self) -> list[int]:
        return list(self._riwayat)      # salinan, bukan aslinya

    def _periksa(self, jumlah: int) -> None:
        if not isinstance(jumlah, int) or jumlah <= 0:
            raise ValueError("Jumlah harus bilangan bulat positif")

    def _catat(self, perubahan: int) -> None:
        self._saldo += perubahan
        self._riwayat.append(perubahan)
