"""Hulpjes voor samengestelde geluiden: echte fragmenten ophalen, ruis, tonen, klappen, wegschrijven."""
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

def web(url, a, d):
    """fragment uit een mp3/wav op het net"""
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(d), "-i", "-", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], input=urllib.request.urlopen(url).read(), capture_output=True).stdout
    x = np.frombuffer(r, "<i2") / 32768.; return x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * .12
def add(d, *parts):
    """parts: (starttijd, signaal, volume)"""
    y = np.zeros(int(d * SR))
    for c, s, v in parts:
        i = int(c * SR); s = s[:len(y) - i]; y[i:i + len(s)] += v * s
    return y
def beep(f, d, harm=((1, 1),), fade=.008):
    y = tone(np.full(int(d * SR), float(f)), harm); n = int(fade * SR); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); return y
def ding(f, d, dec, harm=((1, 1), (2.76, .5), (5.4, .25))):
    t = t_(d); return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / dec * k ** .5) for k, a in harm)
def save(theme, S, bron):
    out, cred = {}, {}
    for k, y in S.items():
        f = int(.02 * SR); y = np.array(y, float); y[:f // 4] *= np.linspace(0, 1, f // 4); y[-5 * f:] *= np.linspace(1, 0, 5 * f); y = y / np.max(np.abs(y)) * .92
        r = subprocess.run(["ffmpeg", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "80k", "-f", "mp3", "-"], input=(y * 32767).astype("<i2").tobytes(), capture_output=True, check=True).stdout
        out[k] = "data:audio/mpeg;base64," + base64.b64encode(r).decode(); cred[k] = {"bron": bron[k], "script": "build_sounds_%s.py" % theme}
    json.dump(out, open("sounds_%s.json" % theme, "w")); json.dump(cred, open("credits_%s.json" % theme, "w"), indent=2, ensure_ascii=False)
    print(theme, {k: round(len(v) / SR, 1) for k, v in S.items()})
