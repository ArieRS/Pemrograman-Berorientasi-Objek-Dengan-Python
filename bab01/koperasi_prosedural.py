# koperasi_prosedural.py
def rupiah(nilai):
    return f"Rp{nilai:,}".replace(",", ".")


def buat_anggota(nomor, nama):
    return {"nomor": nomor, "nama": nama, "saldo": 0, "riwayat": []}


def setor(anggota, jumlah):
    anggota["saldo"] += jumlah
    anggota["riwayat"].append(("setor", jumlah))


def tarik(anggota, jumlah):
    if jumlah > anggota["saldo"]:
        print(f"Tarik {rupiah(jumlah)} ditolak: saldo kurang")
        return
    anggota["saldo"] -= jumlah
    anggota["riwayat"].append(("tarik", jumlah))


sari = buat_anggota("KSP-0107", "Sari Wulandari")
setor(sari, 750_000)
tarik(sari, 200_000)
tarik(sari, 900_000)
sari["saldo"] -= 100_000          # dipotong langsung di tempat lain
print(sari["nama"], rupiah(sari["saldo"]))
print("Riwayat:", sari["riwayat"])
