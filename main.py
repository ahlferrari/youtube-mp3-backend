from flask import Flask, request, send_file
from yt_dlp import YoutubeDL
from flask_cors import CORS 
import os

app = Flask(__name__)

@app.route("/download", methods=["POST"])
def download():
    data = request.json
    url = data.get("url")
    if not url:
        return {"error": "URL inválida"}, 400

    output_path = "downloads"
    os.makedirs(output_path, exist_ok=True)
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": f"{output_path}/%(title)s.%(ext)s",
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
    }

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        title = info.get("title", "audio")
        file_path = f"{output_path}/{title}.mp3"

    return send_file(file_path, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

CORS(app)  # 👈 habilita CORS para todas as rotas
