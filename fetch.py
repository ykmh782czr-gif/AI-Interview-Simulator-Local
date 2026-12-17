"""Optional caption import for personal study."""
from pathlib import Path
from urllib.parse import urlparse, parse_qs

def collect(root, api):
    for line in (root/"SOURCES.md").read_text(encoding="utf8").splitlines():
        if not line[:2].isdigit():
            continue
        key, title, url = line.split(" | ")
        if key == "02":
            continue
        path = root/"materials"/(key+".txt")
        if path.exists():
            print(key, "Already exists, skipped")
            continue
        video = parse_qs(urlparse(url).query)["v"][0]
        try:
            rows = []
            for item in api.fetch(video, languages=["en", "en-US", "en-GB"]):
                minutes, seconds = divmod(int(item.start), 60)
                if item.text.strip():
                    rows.append(f"[{minutes:02}:{seconds:02}] {item.text.strip()}")
            if not rows:
                print(key, "No captions")
                continue
            with path.open("x", encoding="utf8") as out:
                out.write(title+"\n"+url+"\n"+"\n".join(rows)+"\n")
            print(key, "Saved", len(rows), "segments")
        except Exception as error:
            print(key, type(error).__name__, "Add manually if needed.")
            if type(error).__name__ in ("RequestBlocked","IpBlocked","TooManyRequests"):
                break

if __name__ == "__main__":
    from youtube_transcript_api import YouTubeTranscriptApi
    collect(Path(__file__).resolve().parent, YouTubeTranscriptApi())
