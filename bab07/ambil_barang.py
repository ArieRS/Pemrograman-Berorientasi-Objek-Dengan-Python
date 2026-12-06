# ambil_barang.py
from kesalahan_toko import (KesalahanToko, ProdukTidakDikenal,
                            StokTidakCukup)

stok = {"KOPI-DAMPIT": 12, "KERIPIK-TEMPE": 3}


def ambil(kode: str, jumlah: int) -> None:
    if kode not in stok:
        raise ProdukTidakDikenal(kode)
    if jumlah > stok[kode]:
        raise StokTidakCukup(kode, jumlah, stok[kode])
    stok[kode] -= jumlah


pesanan = [("KOPI-DAMPIT", 5), ("KERIPIK-TEMPE", 4), ("APEL-BATU", 2)]
for kode, jumlah in pesanan:
    try:
        ambil(kode, jumlah)
        print(f"OK     {kode} x{jumlah}")
    except StokTidakCukup as e:
        print(f"KURANG {e}; tawarkan {e.tersedia} saja")
    except KesalahanToko as e:
        print(f"TOLAK  {e}")
