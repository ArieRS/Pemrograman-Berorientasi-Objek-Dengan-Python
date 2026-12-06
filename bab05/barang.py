# barang.py
class Barang:
    def __init__(self, nama: str, harga_satuan: int, stok: int) -> None:
        self.nama = nama
        self.harga_satuan = harga_satuan
        self.stok = stok

    @property
    def stok(self) -> int:
        return self._stok

    @stok.setter
    def stok(self, nilai: int) -> None:
        if not isinstance(nilai, int) or nilai < 0:
            raise ValueError("Stok harus bilangan bulat >= 0")
        self._stok = nilai

    @property
    def nilai_stok(self) -> int:
        """Nilai turunan: selalu dihitung dari data terkini."""
        return self.harga_satuan * self.stok
