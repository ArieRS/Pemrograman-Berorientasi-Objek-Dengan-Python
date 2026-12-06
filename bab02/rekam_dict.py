# rekam_dict.py
penerima = [
    {"nim": "2241720033", "nama": "Dina Maharani",
     "semester": 5, "ipk": 3.61},
    {"nim": "2241720047", "nama": "Raka Pratama",
     "smt": 3, "ipk": 3.18},          # kunci berbeda
]

penerima[0]["semseter"] = 6           # salah ketik saat naik semester
print(list(penerima[0]))

for data in penerima:
    print(data["nama"], "semester", data.get("semester", "?"))
