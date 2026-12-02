
class Bouquet:
    def __init__(self, nama, harga, stok):
        self.__nama = nama
        self.__harga = harga
        self.__stok = stok

    def tampilkan_info(self):
        return {
            "nama": self.__nama,
            "harga": self.__harga,
            "stok": self.__stok
        }

    def hitung_total(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah harus lebih dari 0")

        if jumlah > self.__stok:
            raise ValueError("Stok buket tidak mencukupi")

        return self.__harga * jumlah


# Class turunan (Inheritance)
class BouquetPremium(Bouquet):
    def __init__(self, nama, harga, stok, bonus):
        super().__init__(nama, harga, stok)
        self.bonus = bonus

    def tampilkan_info(self):
        info = super().tampilkan_info()
        info["jenis"] = "Premium"
        info["bonus"] = self.bonus
        return info
