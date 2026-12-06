# tiket_kereta.py
from functools import singledispatchmethod

KELAS_SAH = {"ekonomi", "bisnis", "eksekutif"}


class TiketKereta:
    def __init__(self, kereta, asal, tujuan, kelas, harga):
        asal = asal.strip().upper()
        tujuan = tujuan.strip().upper()
        kelas = kelas.strip().lower()
        if asal == tujuan:
            raise ValueError("Stasiun asal dan tujuan tidak boleh sama")
        if kelas not in KELAS_SAH:
            raise ValueError(f"Kelas {kelas!r} tidak dikenal")
        if harga <= 0:
            raise ValueError("Harga tiket harus positif")
        self.kereta = kereta
        self.asal = asal
        self.tujuan = tujuan
        self.kelas = kelas
        self.harga = harga

    def __repr__(self):
        return (f"TiketKereta({self.kereta!r}, {self.asal!r}, "
                f"{self.tujuan!r}, {self.kelas!r}, {self.harga})")

    # --- konstruktor alternatif -------------------------------------
    @classmethod
    def dari_teks(cls, baris):
        kereta, asal, tujuan, kelas, harga = baris.split(";")
        return cls(kereta, asal, tujuan, kelas, int(harga))

    @classmethod
    def dari_dict(cls, data):
        return cls(data["kereta"], data["asal"], data["tujuan"],
                   data.get("kelas", "ekonomi"), data["harga"])

    # --- satu pintu masuk, dipilih menurut tipe argumen ---------------
    @singledispatchmethod
    @classmethod
    def dari(cls, sumber):
        nama_tipe = type(sumber).__name__
        raise TypeError(f"Tidak dapat membuat tiket dari {nama_tipe}")

    @dari.register(str)
    @classmethod
    def _(cls, sumber):
        return cls.dari_teks(sumber)

    @dari.register(dict)
    @classmethod
    def _(cls, sumber):
        return cls.dari_dict(sumber)
