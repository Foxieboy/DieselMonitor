"""Keuken. Echt: bakpan en microgolf-piep (Pixabay), brekend glas en schenken (ESC-50).
Gesynthetiseerd: mixer, blender, fluitketel, popcorn, broodrooster, koffiemolen."""
from geluid import *
LFS = "https://media.githubusercontent.com/media/"
S, B = {}, {}
MOT = [(1, 1), (2, .8), (3, .6), (4, .45), (6, .3), (8, .2)]
# mixer: drie standen, en de gardes tikken tegen de kom
d = 3.0; t = t_(d); sp = np.interp(t, [0, .15, .9, 1.0, 1.9, 2.0, 2.7, 3.0], [0, .55, .55, .8, .8, 1, 1, 0]); tik = np.sort(rng.random(26)) * 2.6 + .1
S["mixer"] = .10 * np.sqrt(sp) * tone(430 * sp + 6 * np.sin(2 * np.pi * 9 * t), MOT) + .05 * sp * noise(d, 800, 6000) + .3 * add(d, *[(c, ding(2100 + 300 * rng.random(), .12, .025), .3 + .7 * rng.random()) for c in tik]); B["mixer"] = "synthese"
# blender: ijs en fruit rammelen, dan voluit
d = 3.2; t = t_(d); sp = np.interp(t, [0, .35, 2.7, 3.2], [0, 1, 1, 0]) ** .6; nat = np.clip(1.3 - t / 1.6, .15, 1); tm = np.sort(rng.random(120)) ** 1.6 * 2.6 + .15
S["blender"] = sp * (.10 * tone(sp * 260 * (1 + .03 * np.sin(2 * np.pi * 5 * t) * nat), MOT + [(11, .2), (15, .15)]) + .12 * noise(d, 300, 7000) * (1 + .4 * np.sin(2 * np.pi * 13 * t))) + .5 * hits(d, tm, np.interp(tm, [0, 2.6], [1, .12]) * rng.random(120), 300, 5000, .012); B["blender"] = "synthese"
# fluitketel: stoom zwelt aan, het fluitje kruipt omhoog tot het gilt
d = 3.4; t = t_(d); g = np.clip(t / 1.8, 0, 1) ** 1.6 * np.clip((3.4 - t) / .3, 0, 1); f = 1500 + 950 * np.clip(t / 1.7, 0, 1) ** .7 + 18 * np.sin(2 * np.pi * 7 * t)
S["fluitketel"] = g * (.16 * tone(f, [(1, 1), (2, .25), (3, .08)]) + .07 * tone(f * 1.19, [(1, 1)])) + .05 * noise(d, 2500, 9000) * (.3 + .7 * g); B["fluitketel"] = "synthese"
# popcorn: een voor een, dan steeds sneller
d = 3.2; tm = 3.1 * np.sort(rng.random(70)) ** .6; tm = np.concatenate([[.15, .6, .85], tm[tm > 1.0]])
S["popcorn"] = add(d, *[(c, hits(.12, [0], [1], 250 + 350 * r, 3000 + 3000 * r, .008 + .006 * r) + .35 * ding(180 + 260 * r, .12, .02, [(1, 1)]), .45 + .55 * r) for c, r in zip(tm, rng.random(len(tm)))], (0, noise(d, 1500, 6000), .012)); B["popcorn"] = "synthese"
# microgolf: brommen, en dan de echte piep dat het klaar is
d = 3.3; t = t_(1.4); hum = .07 * tone(np.full(len(t), 100.), [(1, 1), (2, 1), (3, .4), (4, .5), (6, .3)]) + .03 * noise(1.4, 200, 1500)
S["microgolf"] = add(d, (0, hum, 1), (1.38, hits(.2, [0], [1], 200, 2500, .02), .3), (1.6, web(LFS + "jayyd-kit/game-proj/HEAD/Assets/Audio/SFX/microwave-finished-82491.mp3", 0, 1.7), 1)); B["microgolf"] = "piep: Pixabay 82491 (Pixabay-licentie); brom: synthese"
S["pan"] = web(LFS + "HugoDemRey/EchoVR/HEAD/Assets/Assets%20Packs/Yoge/Audio/food-cooking-in-frying-pan-71250.mp3", 1, 3.0) * np.clip(t_(3.0) / .15, .15, 1); B["pan"] = "Pixabay 71250 (Pixabay-licentie)"
# koffie: bonen malen, en dan loopt de koffie in het kopje
d = 3.4; t = t_(1.5); sp = np.interp(t, [0, .15, 1.35, 1.5], [0, 1, 1, 0]); mol = sp * (.09 * tone(170 * (1 + .04 * np.sin(2 * np.pi * 11 * t)), MOT) + .10 * noise(1.5, 700, 5500)) + .25 * hits(1.5, np.sort(rng.random(60)) * 1.3, rng.random(60), 900, 6000, .006)
S["koffie"] = add(d, (0, mol, 1), (1.55, esc("1-67152-A-17.wav", .1, 1.85), 1.1))
B["koffie"] = "schenken: ESC-50 (CC BY-NC); malen: synthese"
S["broodrooster"] = add(2.0, (.1, hits(.1, [0], [1], 1500, 6000, .006), .5), (.35, hits(.1, [0], [1], 1500, 6000, .006), .4), (.7, hits(.4, [0, .05], [1, .6], 150, 3500, .03), 1), (.72, ding(520, .5, .12, [(1, 1), (1.48, .7), (2.3, .5)]), .5), (.95, ding(1950, 1.0, .5), .45)); B["broodrooster"] = "synthese"
S["glas"] = esc("2-106881-A-39.wav", .12, 2.6); B["glas"] = "ESC-50 2-106881-A (CC BY-NC)"
save("keuken", S, B)
