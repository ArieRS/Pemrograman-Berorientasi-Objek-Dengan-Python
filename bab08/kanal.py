# kanal.py
from metode_pembayaran import MetodePembayaran, rupiah


class TransferBank(MetodePembayaran):
    def __init__(self, bank: str, nomor_va: str):
        self.bank = bank
        self.nomor_va = nomor_va

    @property
    def nama(self) -> str:
        return f"Transfer {self.bank}"

    def bayar(self, jumlah: int) -> str:
        return f"VA ...{self.nomor_va[-4:]}"


class DompetDigital(MetodePembayaran):
    def __init__(self, penyedia: str, saldo: int):
        self.penyedia = penyedia
        self.saldo = saldo

    @property
    def nama(self) -> str:
        return self.penyedia

    def bayar(self, jumlah: int) -> str:
        if jumlah > self.saldo:
            raise ValueError(f"saldo {self.penyedia} kurang")
        self.saldo -= jumlah
        return f"sisa saldo {rupiah(self.saldo)}"


if __name__ == "__main__":
    jurnal: list[str] = []
    TransferBank("Bank Jatim", "8812004417").bayar_dan_catat(
        1_250_000, jurnal)
    DompetDigital("DompetKu", 300_000).bayar_dan_catat(87_500, jurnal)
    print("\n".join(jurnal))
