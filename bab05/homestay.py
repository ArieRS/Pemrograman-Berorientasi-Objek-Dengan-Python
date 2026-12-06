# homestay.py
class AngkaPositif:
    """Descriptor yang hanya menerima bilangan lebih dari nol."""

    def __set_name__(self, pemilik: type, nama: str) -> None:
        self.nama = nama
        self.nama_simpan = "_" + nama

    def __get__(self, objek, pemilik=None):
        if objek is None:              # diakses lewat kelas
            return self
        return getattr(objek, self.nama_simpan)

    def __set__(self, objek, nilai) -> None:
        if not isinstance(nilai, (int, float)) or nilai <= 0:
            raise ValueError(f"{self.nama} harus positif: {nilai!r}")
        setattr(objek, self.nama_simpan, nilai)


class KamarHomestay:
    tarif_per_malam = AngkaPositif()
    kapasitas = AngkaPositif()

    def __init__(self, nama: str, tarif_per_malam: int,
                 kapasitas: int) -> None:
        self.nama = nama
        self.tarif_per_malam = tarif_per_malam
        self.kapasitas = kapasitas
