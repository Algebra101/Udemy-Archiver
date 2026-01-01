"""Download manager — handles static assets and HLS videos."""
import os, subprocess, tempfile, requests, m3u8
from tqdm import tqdm
from src.config import TIMEOUT

def download_asset(asset_url, output_path):
    """Generic binary downloader."""
    resp = requests.get(asset_url, stream=True, timeout=TIMEOUT)
    resp.raise_for_status()
    total = int(resp.headers.get("content-length", 0))
    with open(output_path, "wb") as f, tqdm(total=total, unit="B", unit_scale=True, desc=os.path.basename(output_path)) as bar:
        for chunk in resp.iter_content(1024):
            if chunk:
                f.write(chunk)
                bar.update(len(chunk))

def download_hls_stream(playlist_url, output_path):
    """Downloads HLS stream via ffmpeg using highest bandwidth variant."""
    manifest = m3u8.load(playlist_url)
    variant = max(manifest.playlists, key=lambda x: x.stream_info.bandwidth)
    stream_url = variant.uri
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp:
        cmd = ["ffmpeg", "-y", "-i", stream_url, "-c", "copy", tmp.name]
        subprocess.run(cmd, check=True)
        os.replace(tmp.name, output_path)
