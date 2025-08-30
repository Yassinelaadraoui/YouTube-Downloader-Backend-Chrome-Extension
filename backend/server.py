from flask import Flask, request, send_file
import yt_dlp
import tempfile
import os

app = Flask(__name__)

# Optional: path to cookies file (if needed for age-restricted videos)
COOKIES_FILE = "/app/cookies.txt"  # mounted secret

@app.route("/download", methods=["POST"])
def download():
    url = request.json.get("url")
    if not url:
        return {"error": "No URL provided"}, 400

    tmp_dir = tempfile.mkdtemp()
    tmp_file = os.path.join(tmp_dir, "%(title)s.%(ext)s")

    ydl_opts = {
        "outtmpl": tmp_file,
        "format": "bestvideo+bestaudio/best",
    }

    # Use cookies if available
    if os.path.exists(COOKIES_FILE):
        ydl_opts["cookiefile"] = COOKIES_FILE

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            downloaded_file = ydl.prepare_filename(info)
        return send_file(downloaded_file, as_attachment=True)
    except Exception as e:
        return {"error": str(e)}, 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
