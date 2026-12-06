# ocp_langgar.py
def ongkos_kirim(layanan: str, berat_kg: int) -> int:
    if layanan == "reguler":
        return 9_000 * berat_kg
    elif layanan == "ekspres":
        return 15_000 * berat_kg + 5_000
    elif layanan == "instan":                # baru ditambahkan
        return 25_000 + 2_500 * berat_kg
    raise ValueError(f"Layanan tidak dikenal: {layanan}")


def estimasi(layanan: str) -> str:
    if layanan == "reguler":
        return "2-3 hari"
    elif layanan == "ekspres":
        return "1 hari"
    raise ValueError(f"Layanan tidak dikenal: {layanan}")
