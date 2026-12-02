"""Model Kas Kita, logika bisnis dan OOP.

Pilar OOP yang dipakai, minimal 2, di sini 3:
1. Encapsulation: jumlah disimpan di atribut privat _jumlah,
   hanya dibaca lewat property jumlah.
2. Inheritance: Pemasukan dan Pengeluaran mewarisi class Transaksi.
3. Polymorphism: tiap turunan mengoverride efek_saldo dan
   jenis_transaksi dengan perilaku yang berbeda.
"""

from datetime import date


class Transaksi:
    """Class induk untuk semua transaksi kas kecil."""

    def __init__(self, id_transaksi, keterangan, jumlah, tanggal=None, kategori="Umum"):
        self.id_transaksi = id_transaksi
        self.keterangan = keterangan
        self._jumlah = jumlah
        self.tanggal = tanggal or date.today()
        self.kategori = kategori

    @property
    def jumlah(self):
        return self._jumlah

    def efek_saldo(self):
        return 0

    def jenis_transaksi(self):
        return "Transaksi"

    def to_dict(self):
        return {
            "id_transaksi": self.id_transaksi,
            "keterangan": self.keterangan,
            "jumlah": self._jumlah,
            "tanggal": str(self.tanggal),
            "kategori": self.kategori,
            "jenis": self.jenis_transaksi(),
            "efek_saldo": self.efek_saldo(),
        }


class Pemasukan(Transaksi):
    """Pemasukan: menambah saldo sebesar jumlahnya."""

    def efek_saldo(self):
        return self._jumlah

    def jenis_transaksi(self):
        return "Pemasukan"


class Pengeluaran(Transaksi):
    """Pengeluaran: mengurangi saldo sebesar jumlahnya."""

    def efek_saldo(self):
        return 0 - self._jumlah

    def jenis_transaksi(self):
        return "Pengeluaran"


JENIS_TRANSAKSI = {
    "pemasukan": Pemasukan,
    "pengeluaran": Pengeluaran,
}


def buat_transaksi(id_transaksi, keterangan, jumlah, tanggal, jenis, kategori="Umum"):
    """Membuat object Transaksi sesuai jenis, atau ValueError."""
    kelas = JENIS_TRANSAKSI.get(str(jenis).lower())
    if kelas is None:
        raise ValueError("Jenis harus pemasukan atau pengeluaran")
    return kelas(id_transaksi, keterangan, jumlah, tanggal, kategori)


def hitung_saldo(daftar_transaksi):
    """Saldo sama dengan total pemasukan dikurangi total pengeluaran."""
    total = 0
    for item in daftar_transaksi:
        total = total + item.efek_saldo()
    return total
