from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import yt_dlp
import os
import uuid

app = Flask(__name__)
CORS(app) 

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

@app.route('/download', methods=['GET'])
def download_video():
    url = request.args.get('url')
    format_type = request.args.get('format', 'mp4')

    if not url:
        return jsonify({"success": False, "message": "URL tidak boleh kosong"}), 400

    file_id = str(uuid.uuid4())
    
    ydl_opts = {
        'outtmpl': f'{DOWNLOAD_DIR}/{file_id}.%(ext)s',
        'quiet': True,
        'no_warnings': True,
    }

    if format_type == 'mp3':
        ydl_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })
        ext = 'mp3'
    else:
        ydl_opts.update({
            'format': 'best[ext=mp4]/best', # Memaksa unduh 1 file utuh tanpa perlu digabungkan
        })
        ext = 'mp4'

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            title = info.get('title', 'video').replace('/', '_').replace('\\', '_').replace('"', '')
            download_name = f"{title}.{ext}"
            file_path = f"{DOWNLOAD_DIR}/{file_id}.{ext}"

            return send_file(file_path, as_attachment=True, download_name=download_name)

    except Exception as e:
        return jsonify({"success": False, "message": "Gagal mengunduh: " + str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)