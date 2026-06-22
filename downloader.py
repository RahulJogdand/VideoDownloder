import ffmpeg

def download_video(url: str, output: str):
    try:
        if url.endswith((".mp4", ".webm")):
            # Direct file download
            import requests
            r = requests.get(url, stream=True)
            with open(output, "wb") as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)

        elif url.endswith(".m3u8"):
            # HLS stream download
            (
                ffmpeg
                .input(url)
                .output(output, format="mp4", codec="copy")
                .run()
            )
        else:
            print(f"Unsupported format: {url}")

    except Exception as e:
        print(f"Download failed: {e}")
