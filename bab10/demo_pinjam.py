# demo_pinjam.py
from datetime import date

from perpustakaan import (BukuTidakTersedia, Dosen, Mahasiswa,
                          Perpustakaan)

perpus = Perpustakaan("UPT Perpustakaan Polinema")
buku = perpus.tambah_buku("978-602-0001", "Rekayasa Perangkat Lunak",
                          "Sari Wulandari")
buku.tambah_eksemplar("RPL-01")
nadia = Mahasiswa("2341720017", "Nadia Putri")
pak_hadi = Dosen("198203152008", "Hadi Santoso")
perpus.daftarkan(nadia)
perpus.daftarkan(pak_hadi)

p1 = perpus.pinjam(nadia, "978-602-0001", date(2026, 3, 2))
print(p1.eksemplar.kode, "->", p1.anggota.nama,
      "| jatuh tempo", p1.jatuh_tempo)
try:
    perpus.pinjam(pak_hadi, "978-602-0001", date(2026, 3, 3))
except BukuTidakTersedia as galat:
    print("Gagal meminjam:", galat)

denda = perpus.kembalikan(p1, date(2026, 3, 12))
print(f"Denda Nadia: Rp{denda.jumlah:,}".replace(",", "."))
p2 = perpus.pinjam(pak_hadi, "978-602-0001", date(2026, 3, 12))
print(p2.eksemplar.kode, "->", p2.anggota.nama)
