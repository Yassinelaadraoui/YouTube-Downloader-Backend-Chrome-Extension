document.getElementById("downloadBtn").addEventListener("click", async () => {
  const link = document.getElementById("yt-link").value;
  const status = document.getElementById("status");

  if (!link) {
    status.textContent = "Please paste a YouTube link.";
    return;
  }

  status.textContent = "Processing...";

  try {
    const response = await fetch("https://yt-downloader-760807110202.us-central1.run.app/download", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url: link })
    });

    const data = await response.json();

    if (data.success) {
      // Force browser download
      chrome.downloads.download({
        url: data.downloadUrl,
        filename: "video.mp4",
        saveAs: true
      });
      status.textContent = "Download started!";
    } else {
      status.textContent = "Failed to process video.";
    }
  } catch (err) {
    console.error(err);
    status.textContent = "Error contacting backend.";
  }
});
