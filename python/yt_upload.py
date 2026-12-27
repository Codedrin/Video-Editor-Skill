"""Mag-upload ng Short sa YouTube (DailyIdols) gamit ang YouTube Data API.

Walang credentials sa repo: binabasa ang OAuth client at token sa /root/.config/yt/ (client.json, token.json),
na gawa ng device login (google.com/device). Pag-expire ng access token, nire-refresh gamit ang refresh token.

Gamit:
  python3 python/yt_upload.py VIDEO.mp4 --title "..." --description-file desc.txt --tags "a,b,c" \
      --thumbnail thumb.jpg --publish-at "2026-12-28T08:00:00+08:00" [--comment "..."]
Kung walang --publish-at: private. Hindi kayang mag-pin ng comment ang API (gawin sa app).
"""
import argparse
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

CFG = os.path.expanduser("/root/.config/yt")


def _token():
    t = json.load(open(f"{CFG}/token.json"))
    if t.get("expires_at", 0) - time.time() > 120:
        return t["access_token"]
    c = json.load(open(f"{CFG}/client.json"))["installed"]
    data = urllib.parse.urlencode({"client_id": c["client_id"], "client_secret": c["client_secret"],
                                   "refresh_token": t["refresh_token"], "grant_type": "refresh_token"}).encode()
    r = json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", data))
    t["access_token"] = r["access_token"]
    t["expires_at"] = time.time() + r.get("expires_in", 3600)
    fd = os.open(f"{CFG}/token.json", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    os.write(fd, json.dumps(t).encode())
    os.close(fd)
    return t["access_token"]


def _req(method, url, body=None, headers=None):
    h = {"Authorization": "Bearer " + _token(), **(headers or {})}
    req = urllib.request.Request(url, data=body, headers=h, method=method)
    try:
        return urllib.request.urlopen(req)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code} sa {url.split('?')[0]}: {e.read().decode()[:500]}")


def upload(path, title, description, tags, publish_at=None, category="24"):
    status = {"privacyStatus": "private", "selfDeclaredMadeForKids": False}
    if publish_at:
        status["publishAt"] = datetime.fromisoformat(publish_at).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    meta = {"snippet": {"title": title, "description": description, "tags": tags, "categoryId": category},
            "status": status}
    size = os.path.getsize(path)
    r = _req("POST", "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
             json.dumps(meta).encode(), {"Content-Type": "application/json; charset=UTF-8",
                                         "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    loc = r.headers["Location"]
    with open(path, "rb") as f:
        r = _req("PUT", loc, f.read(), {"Content-Type": "video/mp4"})
    return json.load(r)


def set_thumbnail(video_id, thumb):
    with open(thumb, "rb") as f:
        _req("POST", f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={video_id}",
             f.read(), {"Content-Type": "image/jpeg"})


def comment(video_id, text):
    body = {"snippet": {"videoId": video_id, "topLevelComment": {"snippet": {"textOriginal": text}}}}
    return json.load(_req("POST", "https://www.googleapis.com/youtube/v3/commentThreads?part=snippet",
                          json.dumps(body).encode(), {"Content-Type": "application/json"}))


def status(video_id):
    r = json.load(_req("GET", f"https://www.googleapis.com/youtube/v3/videos?part=status,snippet&id={video_id}"))
    return r["items"][0]["status"] if r.get("items") else None


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--title", required=True)
    ap.add_argument("--description-file", required=True)
    ap.add_argument("--tags", default="")
    ap.add_argument("--thumbnail")
    ap.add_argument("--publish-at")
    ap.add_argument("--comment")
    a = ap.parse_args()
    v = upload(a.video, a.title, open(a.description_file).read().strip(),
               [t.strip() for t in a.tags.split(",") if t.strip()], a.publish_at)
    vid = v["id"]
    print("uploaded:", vid, "https://youtube.com/shorts/" + vid)
    if a.thumbnail:
        try:
            set_thumbnail(vid, a.thumbnail)
            print("thumbnail: ok")
        except SystemExit as e:
            print("thumbnail: hindi na-set ->", e)
    print("status:", json.dumps(status(vid)))
    if a.comment:
        try:
            comment(vid, a.comment)
            print("comment: na-post (i-pin mo sa app)")
        except SystemExit as e:
            print("comment: hindi na-post ->", e)
