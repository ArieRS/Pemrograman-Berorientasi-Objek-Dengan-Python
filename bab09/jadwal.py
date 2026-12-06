# jadwal.py
from dataclasses import dataclass, field


@dataclass(order=True)
class JadwalKereta:
    berangkat: str                      # format "JJ:MM"
    nama: str = field(compare=False)


papan = [JadwalKereta("16:05", "Matarmaja"),
         JadwalKereta("07:30", "Penataran"),
         JadwalKereta("11:00", "Tumapel")]

for jadwal in sorted(papan):
    print(jadwal.berangkat, jadwal.nama)
