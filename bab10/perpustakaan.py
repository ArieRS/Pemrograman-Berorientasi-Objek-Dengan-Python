# perpustakaan.py
"""Kerangka kelas perpustakaan kampus hasil diagram kelas Bab 10."""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date, timedelta


class BukuTidakTersedia(Exception):
    """Semua eksemplar sebuah judul sedang dipinjam."""


class BatasPinjamTerlampaui(Exception):
    """Anggota sudah mencapai batas jumlah pinjaman."""


class Anggota(ABC):
    def __init__(self, nomor: str, nama: str):
        self.nomor = nomor
        self.nama = nama
        self._pinjaman_aktif: list["Peminjaman"] = []

    @abstractmethod
    def batas_pinjam(self) -> int: ...

    def bisa_meminjam(self) -> bool:
        return len(self._pinjaman_aktif) < self.batas_pinjam()

    def catat_pinjaman(self, peminjaman: "Peminjaman") -> None:
        self._pinjaman_aktif.append(peminjaman)

    def hapus_pinjaman(self, peminjaman: "Peminjaman") -> None:
        self._pinjaman_aktif.remove(peminjaman)


class Mahasiswa(Anggota):
    def batas_pinjam(self) -> int:
        return 3


class Dosen(Anggota):
    def batas_pinjam(self) -> int:
        return 10


class Eksemplar:
    def __init__(self, kode: str, buku: "Buku"):
        self.kode = kode
        self.buku = buku
        self.tersedia = True


class Buku:
    def __init__(self, isbn: str, judul: str, pengarang: str):
        self.isbn = isbn
        self.judul = judul
        self.pengarang = pengarang
        self._eksemplar: list[Eksemplar] = []

    def tambah_eksemplar(self, kode: str) -> Eksemplar:
        eksemplar = Eksemplar(kode, self)   # komposisi
        self._eksemplar.append(eksemplar)
        return eksemplar

    def eksemplar_tersedia(self) -> Eksemplar | None:
        for eksemplar in self._eksemplar:
            if eksemplar.tersedia:
                return eksemplar
        return None


@dataclass
class Denda:
    jumlah: int
    lunas: bool = False


class Peminjaman:
    LAMA_PINJAM_HARI = 7
    TARIF_DENDA_HARIAN = 1_000

    def __init__(self, anggota: Anggota, eksemplar: Eksemplar,
                 tanggal_pinjam: date):
        self.anggota = anggota
        self.eksemplar = eksemplar
        self.tanggal_pinjam = tanggal_pinjam
        self.jatuh_tempo = tanggal_pinjam + timedelta(
            days=self.LAMA_PINJAM_HARI)
        self.denda: Denda | None = None
        eksemplar.tersedia = False

    def kembalikan(self, tanggal: date) -> Denda | None:
        self.eksemplar.tersedia = True
        terlambat = (tanggal - self.jatuh_tempo).days
        if terlambat > 0:
            self.denda = Denda(terlambat * self.TARIF_DENDA_HARIAN)
        return self.denda


class Perpustakaan:
    def __init__(self, nama: str):
        self.nama = nama
        self._katalog: dict[str, Buku] = {}
        self._anggota: dict[str, Anggota] = {}

    def tambah_buku(self, isbn: str, judul: str,
                    pengarang: str) -> Buku:
        buku = Buku(isbn, judul, pengarang)   # komposisi
        self._katalog[isbn] = buku
        return buku

    def daftarkan(self, anggota: Anggota) -> None:
        self._anggota[anggota.nomor] = anggota   # agregasi

    def pinjam(self, anggota: Anggota, isbn: str,
               tanggal: date) -> Peminjaman:
        if not anggota.bisa_meminjam():
            raise BatasPinjamTerlampaui(anggota.nama)
        buku = self._katalog[isbn]
        eksemplar = buku.eksemplar_tersedia()
        if eksemplar is None:
            raise BukuTidakTersedia(buku.judul)
        peminjaman = Peminjaman(anggota, eksemplar, tanggal)
        anggota.catat_pinjaman(peminjaman)
        return peminjaman

    def kembalikan(self, peminjaman: Peminjaman,
                   tanggal: date) -> Denda | None:
        denda = peminjaman.kembalikan(tanggal)
        peminjaman.anggota.hapus_pinjaman(peminjaman)
        return denda
