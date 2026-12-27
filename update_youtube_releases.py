import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

CHANNEL_ID = "UCeBbEZPOxKpO8qjEUJ65sFw"
FEED_URL = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"
OUTPUT = Path(__file__).resolve().parent / "youtube-releases.json"
NAMESPACES = {
    "atom": "http://www.w3.org/2005/Atom",
    "yt": "http://www.youtube.com/xml/schemas/2015",
}


def main():
    request = urllib.request.Request(
        FEED_URL,
        headers={"User-Agent": "CheemaYMusicSite/1.0"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        feed = ET.fromstring(response.read())

    videos = []
    for entry in feed.findall("atom:entry", NAMESPACES):
        video_id = entry.findtext("yt:videoId", default="", namespaces=NAMESPACES)
        title = entry.findtext("atom:title", default="", namespaces=NAMESPACES)
        published = entry.findtext("atom:published", default="", namespaces=NAMESPACES)
        if not re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id) or not title:
            raise ValueError("The official YouTube feed contains an invalid video entry.")
        videos.append({
            "videoId": video_id,
            "title": title,
            "published": published,
        })

    data = {
        "channelId": CHANNEL_ID,
        "updatedAt": datetime.now(timezone.utc).isoformat(),
        "videos": videos[:15],
    }
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {len(data['videos'])} latest videos from the official channel feed.")


if __name__ == "__main__":
    main()
