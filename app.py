from flask import Flask, send_from_directory
from pathlib import Path

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent

@app.route("/")
def pembeli():
    return send_from_directory(BASE_DIR, "index.html")

@app.route("/seller")
def dashboard_penjual():
    # Dashboard penjual menggunakan halaman yang sama dengan parameter role.
    return send_from_directory(BASE_DIR, "index.html", query_string=True)

@app.route("/<path:filename>")
def static_files(filename):
    # Melayani aset seperti qris.png dari folder project.
    return send_from_directory(BASE_DIR, filename)

if __name__ == "__main__":
    # Host 0.0.0.0 diperlukan agar dapat diakses oleh hosting/container.
    app.run(host="0.0.0.0", port=7860, debug=False)
