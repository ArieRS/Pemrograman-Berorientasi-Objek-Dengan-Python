# nasabah.py
class Nasabah:
    def __init__(self, nama: str, nik: str, rekening: str) -> None:
        self.nama = nama
        self._nik = nik
        self._rekening = rekening

    def __repr__(self) -> str:
        tersamar = "*" * 6 + self._rekening[-4:]
        return f"Nasabah({self.nama!r}, rekening={tersamar!r})"

    def __str__(self) -> str:
        return self.nama
