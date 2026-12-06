# mixin_json.py
import json

from penggajian import PegawaiKontrak


class KeJsonMixin:
    """Menyumbang kemampuan ekspor JSON ke kelas mana pun."""

    def ke_dict(self) -> dict:
        data = {"jenis": type(self).__name__}
        for kunci, nilai in vars(self).items():
            if not kunci.startswith("_"):  # lewati atribut internal
                data[kunci] = nilai
        return data

    def ke_json(self) -> str:
        return json.dumps(self.ke_dict(), ensure_ascii=False)


class PegawaiKontrakJson(KeJsonMixin, PegawaiKontrak):
    pass


class Cabang(KeJsonMixin):
    def __init__(self, kode: str, kota: str):
        self.kode = kode
        self.kota = kota
        self._kunci_api = "rahasia"
