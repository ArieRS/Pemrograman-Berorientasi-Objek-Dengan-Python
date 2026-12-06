# penelusur.py
class PenelusurStasiun:
    """Iterator buatan tangan: setara dengan generator di rute.py."""

    def __init__(self, stasiun: list[str]) -> None:
        self._stasiun = stasiun
        self._posisi = 0                 # keadaan penelusuran

    def __iter__(self) -> "PenelusurStasiun":
        return self                      # iterator adalah iterable

    def __next__(self) -> str:
        if self._posisi >= len(self._stasiun):
            raise StopIteration
        self._posisi += 1
        return f"{self._posisi}. {self._stasiun[self._posisi - 1]}"


if __name__ == "__main__":
    for baris in PenelusurStasiun(["Malang", "Kepanjen", "Blitar"]):
        print(baris)
