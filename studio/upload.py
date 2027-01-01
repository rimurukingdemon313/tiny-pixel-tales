"""Upload a finished video to YouTube.

    python studio/upload.py check        is the channel connection alive?
    python studio/upload.py <out_dir>    upload video.mp4 with meta.json
    python studio/upload.py next         print the next slug that is not published yet

Secrets: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN. Settings live in settings.json (upload on/off, privacy,
the daily slot in UTC). A public upload goes up private and YouTube makes it public at the next slot.
"""
import json, os, pathlib, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
STATE = ROOT / "published.json"
API = "https://www.googleapis.com"
CHUNK = 16 * 1024 * 1024


def call(method, url, body=None, headers=None, ok=(200, 201)):
    req = urllib.request.Request(url, data=body, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        text = e.read()
        if e.code in ok:
            return e.code, dict(e.headers), text
        raise RuntimeError(f"HTTP {e.code} from {urllib.parse.urlsplit(url).path}: {text[:600].decode(errors='replace')}") from None


LIFE = {}


def token():
    form = {"client_id": os.environ["YT_CLIENT_ID"].strip(), "client_secret": os.environ["YT_CLIENT_SECRET"].strip(),
            "refresh_token": os.environ["YT_REFRESH_TOKEN"].strip(), "grant_type": "refresh_token"}
    r = json.loads(call("POST", "https://oauth2.googleapis.com/token", urllib.parse.urlencode(form).encode())[2])
    LIFE.update(fields=sorted(r), left=r.get("refresh_token_expires_in"))      # never the tokens themselves
    return r["access_token"]


def state():
    return json.loads(STATE.read_text()) if STATE.exists() else {}


def save(s):
    STATE.write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n")


def settings():
    f = ROOT / "settings.json"
    return json.loads(f.read_text()) if f.exists() else {}


def next_slot(now=None):
    """The next free daily slot (UTC, from settings.json "slots_utc") at least 20 minutes away, as epoch seconds.
    A slot already given to a scheduled video in published.json is skipped."""
    now = now or time.time()
    slots = settings().get("slots_utc") or [settings().get("slot_utc", "17:10")]
    taken = {v.get("public_at") for v in state().values() if v.get("public_at")}
    day = time.gmtime(now)
    midnight = time.mktime((day.tm_year, day.tm_mon, day.tm_mday, 0, 0, 0, 0, 0, 0)) - time.timezone
    for d in range(0, 30):
        for sl in sorted(slots):
            hh, mm = (int(v) for v in sl.split(":"))
            t = midnight + d * 86400 + hh * 3600 + mm * 60
            if t >= now + 20 * 60 and time.strftime("%Y-%m-%dT%H:%M:00Z", time.gmtime(t)) not in taken:
                return t
    raise RuntimeError("no free slot in the next 30 days")


def on_channel(title, auth):
    """Is a video with this exact title already on the channel (its newest 50 uploads)?"""
    ch = json.loads(call("GET", f"{API}/youtube/v3/channels?part=contentDetails&mine=true", headers=auth)[2])
    items = ch.get("items") or []
    if not items:
        return False
    up = items[0]["contentDetails"]["relatedPlaylists"]["uploads"]
    try:
        pl = json.loads(call("GET", f"{API}/youtube/v3/playlistItems?part=snippet&maxResults=50&playlistId={up}",
                             headers=auth)[2])
    except RuntimeError as exc:                          # a brand-new channel has no uploads list yet
        if "HTTP 404" in str(exc):
            return False
        raise
    return any(i["snippet"]["title"].strip() == title.strip() for i in pl.get("items", []))


def next_slug():
    done = state()
    for e in json.loads((ROOT / "queue.json").read_text()):
        if e["slug"] not in done and e.get("ready"):
            return e["slug"]
    return ""


def send(session, path, auth):
    """Resumable upload: after a failure, ask YouTube what it holds and continue from there."""
    size, sent, failures = path.stat().st_size, 0, 0
    with path.open("rb") as f:
        while True:
            f.seek(sent)
            data = f.read(CHUNK)
            try:
                rng = f"bytes {sent}-{sent + len(data) - 1}/{size}" if data else f"bytes */{size}"
                code, head, body = call("PUT", session, data, {**auth, "Content-Range": rng}, ok=(308,))
            except (RuntimeError, OSError) as exc:
                failures += 1
                if failures > 8:
                    raise
                print("upload interrupted, resuming:", exc)
                time.sleep(min(5 * 2 ** failures, 120))
                try:
                    code, head, body = call("PUT", session, b"", {**auth, "Content-Range": f"bytes */{size}"}, ok=(308,))
                except (RuntimeError, OSError):
                    continue
            if code != 308:
                return json.loads(body)
            head = {k.lower(): v for k, v in head.items()}
            sent = int(head["range"].split("-")[1]) + 1 if "range" in head else 0


def main(out):
    out = pathlib.Path(out)
    meta = json.loads((out / "meta.json").read_text())
    privacy = os.environ.get("PRIVACY") or settings().get("privacy") or "private"
    if privacy not in ("private", "unlisted", "public"):
        sys.exit("PRIVACY must be private, unlisted or public")
    s = state()
    if meta["slug"] in s:
        sys.exit(f"{meta['slug']} is already in published.json")
    auth = {"Authorization": "Bearer " + token()}
    if on_channel(meta["title"], auth):
        s[meta["slug"]] = {"status": "done", "note": "same title already on the channel; not uploaded again",
                           "at": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime())}
        save(s)
        print("SKIPPED: a video titled", repr(meta["title"]), "is already on the channel")
        return
    body = json.dumps({
        "snippet": {"title": meta["title"], "description": meta["description"], "tags": meta["tags"],
                    "categoryId": meta.get("category", "1"), "defaultLanguage": "en", "defaultAudioLanguage": "en"},
        "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False, "license": "youtube"},
        **({"localizations": meta["localizations"]} if meta.get("localizations") else {})}).encode()
    parts = "snippet,status" + (",localizations" if meta.get("localizations") else "")
    video = out / "video.mp4"
    goes = None
    if privacy == "public":                  # YouTube makes it public at the slot
        goes = time.strftime("%Y-%m-%dT%H:%M:00Z", time.gmtime(next_slot()))
        b = json.loads(body); b["status"].update(privacyStatus="private", publishAt=goes); body = json.dumps(b).encode()
    s[meta["slug"]] = {"status": "uploading", "at": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime())}
    save(s)
    try:
        head = call("POST", f"{API}/upload/youtube/v3/videos?uploadType=resumable&part={parts}", body,
                    {**auth, "Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Type": "video/mp4",
                     "X-Upload-Content-Length": str(video.stat().st_size)})[1]
    except RuntimeError as exc:  # refused at the door: nothing was sent, so it can go out later
        s.pop(meta["slug"]); save(s)
        print(f"YouTube refused {meta['slug']}: {exc}")
        rf = ROOT / "refused.json"
        log = json.loads(rf.read_text()) if rf.exists() else []
        log.append({"slug": meta["slug"], "at": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime()), "reason": str(exc)[:400]})
        rf.write_text(json.dumps(log[-20:], indent=1) + "\n")
        sys.exit(3 if "xceeded" in str(exc) or "HTTP 429" in str(exc) else 1)
    done = send({k.lower(): v for k, v in head.items()}["location"], video, auth)
    st = done.get("status", {})
    s[meta["slug"]] = {"status": "done", "id": done["id"], "privacy": st.get("privacyStatus"),
                       "public_at": st.get("publishAt"), "upload": st.get("uploadStatus"),
                       "title": meta["title"], "at": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime())}
    save(s)
    print("UPLOADED https://youtu.be/" + done["id"], "as", st.get("privacyStatus"), "public at", st.get("publishAt"))
    if goes and not st.get("publishAt"):
        print("WARNING: YouTube kept it private with no publish time. The API project may need YouTube's audit.")


if __name__ == "__main__":
    if sys.argv[1] == "check":
        t = token()
        r = json.loads(call("GET", f"{API}/youtube/v3/channels?part=snippet&mine=true",
                            headers={"Authorization": f"Bearer {t}"})[2])
        names = [c["snippet"]["title"] for c in r.get("items", [])]
        print("YouTube connection is alive. Channel:", ", ".join(names) or "none found")
        left = LIFE.get("left")
        print("Sign-in end date:", f"in {left / 86400:.1f} days (the Google project is probably still in Testing)" if left
              else "none given by Google", "| answer fields:", ", ".join(LIFE["fields"]))
    elif sys.argv[1] == "next":
        print(next_slug())
    else:
        main(sys.argv[1])
