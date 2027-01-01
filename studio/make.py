"""Render one story from the queue: python studio/make.py <slug> <out_dir>

Writes out/video.mp4 (1080x1920, 30 fps, with sound) and out/meta.json (title, description, tags)."""
import importlib, json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
FPS = 30

DISCLOSURE = "A short work of fiction. Written with AI help and narrated by an AI voice."
JELLY_DISCLOSURE = "A short work of fiction. Animation and music are made in code with AI help."


def make_jelly(e, out):
    """Jelly shorts: jelly/<module>.py draws with cairo and writes its own sound."""
    sys.path.insert(0, str(ROOT / "jelly"))
    m = importlib.import_module(e["module"])
    import kit
    m.sound(str(out / "sound.wav"))
    kit.render(m.scene, m.END, str(out / "video.mp4"), str(out / "sound.wav"))
    return JELLY_DISCLOSURE


def entry(slug):
    for e in json.loads((ROOT / "queue.json").read_text()):
        if e["slug"] == slug:
            return e
    sys.exit(f"{slug} is not in queue.json")


def make(slug, out):
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    e = entry(slug)
    if e.get("engine") == "jelly":
        disclosure = make_jelly(e, out)
        desc = e["description"].strip() + "\n\n" + disclosure + "\n\n" + " ".join(e.get("hashtags", ["#shorts"]))
        meta = {"slug": slug, "kind": e["kind"], "title": e["title"], "description": desc, "tags": e.get("tags", []), "localizations": e.get("localizations", {}),
                "category": "1"}
        (out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
        print("made", slug, "->", out / "video.mp4")
        return
    from engine.story import Story
    m = Story(importlib.import_module(f"shorts.{e.get('module', slug)}"))
    n = int(m.end * FPS)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                          str(out / "silent.mp4")], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(m.frame(i / FPS).tobytes())
    p.stdin.close()
    if p.wait():
        sys.exit("ffmpeg failed while drawing")
    m.sound(str(out / "sound.wav"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out / "silent.mp4"), "-i", str(out / "sound.wav"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart",
                    str(out / "video.mp4")], check=True)
    desc = e["description"].strip() + "\n\n" + DISCLOSURE + "\n\n" + " ".join(e.get("hashtags", ["#shorts", "#story", "#pixelart"]))
    meta = {"slug": slug, "kind": e["kind"], "title": e["title"], "description": desc, "tags": e.get("tags", []), "localizations": e.get("localizations", {}),
            "category": "1"}
    (out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    print("made", slug, "->", out / "video.mp4")


if __name__ == "__main__":
    make(sys.argv[1], sys.argv[2])
