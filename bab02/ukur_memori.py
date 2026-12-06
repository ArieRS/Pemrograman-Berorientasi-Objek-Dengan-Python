# ukur_memori.py
import tracemalloc

from beasiswa import PenerimaBeasiswa
from beasiswa_slots import PenerimaBeasiswaRingkas


def ukur(kelas, banyak=100_000):
    tracemalloc.start()
    data = [kelas("2241720047", "Raka", 3, 3.5)
            for _ in range(banyak)]
    terpakai, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return terpakai / 1024 / 1024


for kelas in (PenerimaBeasiswa, PenerimaBeasiswaRingkas):
    print(f"{kelas.__name__:<24} {ukur(kelas):6.1f} MiB")
