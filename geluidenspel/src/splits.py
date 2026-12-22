"""Een beeld met meerdere voorwerpen op groen splitsen en uitknippen.
python3 splits.py bron.jpg thema naam1 naam2 ...   (volgorde: rij per rij, van links naar rechts)
--groen=naam,naam: die voorwerpen hebben zelf groene delen (bv. ziekenwagen); die blijven dan groen.
Schrijft raw/<thema>/blad_<naam1>.webp en real/<thema>/<naam>.webp."""
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage

def splits(src, theme, names, side=480, groen=False, alleen=None):
    im = Image.open(src).convert("RGB"); a = np.asarray(im).astype(float); H, W = a.shape[:2]
    bg = np.median(np.concatenate([a[:6].reshape(-1, 3), a[-6:].reshape(-1, 3), a[:, :6].reshape(-1, 3), a[:, -6:].reshape(-1, 3)]), 0)
    key = a[..., 1] - np.maximum(a[..., 0], a[..., 2]); kb = bg[1] - max(bg[0], bg[2])
    al = np.clip((1 - key / kb - .10) / .72, 0, 1)
    c = (a - (1 - al[..., None]) * bg) / np.maximum(al[..., None], .08); c = np.clip(c, 0, 255)      # schermkleur uit de randen halen
    vast = ~ndimage.binary_dilation(key / kb > .8, iterations=4)                                     # zeker binnen het voorwerp
    if groen: al[vast] = 1; c[vast] = a[vast]                                                          # echt groen (strepen) laten staan
    glans = np.maximum(c[..., 0], c[..., 2]) + 4                                                       # geen groene weerschijn
    c[..., 1] = np.where(vast & groen, c[..., 1], np.minimum(c[..., 1], glans))
    rand = ndimage.binary_dilation(al < .98, iterations=3) & ~(vast & groen)                           # randpixels: geen olijfgroen lijntje:
    zuinig = c[..., 2] + .5 * np.maximum(c[..., 0] - c[..., 2], 0) + 3                                 # dunne delen: streng,
    d, (iy, ix) = ndimage.distance_transform_edt(~vast, return_indices=True)                           # anders de groenverhouding van de kleur ernaast
    verh = np.minimum(c[iy, ix, 1] / np.maximum(np.maximum(c[iy, ix, 0], c[iy, ix, 2]), 1), 1)
    grens = np.where(d < 8, np.maximum(zuinig, verh * np.maximum(c[..., 0], c[..., 2])), zuinig)
    c[..., 1] = np.where(rand, np.minimum(c[..., 1], grens), c[..., 1])
    lab, n = ndimage.label(ndimage.binary_dilation(al > .4, iterations=max(4, W // 160)))
    size = ndimage.sum(al > .4, lab, range(1, n + 1)); ids = [i + 1 for i in np.argsort(size)[::-1][:len(names)]]
    print("onderdelen:", sorted(size.astype(int))[::-1][:len(names) + 3])
    box = {i: ndimage.find_objects((lab == i).astype(int))[0] for i in ids}; mid = lambda i: (box[i][0].start + box[i][0].stop) / 2
    for j in set(range(1, n + 1)) - set(ids):                         # losse stukjes (scherven) bij het dichtste voorwerp
        ys, xs = np.where((lab == j) & (al > .3))
        if len(ys) < 12: continue
        d = {i: np.hypot(max(b[0].start - ys.mean(), ys.mean() - b[0].stop, 0), max(b[1].start - xs.mean(), xs.mean() - b[1].stop, 0)) for i, b in box.items()}
        i = min(d, key=d.get)
        if d[i] < W * .06: lab[lab == j] = i
    rows = []                                                       # rijen herkennen aan de hoogte
    for i in sorted(ids, key=mid):
        if rows and mid(i) - mid(rows[-1][0]) < H * .2: rows[-1].append(i)
        else: rows.append([i])
    order = [i for r in rows for i in sorted(r, key=lambda i: box[i][1].start)]
    for nm, i in zip(names, order):
        if alleen and nm not in alleen: continue
        m = np.where(lab == i, al, 0); ys, xs = np.where(m > .25)
        o = Image.fromarray(np.dstack([c, m * 255]).round().astype("uint8")[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
        o.thumbnail((side, side), Image.LANCZOS); o.save("real/%s/%s.webp" % (theme, nm), quality=88); print(nm, o.size)
    im.save("raw/%s/blad_%s.webp" % (theme, names[0]), quality=92)
if __name__ == "__main__":
    groen = [x[8:].split(",") for x in sys.argv if x.startswith("--groen=")]
    arg = [x for x in sys.argv[1:] if not x.startswith("--")]
    splits(arg[0], arg[1], arg[2:])
    if groen: splits(arg[0], arg[1], arg[2:], groen=True, alleen=groen[0])
