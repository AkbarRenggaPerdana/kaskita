"""Schemas Kas Kita, aturan bentuk dan validasi data masuk.

File ini hanya berisi validasi, tidak berisi logika saldo dan
tidak berisi penyimpanan data.
"""

from datetime import date


def wajib_isi(data, field):
    """Cek satu field wajib isi, kalau kosong menuju ValueError 400."""
    nilai = data.get(field)
    if nilai is None or (isinstance(nilai, str) and nilai.strip() == ""):
        raise ValueError("Field " + field + " wajib diisi")
    return nilai


def parse_jumlah(data):
    """Baca jumlah dari data masuk, harus angka dan lebih dari 0."""
    try:
        jumlah = int(data.get("jumlah", 0))
    except (TypeError, ValueError):
        raise ValueError("Field jumlah harus berupa angka")
    if jumlah <= 0:
        raise ValueError("Jumlah harus lebih dari 0")
    return jumlah


def parse_tanggal(tanggal_teks):
    """Baca tanggal dari teks, kosong berarti hari ini."""
    if not tanggal_teks:
        return date.today()
    try:
        tahun, bulan, hari = [int(x) for x in str(tanggal_teks).split("-")]
        return date(tahun, bulan, hari)
    except ValueError:
        raise ValueError("Format tanggal tidak valid")
