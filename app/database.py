"""Database Kas Kita, penyimpanan sementara di memori.

Data disimpan di Dictionary transaksi_db, bukan di database
permanen. Kalau aplikasi dimatikan, data kembali ke data awal.
"""

from datetime import date

from app.model import buat_transaksi

transaksi_db = {}


def id_berikutnya():
    """ID baru selalu satu lebih besar dari nomor terbesar yang ada,
    supaya hapus lalu tambah tidak menimpa transaksi lain."""
    nomor = [int(k[1:]) for k in transaksi_db.keys()]
    return "T" + str((max(nomor) if nomor else 0) + 1).zfill(3)


def seed_data():
    """Isi data awal 6 transaksi supaya demo langsung ada isinya."""
    if transaksi_db:
        return
    data_awal = [
        ("T001", "Uang saku mingguan", 50000, "2026-11-30", "pemasukan", "Uang Saku"),
        ("T002", "Jajan kantin", 15000, "2026-11-30", "pengeluaran", "Jajan"),
        ("T003", "Beli buku tulis", 20000, "2026-12-01", "pengeluaran", "Sekolah"),
        ("T004", "Uang saku tambahan", 20000, "2026-12-01", "pemasukan", "Uang Saku"),
        ("T005", "Ongkos ojek", 10000, "2026-12-02", "pengeluaran", "Transport"),
        ("T006", "Beli pulsa", 15000, "2026-12-02", "pengeluaran", "Pulsa"),
    ]
    for id_transaksi, keterangan, jumlah, tanggal_teks, jenis, kategori in data_awal:
        tahun, bulan, hari = [int(x) for x in tanggal_teks.split("-")]
        tanggal = date(tahun, bulan, hari)
        transaksi_db[id_transaksi] = buat_transaksi(
            id_transaksi, keterangan, jumlah, tanggal, jenis, kategori
        )
