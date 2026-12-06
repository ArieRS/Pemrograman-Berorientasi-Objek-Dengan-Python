# demo_slip.py
from penggajian import PegawaiTetap
from slip_gaji import Alamat, Potongan, SlipGaji

potongan_standar = [
    Potongan("BPJS Kesehatan 1%", 1, plafon=12_000_000),
    Potongan("JHT 2%", 2),
    Potongan("Iuran koperasi 0,5%", 0.5),
]
ratna = PegawaiTetap(
    "Ratna Kusumawati", "T-0112", 11_200_000, 2_300_000,
    alamat=Alamat("Jl. Soekarno-Hatta 9", "Malang", "65141"),
)
print("Alamat:", ratna.alamat)
SlipGaji(ratna, "November 2026", potongan_standar).cetak()
