# rekap_gaji.py
from penggajian import Konsultan, PegawaiKontrak, PegawaiTetap, rupiah


def cetak_rekap(daftar) -> None:
    for pegawai in daftar:
        print(pegawai.ringkasan())
    total = sum(p.hitung_gaji() for p in daftar)
    print(f"Total belanja gaji: {rupiah(total)}")


staf = [
    PegawaiTetap("Ratna Kusumawati", "T-0112", 6_800_000, 1_150_000),
    PegawaiKontrak("Bagus Prasetyo", "K-0457", 175_000, 22),
    Konsultan("Lintang Ayuningtyas", "S-0031", 425_000, 72),
]

if __name__ == "__main__":
    cetak_rekap(staf)
