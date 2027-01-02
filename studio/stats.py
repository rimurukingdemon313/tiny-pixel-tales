"""Read-only: collect what viewers see and how each short is doing.   python studio/stats.py

Writes stats.json  {slug: {"id", "title", "privacy", "days": {"YYYY-MM-DD": [views, likes, comments]}}}
and channel.json   {"title", "handle", "description", "country", "keywords", "picture", "banner", "subscribers", ...}
Nothing here changes the channel or a video. Needs the same three secrets as the uploader."""
import json, pathlib, sys, time

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import upload as u  # noqa: E402

ROOT = u.ROOT
STATS, CHANNEL = ROOT / "stats.json", ROOT / "channel.json"


def get(path, auth):
    return json.loads(u.call("GET", f"{u.API}/youtube/v3/{path}", headers=auth)[2])


def main():
    auth = {"Authorization": "Bearer " + u.token()}
    ch = get("channels?part=snippet,brandingSettings,statistics,status&mine=true", auth).get("items", [])
    if ch:
        c = ch[0]
        sn, br, st = c["snippet"], c.get("brandingSettings", {}), c.get("statistics", {})
        CHANNEL.write_text(json.dumps({
            "id": c["id"], "title": sn.get("title"), "handle": sn.get("customUrl"),
            "description": sn.get("description"), "country": sn.get("country") or br.get("channel", {}).get("country"),
            "keywords": br.get("channel", {}).get("keywords"),
            "picture": (sn.get("thumbnails", {}).get("high") or {}).get("url"),
            "banner": br.get("image", {}).get("bannerExternalUrl"),
            "made_for_kids": c.get("status", {}).get("madeForKids"),
            "subscribers": int(st.get("subscriberCount", 0)), "views": int(st.get("viewCount", 0)),
            "videos": int(st.get("videoCount", 0)), "seen": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime())},
            ensure_ascii=False, indent=1) + "\n")
    pub = u.state()
    ids = {v["id"]: slug for slug, v in pub.items() if v.get("id")}
    stats = json.loads(STATS.read_text()) if STATS.exists() else {}
    day = time.strftime("%Y-%m-%d", time.gmtime())
    idl = list(ids)
    for i in range(0, len(idl), 50):
        r = get("videos?part=statistics,status,snippet,contentDetails&id=" + ",".join(idl[i:i + 50]), auth)
        for v in r.get("items", []):
            slug = ids[v["id"]]
            s = stats.setdefault(slug, {"id": v["id"], "days": {}})
            s["title"] = v["snippet"]["title"]
            s["privacy"] = v["status"]["privacyStatus"]
            s["public_at"] = v["status"].get("publishAt") or s.get("public_at")
            s["made_for_kids"] = v["status"].get("madeForKids")
            vs, cd = v["status"], v.get("contentDetails", {})
            s["state"] = {k: x for k, x in dict(upload=vs.get("uploadStatus"), rejected=vs.get("rejectionReason"), failed=vs.get("failureReason"),
                          length=cd.get("duration"), blocked=cd.get("regionRestriction"), rating=cd.get("contentRating") or None).items() if x}
            st = v.get("statistics", {})
            s["days"][day] = [int(st.get("viewCount", 0)), int(st.get("likeCount", 0)), int(st.get("commentCount", 0))]
            s["seen"] = time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime())
    STATS.write_text(json.dumps(stats, ensure_ascii=False, indent=1) + "\n")
    for slug, s in stats.items():
        last = s["days"][max(s["days"])] if s.get("days") else [0, 0, 0]
        print(f"{slug:18} {s.get('privacy'):8} views {last[0]:>7} likes {last[1]:>5}  public at {s.get('public_at')}")


if __name__ == "__main__":
    main()
