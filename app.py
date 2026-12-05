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


if __name__ == "__main__":
    app.run(debug=True)
