"""Kade: uitsnede van raw/hulp/bg.webp, met vooraan links een houten steiger (hout van de
keukenfoto, vergrijsd). Schrijft real/hulp/bg.webp."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
bg = Image.open(os.path.join(HERE, "raw/hulp/bg.webp")).convert("RGB").crop((60, 174, 980, 864)).resize((1000, 750), Image.LANCZOS)
hout = Image.open(os.path.join(HERE, "raw/keuken/bg.webp")).convert("RGB").crop((100, 520, 1000, 556))
hout = ImageEnhance.Brightness(ImageEnhance.Color(hout).enhance(.45)).enhance(.72)
B = 545
sh = Image.new("L", bg.size, 0); ImageDraw.Draw(sh).rectangle((0, 700, B + 6, 750), fill=150)
bg.paste((12, 26, 34), (0, 0), sh.filter(ImageFilter.GaussianBlur(9)))
rng = np.random.default_rng(3); y = 696
for i, h in enumerate((11, 13, 15, 17)):                       # planken, naar voren toe breder
    x = int(rng.integers(0, 300))
    p = hout.crop((x, 0, x + 600, 36)).resize((B, h), Image.LANCZOS)
    p = ImageEnhance.Brightness(p).enhance(float(rng.uniform(.9, 1.08)))
    d = ImageDraw.Draw(p); d.line((0, h - 1, B, h - 1), fill=(52, 44, 37)); d.line((0, 0, B, 0), fill=(176, 160, 142))
    bg.paste(p, (0, y)); y += h
bg.save(os.path.join(HERE, "real/hulp/bg.webp"), quality=84)
