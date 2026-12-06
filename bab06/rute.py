# rute.py
from collections.abc import Iterator


class RuteKereta:
    """Urutan stasiun yang dilalui sebuah kereta api."""

    def __init__(self, nama: str, stasiun: list[str]) -> None:
        self.nama = nama
        self._stasiun = list(stasiun)

    def __repr__(self) -> str:
        return f"RuteKereta({self.nama!r}, {len(self)} stasiun)"

    def __len__(self) -> int:
        return len(self._stasiun)

    def __getitem__(self, posisi: int | slice) -> "str | RuteKereta":
        hasil = self._stasiun[posisi]
        if isinstance(posisi, slice):
            return RuteKereta(f"{self.nama} (potongan)", hasil)
        return hasil

    def __contains__(self, nama: object) -> bool:
        return nama in self._stasiun

    def __iter__(self) -> Iterator[str]:
        for nomor, nama in enumerate(self._stasiun, start=1):
            yield f"{nomor}. {nama}"
