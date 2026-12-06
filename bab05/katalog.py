# katalog.py
from functools import cached_property


class KatalogPerpustakaan:
    def __init__(self, koleksi: list[tuple[str, str]]) -> None:
        self._koleksi = list(koleksi)      # pasangan (judul, penulis)

    @cached_property
    def indeks_penulis(self) -> dict[str, list[str]]:
        print("  (membangun indeks penulis...)")
        indeks: dict[str, list[str]] = {}
        for judul, penulis in self._koleksi:
            indeks.setdefault(penulis, []).append(judul)
        return indeks

    def tambah(self, judul: str, penulis: str) -> None:
        self._koleksi.append((judul, penulis))
        self.__dict__.pop("indeks_penulis", None)   # buang cache
