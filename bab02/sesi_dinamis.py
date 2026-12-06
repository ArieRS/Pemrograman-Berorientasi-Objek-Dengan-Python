from beasiswa import PenerimaBeasiswa
raka = PenerimaBeasiswa("2241720047", "Raka Pratama", 3, 3.18)
raka.catatan = "ikut lomba gemastik"
list(vars(raka))
del raka.catatan
hasattr(raka, "catatan")
hasattr(raka, "ipk_minimum")
setattr(raka, "ipk_minimum", 2.0)
raka.ipk_minimum, PenerimaBeasiswa.ipk_minimum
raka.semseter = 4
raka.semester
