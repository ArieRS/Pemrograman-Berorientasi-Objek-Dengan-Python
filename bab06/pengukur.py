# pengukur.py
import time


class PengukurWaktu:
    """Context manager yang mencatat lama sebuah proses."""

    def __init__(self, label: str) -> None:
        self.label = label
        self.durasi: float | None = None

    def __enter__(self) -> "PengukurWaktu":
        self._mulai = time.perf_counter()
        return self

    def __exit__(self, jenis, nilai, jejak) -> bool:
        self.durasi = time.perf_counter() - self._mulai
        status = f"gagal ({jenis.__name__})" if jenis else "selesai"
        print(f"[{self.label}] {status}, {self.durasi:.1f} detik")
        return False                     # jangan telan pengecualian
