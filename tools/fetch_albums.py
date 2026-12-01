"""Download every photo from the public Google Photos share links in img/albums.txt.

Each line is "album-name|https://photos.app.goo.gl/...". Photos land in
img/incoming/<album-name>/NN.jpg (longest side about 2000 px) so they can be
reviewed; the good ones are then copied into img/ by hand and incoming/ deleted.
Runs on GitHub Actions (.github/workflows/fetch-albums.yml).
"""
import re, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()

for line in (ROOT / "img" / "albums.txt").read_text().splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    name, link = line.split("|", 1)
    html = get(link).decode("utf-8", "replace")
    urls = []
    for u in re.findall(r'https://lh3\.googleusercontent\.com/pw/[A-Za-z0-9_\-]+', html):
        if u not in urls:
            urls.append(u)
    out = ROOT / "img" / "incoming" / name
    out.mkdir(parents=True, exist_ok=True)
    print(name, len(urls), "photos")
    for i, u in enumerate(urls, 1):
        try:
            (out / f"{i:02d}.jpg").write_bytes(get(u + "=w2000-h2000"))
        except Exception as e:
            print("failed", i, e)
