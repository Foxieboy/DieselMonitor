"""Keukenachtergrond: raw/keuken/bg.webp + een tafel vooraan, gemaakt van het hout van het
aanrecht zelf (zelfde foto, dus zelfde kleur en licht). Schrijft real/keuken/bg.webp."""
import os
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
src = Image.open(os.path.join(HERE, "raw/keuken/bg.webp")).convert("RGB")
W = src.width                                   # 1152x864, schaal 0.868 -> 1000x750
top = src.crop((100, 518, 1000, 556)).resize((W, 104), Image.LANCZOS)   # blad
rand = src.crop((100, 558, 1000, 576)).resize((W, 30), Image.LANCZOS)   # voorkant
y = src.height - 134
# zachte schaduw van de tafel op de kastjes erachter
sh = Image.new("L", src.size, 0)
ImageDraw.Draw(sh).rectangle((0, y - 10, W, src.height), fill=120)
src.paste((40, 30, 22), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
src.paste(top, (0, y)); src.paste(rand, (0, y + 104))
src.resize((1000, 750), Image.LANCZOS).save(os.path.join(HERE, "real/keuken/bg.webp"), quality=84)
