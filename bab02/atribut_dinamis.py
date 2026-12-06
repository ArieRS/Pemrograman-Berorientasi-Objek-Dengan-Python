# atribut_dinamis.py
from beasiswa import PenerimaBeasiswa


def perbarui(objek, **perubahan):
    """Ubah atribut yang sudah ada; tolak nama yang tak dikenal."""
    for nama, nilai in perubahan.items():
        if not hasattr(objek, nama):
            raise AttributeError(f"atribut tak dikenal: {nama!r}")
        setattr(objek, nama, nilai)


dina = PenerimaBeasiswa("2241720033", "Dina Maharani", 5, 3.61)
raka = PenerimaBeasiswa("2241720047", "Raka Pratama", 3, 3.18)

perbarui(dina, semester=6, ipk=3.66)
print(dina.semester, dina.ipk)
try:
    perbarui(raka, semseter=4)
except AttributeError as galat:
    print("Ditolak:", galat)

kolom = "ipk"                         # misalnya dipilih pengguna
urut = sorted([raka, dina], key=lambda m: getattr(m, kolom))
for mhs in reversed(urut):
    print(f"{mhs.nama:<14} {getattr(mhs, kolom)}")
print(getattr(raka, "beasiswa_lain", "tidak ada"))
