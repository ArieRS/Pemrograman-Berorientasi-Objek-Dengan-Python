# tiket_dua_tahap.py
class TiketKereta:
    def __new__(cls, *args, **kwargs):
        print(f"__new__  : membuat objek {cls.__name__} kosong")
        return super().__new__(cls)

    def __init__(self, kereta, asal, tujuan):
        print("__init__ : mengisi atribut objek")
        self.kereta = kereta
        self.asal = asal
        self.tujuan = tujuan
