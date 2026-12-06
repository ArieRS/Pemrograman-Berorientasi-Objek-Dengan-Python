# uang.py
def rupiah(nilai: int) -> str:
    """Memformat bilangan bulat sebagai Rupiah: 15000 -> Rp15.000."""
    return f"Rp{nilai:,}".replace(",", ".")
