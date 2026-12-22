"""Bouwwerf: echte dieselmotoren (ESC-50, klasse engine, CC BY-NC) als basis, met daarbovenop
gesynthetiseerd wat elke machine herkenbaar maakt. Drilboor = echte opname uit sounds_klus.json,
cirkelzaag = synthese uit sounds_klus_cirkelzaag.json, hijskraan en slijpmachine = synthese.
Gebruik: python3 build_sounds_werf.py   (haalt de ESC-50-fragmenten zelf op)
"""
import base64, io, json, os, subprocess, urllib.request, wave
import numpy as np
SR = 22050
ESC = "https://raw.githubusercontent.com/karolpiczak/ESC-50/master/audio/"
rng = np.random.default_rng(11)

def esc(fn, a, d, speed=1.0):
    w = wave.open(io.BytesIO(urllib.request.urlopen(ESC + fn).read()))
    x = np.frombuffer(w.readframes(w.getnframes()), "<i2") / 32768.; sr = w.getframerate()
    n = int(d * SR); y = np.interp(a * sr + np.arange(n) * sr / SR * speed, np.arange(len(x)), x)
    return y / (np.sqrt(np.mean(y ** 2)) + 1e-9) * .12
def t_(d): return np.arange(int(d * SR)) / SR
def band(x, lo, hi):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(F / (1 + (lo / np.maximum(f, 1)) ** 6) ** .5 / (1 + (f / hi) ** 6) ** .5, len(x))
def noise(d, lo, hi):
    y = band(rng.standard_normal(int(d * SR)), lo, hi); return y / np.sqrt(np.mean(y ** 2))
def tone(f, harm): ph = 2 * np.pi * np.cumsum(f) / SR; return sum(a * np.sin(k * ph) for k, a in harm)
def bump(t, c, w): return np.exp(-((t - c) / w) ** 2)
def hits(d, times, amps, lo, hi, dec):
    """vallende stenen / klappen: korte ruisstootjes"""
    y = np.zeros(int(d * SR) + SR)
    for c, a in zip(times, amps):
        n = int(dec * 5 * SR); i = int(c * SR); y[i:i + n] += a * band(rng.standard_normal(n), lo, hi) * np.exp(-np.arange(n) / SR / dec)
    y = y[:int(d * SR)]; return y / (np.max(np.abs(y)) + 1e-9)

S = {}
# graafmachine: motor zwoegt, hydrauliek giert op en neer, en de bak schraapt en lost stenen
d = 3.0; t = t_(d); load = bump(t, .8, .45) + bump(t, 1.9, .35)
hyd = tone(420 + 260 * load, [(1, 1), (2, .5), (3, .25)]) * (.25 + load)
S["graafmachine"] = esc("4-186962-A-44.wav", .5, d) * (1 + .5 * load) + .035 * hyd + .05 * noise(d, 500, 3500) * bump(t, 1.0, .35) \
    + .45 * hits(d, 2.0 + np.sort(rng.random(40)) * .75, rng.random(40), 250, 4000, .03)
# kiepwagen: rijdt achteruit, "piep piep piep"
d = 3.0; t = t_(d); on = ((t % .95) < .45) & (t > .1)
env = np.convolve(on.astype(float), np.ones(180) / 180, "same")
S["kiepwagen"] = esc("5-209992-B-44.wav", .3, d) * .8 + .22 * env * tone(np.full(len(t), 1180.), [(1, 1), (2, .25), (3, .2)])
# betonmolen: motor met een traag draaiende trommel vol kiezels
d = 3.0; t = t_(d); rot = .5 + .5 * np.sin(2 * np.pi * 1.1 * t)
tm = np.sort(rng.random(150)) * (d - .1)
S["betonmolen"] = esc("5-209992-A-44.wav", .3, d) * .8 + .07 * noise(d, 200, 1800) * (.25 + rot) + .3 * hits(d, tm, rng.random(150) * (.2 + .8 * (.5 + .5 * np.sin(2 * np.pi * 1.1 * tm))), 400, 5000, .018)
# wals: zware motor en een trillende rol die alles laat daveren
d = 2.8; t = t_(d); v = np.clip((t - .5) / .4, 0, 1); ph = 2 * np.pi * np.cumsum(20 + 12 * v) / SR
S["wals"] = esc("3-115382-A-44.wav", .2, d) * .7 + v * (.12 * np.sin(2 * ph) + .13 * noise(d, 90, 900) * np.maximum(np.sin(ph), 0) ** 3 * 2)
# hijskraan: lier komt op gang, zingt, remt af en "klonk"
d = 3.0; t = t_(d); sp = np.clip(t / .7, 0, 1) ** .7 * np.clip((2.55 - t) / .5, 0, 1) ** .6
S["hijskraan"] = .16 * sp * tone(150 + 520 * sp + 4 * np.sin(2 * np.pi * 7 * t), [(1, 1), (2, .6), (3, .35), (5, .15)]) + .03 * sp * noise(d, 800, 4000) \
    + .03 * sp * noise(d, 200, 1200) * (np.sin(2 * np.pi * 9 * t) > .3) + .5 * hits(d, [.02, 2.6], [.5, 1], 150, 2500, .05)
# slijpmachine: hoge motor, en gekrijs met vonken als de schijf het metaal raakt
d = 2.8; t = t_(d); sp = np.clip(t / .5, 0, 1) ** .5 * np.clip((d - t) / .5, 0, 1) ** .5; c = np.clip((t - .7) / .1, 0, 1) * np.clip((2.2 - t) / .1, 0, 1)
S["slijpmachine"] = sp * (.09 * tone(sp * (640 - 70 * c), [(1, 1), (2, .7), (3, .5), (4, .3), (6, .2)]) + c * (.14 * noise(d, 2500, 8500) * (.75 + .25 * np.sin(2 * np.pi * 27 * t)) + .04 * tone(3150 + 60 * np.sin(2 * np.pi * 5 * t), [(1, 1), (1.51, .5)])))

out, cred = {}, {}
for k, y in S.items():
    f = int(.03 * SR); y = y.copy(); y[:f] *= np.linspace(0, 1, f); y[-4 * f:] *= np.linspace(1, 0, 4 * f); y = y / np.max(np.abs(y)) * .92
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "80k", "-f", "mp3", "-"], input=(y * 32767).astype("<i2").tobytes(), capture_output=True, check=True).stdout
    out[k] = "data:audio/mpeg;base64," + base64.b64encode(r).decode()
    cred[k] = {"file": "samengesteld in build_sounds_werf.py", "bron": "synthese" if k in ("hijskraan", "slijpmachine") else "motor: ESC-50 (CC BY-NC) + synthese"}
out["drilboor"] = json.load(open("sounds_klus.json"))["drilboor"]; cred["drilboor"] = json.load(open("credits_klus.json"))["drilboor"]
z = json.load(open("sounds_klus_cirkelzaag.json")); out["cirkelzaag"] = z["cirkelzaag"] if isinstance(z, dict) else z; cred["cirkelzaag"] = {"file": "(gesynthetiseerd)"}
json.dump(out, open("sounds_werf.json", "w")); json.dump(cred, open("credits_werf.json", "w"), indent=2)
print({k: len(v) // 1370 for k, v in out.items()})
