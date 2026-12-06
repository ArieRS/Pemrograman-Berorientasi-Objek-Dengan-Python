# akun.py
import hashlib
import hmac
import os


class Akun:
    def __init__(self, nip: str, kata_sandi: str) -> None:
        self.nip = nip
        self.kata_sandi = kata_sandi

    def _atur_kata_sandi(self, teks: str) -> None:
        if len(teks) < 10:
            raise ValueError("Kata sandi minimal 10 karakter")
        self._garam = os.urandom(16)
        self._sidik = self._turunkan(teks)

    def _cabut_kata_sandi(self) -> None:
        self._sidik = None            # akun terkunci

    kata_sandi = property(None, _atur_kata_sandi, _cabut_kata_sandi)

    def cocok(self, percobaan: str) -> bool:
        if self._sidik is None:
            return False
        return hmac.compare_digest(self._turunkan(percobaan),
                                   self._sidik)

    def _turunkan(self, teks: str) -> bytes:
        return hashlib.pbkdf2_hmac("sha256", teks.encode(),
                                   self._garam, 200_000)
