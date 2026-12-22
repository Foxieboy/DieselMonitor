"""Alle geluiden even luid maken (doel: TARGET LUFS), met een begrenzer tegen vervorming.

build_app.py roept normalize_all() aan. Resultaten staan in sounds_norm.json, met de sha1
van het bronfragment als sleutel: een nieuw of gewijzigd geluid wordt vanzelf bijgewerkt,
de originelen in sounds_<thema>.json blijven onaangeroerd.
"""
import base64, hashlib, json, os, re, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor

TARGET = -16.0     # LUFS
MAX_GAIN = 20.0    # dB, zodat ruis in heel stille opnames niet eindeloos opgekrikt wordt
CACHE = "sounds_norm.json"
VERSION = "v1:%s:%s:" % (TARGET, MAX_GAIN)


def lufs(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float(re.search(r'"input_i" : "([^"]+)"', r).group(1))


def normalize(uri):
    with tempfile.TemporaryDirectory() as d:
        src, out = os.path.join(d, "a.mp3"), os.path.join(d, "b.mp3")
        open(src, "wb").write(base64.b64decode(uri.split(",", 1)[-1]))
        gain = TARGET - lufs(src)
        for _ in range(5):                      # de begrenzer snoept luidheid af: bijregelen
            gain = min(gain, MAX_GAIN)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af",
                            "volume=%.2fdB,alimiter=limit=0.89:attack=2:release=60:level=false" % gain,
                            "-ac", "1", "-ar", "22050", "-b:a", "80k", out], check=True)
            rest = TARGET - lufs(out)
            if abs(rest) < 0.5 or (gain >= MAX_GAIN and rest > 0):
                break
            gain += rest
        return "data:audio/mpeg;base64," + base64.b64encode(open(out, "rb").read()).decode()


def normalize_all(sounds):
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    key = lambda u: hashlib.sha1((VERSION + u).encode()).hexdigest()
    todo = {key(u): u for s in sounds.values() for u in s.values() if key(u) not in cache}
    with ThreadPoolExecutor(4) as ex:
        cache.update(zip(todo, ex.map(normalize, todo.values())))
    used = {key(u) for s in sounds.values() for u in s.values()}
    if todo or set(cache) != used:
        json.dump({k: cache[k] for k in sorted(used)}, open(CACHE, "w"), indent=0)
    print("geluidssterkte: %d bijgewerkt, %d uit cache" % (len(todo), len(used) - len(todo)))
    return {t: {k: cache[key(u)] for k, u in s.items()} for t, s in sounds.items()}
