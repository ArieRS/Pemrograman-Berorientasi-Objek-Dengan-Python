# bayar_bebek.py
def rupiah(nilai: int) -> str:
    return f"Rp{nilai:,}".replace(",", ".")


class Tunai:
    def __init__(self, uang_diterima: int):
        self.uang_diterima = uang_diterima

    def bayar(self, jumlah: int) -> str:
        if self.uang_diterima < jumlah:
            raise ValueError("uang tunai kurang")
        return f"tunai, kembali {rupiah(self.uang_diterima - jumlah)}"


class Qris:
    def __init__(self, merchant: str):
        self.merchant = merchant

    def bayar(self, jumlah: int) -> str:
        return f"QRIS {self.merchant}, {rupiah(jumlah)} masuk"


class KuponBelanja:  # bukan alat bayar: tak punya .bayar()
    def __init__(self, kode: str):
        self.kode = kode


def tutup_transaksi(metode, total: int) -> None:
    print("Lunas:", metode.bayar(total))


if __name__ == "__main__":
    for metode in [Tunai(100_000), Qris("Warung Bu Sri")]:
        tutup_transaksi(metode, 87_500)
