# lbyl_eafp.py
from bayar_bebek import KuponBelanja, Qris, Tunai


def tutup_lbyl(metode, total: int) -> None:
    if not hasattr(metode, "bayar"):          # periksa dulu
        print(f"Tolak: {type(metode).__name__} bukan alat bayar")
        return
    print("Lunas:", metode.bayar(total))


def tutup_eafp(metode, total: int) -> None:
    try:
        bayar = metode.bayar                  # coba saja
    except AttributeError:
        print(f"Tolak: {type(metode).__name__} bukan alat bayar")
        return
    try:
        print("Lunas:", bayar(total))
    except ValueError as e:
        print("Gagal:", e)


if __name__ == "__main__":
    for m in [Qris("Kopi Tjap Malang"), KuponBelanja("HEMAT10"),
              Tunai(50_000)]:
        tutup_eafp(m, 87_500)
