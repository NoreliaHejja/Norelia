#!/usr/bin/env python3
"""Videó feltöltése egy élő Etsy-listinghez (ÉLETTEL TELI KÉPEK + VIDEÓ szabály).
  python3 scripts/etsy_video.py <listing_id> <video.mp4|URL> [mentés_ide.mp4]"""
import sys, requests
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from etsy_oauth import get_access_token, CONF, _apikey

API = "https://api.etsy.com/v3/application"


def main(lid, src, save=None):
    if src.startswith("http"):
        data = requests.get(src, timeout=120).content
        if save: Path(save).parent.mkdir(parents=True, exist_ok=True); Path(save).write_bytes(data)
    else:
        data = Path(src).read_bytes()
    shop = (CONF / "shop_id").read_text().strip()
    h = {"x-api-key": _apikey(), "Authorization": f"Bearer {get_access_token()}"}
    r = requests.post(f"{API}/shops/{shop}/listings/{lid}/videos", headers=h,
                      files={"video": ("video.mp4", data, "video/mp4")}, data={"name": "video.mp4"}, timeout=300)
    print(lid, r.status_code, r.json().get("video_state", r.text[:200]))


if __name__ == "__main__":
    main(*sys.argv[1:4])
