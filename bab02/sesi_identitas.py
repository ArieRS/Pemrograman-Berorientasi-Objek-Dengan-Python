from beasiswa import PenerimaBeasiswa
a = PenerimaBeasiswa("2241720033", "Dina Maharani", 5, 3.61)
b = PenerimaBeasiswa("2241720033", "Dina Maharani", 5, 3.61)
a
a == b
a is b
c = a
c is a
c.ipk = 3.70
a.ipk
b.ipk
