# tokosejahtera/uang.py
def rupiah(nilai: int) -> str:
    """Format bilangan bulat sebagai Rupiah: 12500 -> 'Rp12.500'."""
    tanda = "-" if nilai < 0 else ""
    return f"{tanda}Rp{abs(nilai):,}".replace(",", ".")
