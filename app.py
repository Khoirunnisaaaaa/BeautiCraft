
from flask import Flask, request, jsonify
from bouquet import Bouquet, BouquetPremium

app = Flask(__name__)

# Data katalog buket
buket1 = Bouquet("Buket Mawar", 50000, 10)
buket2 = Bouquet("Buket Boneka", 75000, 5)
buket3 = BouquetPremium("Buket Premium", 150000, 5, "Boneka Mini")

daftar_buket = [buket1, buket2, buket3]

# Data pesanan sementara
daftar_pesanan = []


@app.route("/")
def beranda():
    return "Selamat datang di Beauti Craft!"


@app.route("/buket", methods=["GET"])
def tampilkan_buket():
    data = []

    for buket in daftar_buket:
        data.append(buket.tampilkan_info())

    return jsonify(data), 200


@app.route("/pesan", methods=["POST"])
def buat_pesanan():
    try:
        data = request.get_json()

        if data is None:
            return jsonify({
                "error": "Data harus dalam format JSON"
            }), 400

        nama_buket = data.get("nama_buket")
        jumlah = data.get("jumlah")

        if not isinstance(nama_buket, str) or not nama_buket.strip():
            return jsonify({
                "error": "Nama buket wajib diisi"
            }), 400

        if isinstance(jumlah, bool) or not isinstance(jumlah, int):
            return jsonify({
                "error": "Jumlah harus berupa bilangan bulat"
            }), 400

        # Mencari buket berdasarkan nama
        buket_dipilih = None

        for buket in daftar_buket:
            info = buket.tampilkan_info()

            if info["nama"].lower() == nama_buket.strip().lower():
                buket_dipilih = buket
                break

        if buket_dipilih is None:
            return jsonify({
                "error": "Buket tidak ditemukan"
            }), 404

        # Menghitung total harga
        total = buket_dipilih.hitung_total(jumlah)

        # Membuat data pesanan
        pesanan = {
            "id": len(daftar_pesanan) + 1,
            "nama_buket": nama_buket.strip(),
            "jumlah": jumlah,
            "total_harga": total
        }

        daftar_pesanan.append(pesanan)

        return jsonify({
            "message": "Pesanan berhasil dibuat",
            "pesanan": pesanan
        }), 201

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400

    except Exception:
        return jsonify({
            "error": "Terjadi kesalahan pada server"
        }), 500


@app.route("/pesanan", methods=["GET"])
def tampilkan_pesanan():
    return jsonify(daftar_pesanan), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
