"""Geluiden voor het thema Muziekinstrumenten: per instrument een kort, herkenbaar
deuntje, samengesteld uit echte noten-opnames.

Bronnen (via git):
  - github.com/nbrosowsky/tonejs-instruments  samples/<instrument>/<noot>.mp3
    samples CC BY 3.0 (oorspronkelijk VSCO2 / Iowa / Karoryfer, zie sample-source-info.txt)
  - github.com/Tonejs/audio  berklee/drum_low_1.mp3  (OLPC Berklee Sound Library, CC BY 3.0)
Gebruik: python3 build_sounds_muziek.py <pad naar tonejs-instruments> <pad naar Tonejs/audio>
"""
import sys, os, re, json, base64, subprocess, wave, numpy as np
SR = 22050
TI, TA = sys.argv[1], sys.argv[2]
NAMES = {"C": 0, "Cs": 1, "D": 2, "Ds": 3, "E": 4, "F": 5, "Fs": 6, "G": 7, "Gs": 8, "A": 9, "As": 10, "B": 11}
def midi(n):
    m = re.match(r"([A-G]s?)(-?\d)$", n); return 12 * (int(m.group(2)) + 1) + NAMES[m.group(1)]
def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768
_cache = {}
def note(inst, name, dur, rel=0.08):
    """noot `name` van `inst`, uit de dichtstbijzijnde opname (toonhoogte bijgeschoven), `dur` s lang."""
    d = os.path.join(TI, "samples", inst)
    have = {f[:-4]: midi(f[:-4]) for f in os.listdir(d) if f.endswith(".mp3")}
    src = min(have, key=lambda k: abs(have[k] - midi(name)))
    if (inst, src) not in _cache: _cache[(inst, src)] = load(os.path.join(d, src + ".mp3"))
    x = _cache[(inst, src)]
    ratio = 2 ** ((midi(name) - have[src]) / 12)
    n = int(dur * SR); pos = np.arange(n) * ratio; pos = pos[pos < len(x) - 1]
    y = np.interp(pos, np.arange(len(x)), x)
    k = min(len(y), int(rel * SR)); y[-k:] *= np.linspace(1, 0, k) ** 2
    return y
def mix(parts, total=None):
    """parts: [(starttijd, signaal, volume)]"""
    end = max(int(t * SR) + len(s) for t, s, v in parts)
    out = np.zeros(end if total is None else max(end, int(total * SR)))
    for t, s, v in parts:
        i = int(t * SR); out[i:i + len(s)] += v * s
    return out
def seq(inst, notes, gap=0.0, vol=1.0, rel=0.08):
    """notes: [(noot, lengte)] na elkaar"""
    parts, t = [], 0.0
    for n, d in notes:
        parts.append((t, note(inst, n, d + gap + rel, rel), vol)); t += d
    return parts

S = {}
# piano: vrolijk loopje omhoog en een akkoord dat uitklinkt
S["piano"] = mix(seq("piano", [("C4", .2), ("E4", .2), ("G4", .2)], rel=.25) +
                 [(0.6, note("piano", n, 1.5, .5), .8) for n in ("C4", "E4", "G4", "C5")])
# gitaar: twee keer een C-akkoord aanslaan (snaren net na elkaar)
S["gitaar"] = mix([(0.0 + i * .022, note("guitar-acoustic", n, 1.3, .3), .9) for i, n in enumerate(["C3", "E3", "G3", "C4", "E4"])] +
                  [(0.7 + i * .018, note("guitar-acoustic", n, 1.5, .5), .8) for i, n in enumerate(["E4", "C4", "G3", "E3", "C3"])])
# viool: zingend melodietje
S["viool"] = mix(seq("violin", [("G4", .35), ("C5", .35), ("E5", .35), ("G5", .9)], rel=.15))
# trompet: fanfare "ta-ta-ta-taaa"
S["trompet"] = mix(seq("trumpet", [("G4", .16), ("G4", .16), ("G4", .16), ("C5", .9)], gap=-.03, rel=.12))
# dwarsfluit: licht, vogelachtig loopje
S["fluit"] = mix(seq("flute", [("C5", .25), ("E5", .25), ("G5", .25), ("C6", .8)], rel=.15))
# saxofoon: bluesy loopje
S["saxofoon"] = mix(seq("saxophone", [("C4", .22), ("Ds4", .22), ("F4", .22), ("Fs4", .12), ("G4", .9)], rel=.15))
# xylofoon: snel huppelend omhoog en weer omlaag
S["xylofoon"] = mix(seq("xylophone", [(n, .12) for n in ["C5", "E5", "G5", "C6", "G5", "E5"]] + [("C6", .9)], rel=.4))
# harp: glissando over de snaren, dan een klinkend akkoord
gl = ["C4", "D4", "E4", "F4", "G4", "A4", "B4", "C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6"]
S["harp"] = mix([(i * .045, note("harp", n, 1.6, .6), .55) for i, n in enumerate(gl)] +
                [(0.85, note("harp", n, 1.6, .7), .5) for n in ("C4", "E4", "G4", "C5")])
# tuba: "oem-pa oem-pa" laag en dik
S["tuba"] = mix(seq("tuba", [("F2", .32), ("C3", .32), ("F2", .32), ("C3", .7)], gap=-.05, rel=.1))
# trommel: duidelijk ritme "boem - tak tak - boem - tak - boem boem!" met een echte lage trommelslag
boom = load(os.path.join(TA, "berklee", "drum_low_1.mp3"))
def pitched(x, r):
    pos = np.arange(0, len(x) - 1, r); return np.interp(pos, np.arange(len(x)), x)
tak = pitched(boom, 1.9) * 0.8
S["trommel"] = mix([(0.00, boom, 1), (0.30, tak, .8), (0.45, tak, .8), (0.60, boom, 1), (0.90, tak, .8),
                    (1.20, boom, 1), (1.35, boom, 1.1)], total=1.9)

snd, cred = {}, {}
for k, y in S.items():
    y = y / (np.max(np.abs(y)) + 1e-9) * 0.92
    fi, fo = int(.008 * SR), int(.15 * SR); y[:fi] *= np.linspace(0, 1, fi); y[-fo:] *= np.linspace(1, 0, fo)
    w = wave.open("seg_%s.wav" % k, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "seg_%s.wav" % k, "-ac", "1", "-ar", str(SR), "-b:a", "80k", "seg_%s.mp3" % k], check=True)
    b = open("seg_%s.mp3" % k, "rb").read(); os.remove("seg_%s.wav" % k); os.remove("seg_%s.mp3" % k)
    snd[k] = "data:audio/mpeg;base64," + base64.b64encode(b).decode()
    cred[k] = ({"file": "berklee/drum_low_1.mp3 (ritme)", "bron": "OLPC Berklee Sound Library via Tonejs/audio (CC BY 3.0)", "bytes": len(b)} if k == "trommel" else
               {"file": "tonejs-instruments noten (samengesteld deuntje)", "bron": "nbrosowsky/tonejs-instruments (CC BY 3.0)", "bytes": len(b)})
    print("%-9s %.2fs %6d bytes" % (k, len(y) / SR, len(b)))
json.dump(snd, open("sounds_muziek.json", "w")); json.dump(cred, open("credits_muziek.json", "w"), indent=2)
