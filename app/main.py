"""Titik masuk Kas Kita, Flask REST API JSON.

Arsitektur: Client browser atau curl menuju Flask API menuju
model di app/model.py, validasi di app/schemas.py, dan data
di app/database.py.

Error handling: setiap route dibungkus try except. Validasi input
kosong menuju 400, data tidak ditemukan menuju 404, error tak
terduga menuju 500.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, jsonify, render_template, request, send_file
from flask_swagger_ui import get_swaggerui_blueprint

from app.database import id_berikutnya, seed_data, transaksi_db
from app.model import buat_transaksi, hitung_saldo
from app.schemas import parse_jumlah, parse_tanggal, wajib_isi

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")

app = Flask(
    __name__,
    template_folder=FRONTEND_DIR,
    static_folder=FRONTEND_DIR,
    static_url_path="/static",
)

SWAGGER_URL = "/api/docs"
API_URL = "/api/swagger.json"
swaggerui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={"app_name": "Kas Kita API"},
)
app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)

seed_data()


@app.route("/api/swagger.json")
def swagger_json():
    return send_file(
        os.path.join(BASE_DIR, "swagger.json"),
        mimetype="application/json",
    )


@app.errorhandler(400)
def error_400(error):
    return jsonify({"error": "Bad Request", "pesan": str(error)}), 400


@app.errorhandler(404)
def error_404(error):
    return jsonify({"error": "Not Found", "pesan": "Data tidak ditemukan"}), 404


@app.errorhandler(500)
def error_500(error):
    return jsonify({"error": "Internal Server Error", "pesan": "Terjadi kesalahan di server"}), 500


@app.route("/")
def beranda():
    return render_template("index.html")


@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "total_transaksi": len(transaksi_db)})


@app.route("/api/ringkasan")
def ringkasan():
    try:
        daftar = list(transaksi_db.values())
        total_masuk = 0
        total_keluar = 0
        for item in daftar:
            if item.jenis_transaksi() == "Pemasukan":
                total_masuk = total_masuk + item.jumlah
            else:
                total_keluar = total_keluar + item.jumlah
        return jsonify({
            "total_pemasukan": total_masuk,
            "total_pengeluaran": total_keluar,
            "saldo": hitung_saldo(daftar),
            "total_transaksi": len(daftar),
        })
    except Exception as e:
        return jsonify({"error": "Internal Server Error", "pesan": str(e)}), 500


@app.route("/api/transaksi", methods=["GET"])
def daftar_transaksi():
    try:
        jenis = request.args.get("jenis", "").lower()
        cari = request.args.get("cari", "").lower()
        hasil = []
        for item in transaksi_db.values():
            if jenis and item.jenis_transaksi().lower() != jenis:
                continue
            if cari and cari not in item.keterangan.lower() and cari not in item.kategori.lower():
                continue
            hasil.append(item.to_dict())
        return jsonify(hasil)
    except Exception as e:
        return jsonify({"error": "Internal Server Error", "pesan": str(e)}), 500


@app.route("/api/transaksi/<id_transaksi>", methods=["GET"])
def detail_transaksi(id_transaksi):
    try:
        item = transaksi_db.get(id_transaksi)
        if item is None:
            return jsonify({"error": "Not Found", "pesan": "Transaksi " + id_transaksi + " tidak ditemukan"}), 404
        return jsonify(item.to_dict())
    except Exception as e:
        return jsonify({"error": "Internal Server Error", "pesan": str(e)}), 500


@app.route("/api/transaksi", methods=["POST"])
def tambah_transaksi():
    try:
        data = request.get_json(force=True)
        keterangan = wajib_isi(data, "keterangan")
        jenis = wajib_isi(data, "jenis")
        jumlah = parse_jumlah(data)
        tanggal = parse_tanggal(data.get("tanggal"))
        kategori = data.get("kategori") or "Umum"
        id_transaksi = id_berikutnya()
        item = buat_transaksi(id_transaksi, keterangan, jumlah, tanggal, jenis, kategori)
        transaksi_db[id_transaksi] = item
        return jsonify(item.to_dict()), 201
    except ValueError as e:
        return jsonify({"error": "Bad Request", "pesan": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "Internal Server Error", "pesan": str(e)}), 500


@app.route("/api/transaksi/<id_transaksi>", methods=["DELETE"])
def hapus_transaksi(id_transaksi):
    try:
        if id_transaksi not in transaksi_db:
            return jsonify({"error": "Not Found", "pesan": "Transaksi " + id_transaksi + " tidak ditemukan"}), 404
        del transaksi_db[id_transaksi]
        return jsonify({"pesan": "Transaksi " + id_transaksi + " berhasil dihapus"})
    except Exception as e:
        return jsonify({"error": "Internal Server Error", "pesan": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
