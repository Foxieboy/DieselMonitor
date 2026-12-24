"""Kerstlandschap (SVG) achter het spel: avondlucht, maan, heuvels, dennen en huisjes met licht aan."""
import random

def den(x, y, h, donker, licht, sneeuw):
    w = h * .5; o = ['<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" fill="#4A3328"/>' % (x - h * .035, y - h * .1, h * .07, h * .12)]
    for t, b, ww in ((.42, .08, 1), (.68, .32, .78), (1, .56, .55)):
        top, base, r = y - h * t, y - h * b, w * ww / 2
        o.append('<path d="M%.0f %.0fQ%.0f %.0f %.0f %.0fQ%.0f %.0f %.0f %.0fQ%.0f %.0f %.0f %.0fZ" fill="%s"/>' % (
            x, top, x + r * .35, base - r * .5, x + r, base, x, base + r * .28, x - r, base, x - r * .35, base - r * .5, x, top, donker))
        o.append('<path d="M%.0f %.0fQ%.0f %.0f %.0f %.0fQ%.0f %.0f %.0f %.0fZ" fill="%s"/>' % (
            x, top, x - r * .35, base - r * .5, x - r, base, x - r * .3, base - r * .02, x - r * .1, base - r * .5, sneeuw if t == 1 else licht))
    return "".join(o)

def huis(x, y, s, muur):
    return ('<g transform="translate(%d,%d) scale(%.2f)"><rect x="-50" y="-60" width="100" height="62" fill="%s"/><rect x="10" y="-60" width="40" height="62" fill="#000" opacity=".16"/>'
            '<path d="M20 -122h16v40h-16z" fill="#5C3A30"/><path d="M-64 -54L0 -118 64 -54Q50 -46 38 -56 20 -48 4 -57 -16 -47 -32 -56 -48 -46 -64 -54Z" fill="#F3F9FD"/>'
            '<rect x="-36" y="-40" width="24" height="24" fill="#FFD876"/><path d="M-24 -40v24M-36 -28h24" stroke="%s" stroke-width="3"/><path d="M8 2v-32q10 -10 20 0v32z" fill="#FFC24F"/></g>') % (x, y, s, muur, muur)

def kerst_svg():
    r = random.Random(12)
    ster = "".join('<circle cx="%d" cy="%d" r="%.1f"/>' % (r.randint(0, 1600), r.randint(40, 620), r.uniform(1, 2.8)) for _ in range(70))
    ver = "".join(den(x + r.randint(-14, 14), 800 + r.randint(-10, 14), r.randint(90, 150), "#2E6275", "#3F788B", "#BFD9E6") for x in range(10, 1600, 62))
    voor = "".join(den(x, y, h, "#164A3E", "#22624F", "#EAF4FA") for x, y, h in
                   ((40, 950, 330), (190, 985, 230), (330, 975, 160), (1290, 975, 170), (1410, 985, 250), (1560, 955, 350)))
    return ('<svg viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs>'
            '<linearGradient id="kl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#12344D"/><stop offset="1" stop-color="#3E7F98"/></linearGradient>'
            '<linearGradient id="kh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DCEBF4"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient></defs>'
            '<rect width="1600" height="1000" fill="url(#kl)"/><g fill="#EAF4FA" opacity=".8">' + ster + '</g>'
            '<circle cx="1330" cy="190" r="70" fill="#FFF1C9"/>'
            '<path d="M0 760Q260 640 560 740T1100 720 1600 700V1000H0Z" fill="#6FA6BC"/>' + ver +
            '<path d="M0 810Q300 740 700 810T1600 780V1000H0Z" fill="#B9D5E3"/>'
            + huis(560, 860, 1.0, "#9E4336") + huis(700, 872, .8, "#C98B4B") + huis(1060, 866, .95, "#8B3A33") +
            '<path d="M0 890Q400 820 820 880T1600 860V1000H0Z" fill="url(#kh)"/>' + voor + '</svg>')
