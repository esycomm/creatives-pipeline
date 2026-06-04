#!/usr/bin/env python3
"""Image-to-video via Higgsfield AI API."""
import os, sys, time, requests
from pathlib import Path

API_KEY = os.getenv("HIGGSFIELD_API_KEY")
BASE_URL = "https://api.higgsfield.ai/v1"

def upload_image(image_path: str) -> str:
    with open(image_path, "rb") as f:
        r = requests.post(
            f"{BASE_URL}/upload",
            headers={"Authorization": f"Bearer {API_KEY}"},
            files={"file": f}
        )
    r.raise_for_status()
    return r.json()["file_id"]

def generate_video(file_id: str, prompt: str = "", duration: int = 5, motion: str = "medium") -> str:
    r = requests.post(
        f"{BASE_URL}/image-to-video",
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json={"file_id": file_id, "prompt": prompt, "duration": duration, "motion_intensity": motion}
    )
    r.raise_for_status()
    return r.json()["job_id"]

def poll_and_download(job_id: str, output_path: str, interval: int = 5) -> str:
    while True:
        r = requests.get(
            f"{BASE_URL}/jobs/{job_id}",
            headers={"Authorization": f"Bearer {API_KEY}"}
        )
        r.raise_for_status()
        data = r.json()
        status = data.get("status")
        print(f"  status: {status}")
        if status == "completed":
            video_url = data["output_url"]
            video_data = requests.get(video_url).content
            with open(output_path, "wb") as f:
                f.write(video_data)
            return output_path
        elif status == "failed":
            raise RuntimeError(f"Job failed: {data.get('error')}")
        time.sleep(interval)

def main():
    if len(sys.argv) < 2:
        print("Usage: python higgsfield_img2video.py <image.jpg> [prompt] [duration=5] [motion=medium]")
        sys.exit(1)
    image_path = sys.argv[1]
    prompt = sys.argv[2] if len(sys.argv) > 2 else ""
    duration = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    motion = sys.argv[4] if len(sys.argv) > 4 else "medium"
    out_dir = Path(__file__).parent.parent / "output"
    out_dir.mkdir(exist_ok=True)
    out_path = str(out_dir / (Path(image_path).stem + "_video.mp4"))
    print(f"Uploading {image_path}...")
    file_id = upload_image(image_path)
    print(f"Generating video (job queued)...")
    job_id = generate_video(file_id, prompt, duration, motion)
    print(f"Polling job {job_id}...")
    result = poll_and_download(job_id, out_path)
    print(f"Saved: {result}")

if __name__ == "__main__":
    main()
