def rupiah(nilai):
    return f"Rp{nilai:,}".replace(",", ".")

type(rupiah)
format_uang = rupiah
format_uang(1_250_000)
format_uang is rupiah
type(str)
all(isinstance(x, object) for x in [7, "a", rupiah, str, None])
