"""Learn from our own views which kinds of short to make and post more of.   python studio/adapt.py

Every jelly short in queue.json has a "shape" (chase, guess, walk, rounds, tries, nested, mirror, suspense, stealth...),
a "place" and an "hour" it went public. A trait's score is how its shorts did against our usual short (log views after
the first day, pulled toward the middle while few are known). Prints the table; next_order() puts waiting shorts with the
best traits first, but never two of the same shape in a row, so the channel stays varied."""
import json, math, pathlib, time

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(name, default):
    f = ROOT / name
    return json.loads(f.read_text()) if f.exists() else default


def results():
    q, stats = load("queue.json", []), load("stats.json", {})
    out = []
    for e in q:
        s = stats.get(e["slug"])
        if not s or s.get("privacy") != "public" or not s.get("days"):
            continue
        views = s["days"][max(s["days"])][0]
        hour = (s.get("public_at") or "T00")[11:13]
        out.append((e, views, hour))
    return out


def traits(e, hour):
    return [("shape", e.get("shape")), ("place", e.get("place")), ("hour", hour)]


def learn():
    res = results()
    if not res:
        return {}
    logs = [(e, math.log(v + 10), h) for e, v, h in res]
    mid = sum(x for _, x, _ in logs) / len(logs)
    by = {}
    for e, x, h in logs:
        for t in traits(e, h):
            by.setdefault(t, []).append(x - mid)
    return {t: (sum(v) / (len(v) + 1.5), len(v)) for t, v in by.items()}


def next_order(waiting):
    """Waiting entries sorted by learned score, no shape twice in a row."""
    score = learn()
    def s(e):
        return score.get(("shape", e.get("shape")), (0, 0))[0] + score.get(("place", e.get("place")), (0, 0))[0]
    pool = sorted(waiting, key=s, reverse=True)
    out, last = [], None
    while pool:
        pick = next((e for e in pool if e.get("shape") != last), pool[0])
        out.append(pick)
        pool.remove(pick)
        last = pick.get("shape")
    return out


if __name__ == "__main__":
    table = learn()
    if not table:
        print("No public shorts with numbers yet.")
    for (kind, name), (sc, n) in sorted(table.items(), key=lambda kv: -kv[1][0]):
        print(f"{kind:6} {str(name):12} score {sc:+.2f}  from {n}")
