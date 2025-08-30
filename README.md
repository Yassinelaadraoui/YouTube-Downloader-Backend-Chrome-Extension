
# 📥 YouTube Downloader Backend + Chrome Extension

This project is a backend service that downloads YouTube videos using [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) and serves them over a simple REST API built with **Flask**.

It also includes a lightweight **Chrome Extension** that interacts with the backend, making it possible to download videos directly from the browser.

---

## 🚀 Features

* Download videos or audio from YouTube using `yt-dlp`
* REST API built with Flask
* Easy to run locally with Docker
* Deployable to Google Cloud Run
* Supports authenticated downloads with `cookies.txt`
* **Chrome Extension** to trigger downloads from YouTube pages

---

## 🛠️ Prerequisites

Before you start, make sure you have installed:

* [Docker](https://docs.docker.com/get-docker/)
* [Python 3.9+](https://www.python.org/downloads/) (if running without Docker)
* [gcloud CLI](https://cloud.google.com/sdk/docs/install) (if deploying to GCP)
* [Google Chrome](https://www.google.com/chrome/) (for using the extension)

---

## 📂 Project Structure

```
backend/
│── app.py              # Main Flask app
│── requirements.txt    # Python dependencies
│── Dockerfile          # Docker build config
│── cookies.txt         # (optional) YouTube cookies for private downloads

extension/
│── manifest.json       # Chrome extension manifest
│── popup.html          # Extension popup UI
│── popup.js            # Handles button click → API request
│── icon.png            # Extension icon
```

---

## ▶️ Run Locally (without Docker)

1. Clone the repo:

   ```bash
   git clone https://github.com/YOUR_USERNAME/yt-downloader.git
   cd yt-downloader/backend
   ```

2. Create a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```

3. Install dependencies:

   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Run the app:

   ```bash
   python app.py
   ```

5. The server will be available at:

   ```
   http://localhost:8080
   ```

---

## 🐳 Run with Docker

1. Build the image:

   ```bash
   docker build -t yt-downloader .
   ```

2. Run the container:

   ```bash
   docker run -p 8080:8080 yt-downloader
   ```

3. Open the API in your browser:

   ```
   http://localhost:8080
   ```

---

## ☁️ Deploy to Google Cloud Run

1. Authenticate with GCP:

   ```bash
   gcloud auth login
   gcloud config set project yt-downloader-470522
   ```

2. Enable Docker auth for Artifact Registry:

   ```bash
   gcloud auth configure-docker us-central1-docker.pkg.dev
   ```

3. Build & push the image:

   ```bash
   docker build -t us-central1-docker.pkg.dev/yt-downloader-470522/yt-downloader-repo/yt-downloader:latest .
   docker push us-central1-docker.pkg.dev/yt-downloader-470522/yt-downloader-repo/yt-downloader:latest
   ```

4. Deploy to Cloud Run:

   ```bash
   gcloud run deploy yt-downloader \
     --image us-central1-docker.pkg.dev/yt-downloader-470522/yt-downloader-repo/yt-downloader:latest \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated \
     --update-secrets /app/cookies.txt=yt-cookies:latest
   ```

---

## 📡 API Usage

### Download a Video

```bash
curl -X POST http://localhost:8080/download \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=VIDEO_ID"}'
```

Response:

```json
{
  "status": "success",
  "message": "Video downloaded successfully",
  "file": "VIDEO_ID.mp4"
}
```

---

## 🧩 Chrome Extension (Optional)

You can use the included **Chrome extension** to trigger downloads directly from YouTube pages.

1. Open **Google Chrome**.
2. Navigate to:

   ```
   chrome://extensions
   ```
3. Enable **Developer Mode** (toggle in top-right).
4. Click **Load unpacked** and select the `extension/` folder from this repo.
5. The extension icon will appear in your browser toolbar.

➡️ When you’re on a YouTube video page, click the extension → it will send the video URL to your backend (`http://localhost:8080` or your deployed Cloud Run URL).

---

## 📝 Notes

* If downloading **age-restricted/private videos**, you’ll need to provide a valid `cookies.txt`.
* By default, Flask listens on **PORT=8080** (Cloud Run requirement).
* The extension uses `fetch()` to call the backend. Update the API URL in `popup.js` if you deploy it to Cloud Run.

