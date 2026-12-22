"""Hulpdiensten. Echt: politiesirene en -hond (ESC-50), motoren (ESC-50), helikopter (Pixabay).
Gesynthetiseerd: tweetonige sirene ziekenwagen, hoorn brandweer, lier, walkietalkie, rookmelder."""
from geluid import *
LFS = "https://media.githubusercontent.com/media/"
S, B = {}, {}
HORN = [(1, 1), (2, .8), (3, .7), (4, .45), (5, .3), (6, .2)]
def hilo(f1, f2, step, d, harm):
    t = t_(d); return tone(np.where((t % (2 * step)) < step, f1, f2).astype(float), harm)
S["politie"] = esc("4-90014-A-42.wav", 0, 3.4); B["politie"] = "ESC-50 4-90014-A (CC BY-NC), echte tweetonige sirene"
d = 3.6; t = t_(d); v = .35 + .65 * np.exp(-((t - 1.9) / 1.0) ** 2)      # komt dichterbij en rijdt voorbij
S["ziekenwagen"] = v * (.11 * hilo(660, 880, .85, d, [(1, 1), (2, .35), (3, .3), (5, .1)])) + .5 * v * esc("5-209992-B-44.wav", .2, d); B["ziekenwagen"] = "motor: ESC-50 (CC BY-NC) + synthese"
d = 3.4; S["brandweer"] = .05 * hilo(370, 494, .55, d, HORN) + .9 * esc("4-186962-A-44.wav", .3, d); B["brandweer"] = "motor: ESC-50 (CC BY-NC) + synthese"
d = 3.2; t = t_(d); sp = np.clip((t - .5) / .4, 0, 1) * np.clip((2.8 - t) / .3, 0, 1)
S["takelwagen"] = .7 * esc("5-209992-A-44.wav", .3, d) + .06 * sp * tone(210 + 90 * sp + 5 * np.sin(2 * np.pi * 6 * t), [(1, 1), (2, .7), (3, .5), (4, .3)]) \
    + .35 * hits(d, np.arange(.6, 2.75, .13), np.ones(17), 700, 4500, .012) + .5 * hits(d, [2.85], [1], 150, 2500, .06); B["takelwagen"] = "motor: ESC-50 (CC BY-NC) + synthese (lier, ketting)"
S["helikopter"] = web(LFS + "IOleg-crypto/Chained-Engine/HEAD/game/chaineddecos/assets/audio/freesound_community-helicopter-1-60738.mp3", 2, 3.2); B["helikopter"] = "Pixabay 60738 (freesound_community), Pixabay-licentie"
d = 3.4; t = t_(d); g = .55 + .45 * np.clip((t - .4) / 1.2, 0, 1)
S["reddingsboot"] = g * (.8 * esc("5-243773-B-44.wav", .2, d, 1.25) + .05 * tone(95 * g + 45, [(1, 1), (2, .8), (3, .6), (4, .4), (5, .3)])) \
    + .11 * noise(d, 500, 5000) * (.2 + np.maximum(np.sin(2 * np.pi * 1.3 * t), 0) ** 2) * g; B["reddingsboot"] = "motor: ESC-50 (CC BY-NC) + synthese (buitenboordmotor, golven)"
S["politiehond"] = esc("1-59513-A-0.wav", 0, 2.75); B["politiehond"] = "ESC-50 1-59513-A (CC BY-NC)"
# walkietalkie: kssjt - piep - gebrabbel - kssjt
d = 2.6; t = t_(d); syl = np.maximum(np.sin(2 * np.pi * 4.3 * t + 1.5 * np.sin(2 * np.pi * .9 * t)), 0) ** .6 * ((t > .75) & (t < 2.1))
praat = band(np.sign(np.sin(2 * np.pi * np.cumsum(125 + 25 * np.sin(2 * np.pi * 1.7 * t)) / SR)) + .3 * noise(d, 300, 3000), 450, 900 + 0) + .7 * band(np.sign(np.sin(2 * np.pi * np.cumsum(128 + 22 * np.sin(2 * np.pi * 1.7 * t)) / SR)), 1200, 2300)
S["walkietalkie"] = add(d, (0, noise(.35, 900, 5000), .10), (.42, beep(1000, .16), .22), (0, praat * syl, .3), (.6, noise(1.6, 900, 5000), .02), (2.15, beep(1400, .1), .2), (2.28, noise(.28, 900, 5000), .10)); B["walkietalkie"] = "synthese"
b = beep(3100, .45, [(1, 1), (2, .15)]); S["rookmelder"] = add(2.9, *[(.1 + i * .9, b, 1) for i in range(3)]); B["rookmelder"] = "synthese (drie pieptonen op 3,1 kHz, zoals een echte)"
save("hulp", S, B)
