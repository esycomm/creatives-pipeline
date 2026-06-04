#!/usr/bin/env python3
"""Batch process all images in input/ → videos in output/."""
import os, subprocess, sys
from pathlib import Path

INPUT = Path(__file__).parent.parent / "input"
SCRIPT = Path(__file__).parent / "higgsfield_img2video.py"

images = list(INPUT.glob("*.jpg")) + list(INPUT.glob("*.png")) + list(INPUT.glob("*.jpeg"))
if not images:
    print("No images found in input/")
    sys.exit(0)

print(f"Processing {len(images)} images...")
for img in images:
    print(f"\n→ {img.name}")
    subprocess.run([sys.executable, str(SCRIPT), str(img)], check=False)

print("\nDone.")
