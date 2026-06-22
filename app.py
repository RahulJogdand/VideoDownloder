from fastapi import FastAPI, BackgroundTasks
from downloader import download_video

app = FastAPI()

# Start a download
@app.get("/download/")
def start_download(url: str, output: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(download_video, url, output)
    return {"status": "started", "url": url, "output": output}

# Health check
@app.get("/health/")
def health():
    return {"status": "ok"}
