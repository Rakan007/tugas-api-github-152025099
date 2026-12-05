from flask import Flask, jsonify, request

app = Flask(__name__)

mahasiswa = [
    {"id": 1, "nama": "Rakan", "nim": "152025099", "jurusan": "Informatika"},
    {"id": 2, "nama": "Indri", "nim": "152025009", "jurusan": "Informatika"},
]


@app.route("/mahasiswa", methods=["GET"])
def semua_mahasiswa():
    return jsonify(mahasiswa), 200


@app.route("/mahasiswa/<int:id_mahasiswa>", methods=["GET"])
def cari_mahasiswa(id_mahasiswa):
    for data in mahasiswa:
        if data["id"] == id_mahasiswa:
            return jsonify(data), 200

    return jsonify({"pesan": "Data mahasiswa tidak ditemukan"}), 404


@app.route("/mahasiswa", methods=["POST"])
def tambah_mahasiswa():
    data_baru = request.get_json(silent=True) or {}

    if not data_baru.get("nama") or not data_baru.get("nim"):
        return jsonify({"pesan": "Nama dan NIM harus diisi"}), 400

    id_baru = max(data["id"] for data in mahasiswa) + 1
    data = {
        "id": id_baru,
        "nama": data_baru["nama"],
        "nim": data_baru["nim"],
        "jurusan": data_baru.get("jurusan", ""),
    }
    mahasiswa.append(data)

    return jsonify(data), 201


@app.route("/mahasiswa/<int:id_mahasiswa>", methods=["PUT"])
def ubah_mahasiswa(id_mahasiswa):
    data_baru = request.get_json(silent=True) or {}

    for data in mahasiswa:
        if data["id"] == id_mahasiswa:
            data["nama"] = data_baru.get("nama", data["nama"])
            data["nim"] = data_baru.get("nim", data["nim"])
            data["jurusan"] = data_baru.get("jurusan", data["jurusan"])
            return jsonify(data), 200

    return jsonify({"pesan": "Data mahasiswa tidak ditemukan"}), 404


@app.route("/mahasiswa/<int:id_mahasiswa>", methods=["DELETE"])
def hapus_mahasiswa(id_mahasiswa):
    for data in mahasiswa:
        if data["id"] == id_mahasiswa:
            mahasiswa.remove(data)
            return jsonify({"pesan": "Data mahasiswa berhasil dihapus"}), 200

    return jsonify({"pesan": "Data mahasiswa tidak ditemukan"}), 404


if __name__ == "__main__":
    app.run(debug=True)
