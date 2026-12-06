from antrean_klinik import TiketAntrean
t1 = TiketAntrean("Lestari", "umum")
t2 = TiketAntrean("Hendra", "gigi")
t1.nama_klinik = "Klinik Pratama Dinoyo"
t1.nama_klinik
t2.nama_klinik
"nama_klinik" in vars(t1)
del t1.nama_klinik
t1.nama_klinik
TiketAntrean.nama_klinik = "Klinik Utama Sumbersari"
t1.nama_klinik, t2.nama_klinik
t2.kode_poli["mata"] = "M"
TiketAntrean.kode_poli
