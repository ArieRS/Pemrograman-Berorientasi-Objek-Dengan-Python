# rupiah.py
class Rupiah(int):
    def __new__(cls, nilai):
        if nilai < 0:
            raise ValueError("Nominal rupiah tidak boleh negatif")
        return super().__new__(cls, round(nilai))

    def __repr__(self):
        return f"Rupiah({int(self)})"

    def __str__(self):
        return f"Rp{int(self):,}".replace(",", ".")
