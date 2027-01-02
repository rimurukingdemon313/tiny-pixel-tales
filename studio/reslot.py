"""Move the videos that wait for their publish time onto the slots in settings.json, in the same order.

    python studio/reslot.py          Changes only the publish time of our own private, scheduled videos. Safe to run again:
                                     when every time already fits, it changes nothing."""
import json, pathlib, sys, time

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import upload as u  # noqa: E402

FMT = "%Y-%m-%dT%H:%M:00Z"


def slots(now, n):
    """the next n slots at least 20 minutes away"""
    out, day = [], int(now // 86400) * 86400
    times = sorted(u.settings()["slots_utc"])
    while len(out) < n:
        for sl in times:
            hh, mm = (int(v) for v in sl.split(":"))
            t = day + hh * 3600 + mm * 60
            if t >= now + 20 * 60:
                out.append(time.strftime(FMT, time.gmtime(t)))
        day += 86400
    return out[:n]


def plan(state, now):
    soon = time.strftime(FMT, time.gmtime(now + 20 * 60))
    wait = sorted((v["public_at"], k) for k, v in state.items() if v.get("id") and (v.get("public_at") or "") >= soon)
    return [(k, old, new) for (old, k), new in zip(wait, slots(now, len(wait))) if old != new]


def main():
    s = u.state()
    todo = plan(s, time.time())
    if not todo:
        print("every waiting video is already on a slot")
        return
    auth = {"Authorization": "Bearer " + u.token()}
    for slug, old, new in todo:
        vid = s[slug]["id"]
        st = json.loads(u.call("GET", f"{u.API}/youtube/v3/videos?part=status&id={vid}", headers=auth)[2])["items"][0]["status"]
        if st.get("privacyStatus") != "private" or not st.get("publishAt"):
            print(f"{slug}: not waiting any more, left alone")
            continue
        keep = {k: st[k] for k in ("license", "embeddable", "publicStatsViewable", "selfDeclaredMadeForKids") if k in st}
        body = json.dumps({"id": vid, "status": {**keep, "privacyStatus": "private", "publishAt": new}}).encode()
        r = json.loads(u.call("PUT", f"{u.API}/youtube/v3/videos?part=status", body,
                              {**auth, "Content-Type": "application/json; charset=UTF-8"})[2])
        s[slug]["public_at"] = r["status"].get("publishAt") or new
        u.save(s)
        print(f"{slug}: {old} -> {s[slug]['public_at']}")


if __name__ == "__main__":
    main()
