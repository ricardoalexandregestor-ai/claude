"""Fundos animados na cor da marca (azul-marinho e dourado), em PNG grande para pan/zoom."""
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter

W, H = 1300, 2310
NAVY = (6, 23, 63)
NAVY2 = (14, 42, 104)
GOLD = (226, 194, 122)
out = sys.argv[1]
logo = sys.argv[2]


def gradiente(cx, cy, r):
    img = Image.new("RGB", (W, H), NAVY)
    px = img.load()
    for y in range(0, H, 2):
        for x in range(0, W, 2):
            d = min(1.0, math.hypot(x - cx, y - cy) / r)
            c = tuple(int(NAVY2[i] * (1 - d) + NAVY[i] * d) for i in range(3))
            px[x, y] = c
            if x + 1 < W: px[x + 1, y] = c
            if y + 1 < H:
                px[x, y + 1] = c
                if x + 1 < W: px[x + 1, y + 1] = c
    return img


random.seed(7)
# 1: luz central + linhas diagonais douradas + partículas
a = gradiente(W / 2, H * 0.38, H * 0.75)
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for i in range(-H, W + H, 140):
    d.line([(i, 0), (i + H * 0.6, H)], fill=GOLD + (28,), width=2)
for _ in range(90):
    x, y, r = random.randint(0, W), random.randint(0, H), random.randint(2, 9)
    d.ellipse([x - r, y - r, x + r, y + r], fill=GOLD + (random.randint(40, 120),))
ov = ov.filter(ImageFilter.GaussianBlur(1.2))
a.paste(ov, (0, 0), ov); a.save(f"{out}/fundo1.png")

# 2: palco digital: piso em grade dourada com perspectiva + anel
b = gradiente(W / 2, H * 0.45, H * 0.7)
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
hz = int(H * 0.62)
for i in range(-12, 13):
    d.line([(W / 2 + i * 40, hz), (W / 2 + i * 260, H)], fill=GOLD + (70,), width=3)
y, k = hz, 12
while y < H:
    d.line([(0, y), (W, y)], fill=GOLD + (60,), width=2); k *= 1.35; y += int(k)
d.ellipse([W / 2 - 520, H * 0.12, W / 2 + 520, H * 0.12 + 1040], outline=GOLD + (90,), width=5)
d.ellipse([W / 2 - 470, H * 0.12 + 50, W / 2 + 470, H * 0.12 + 990], outline=GOLD + (40,), width=2)
ov = ov.filter(ImageFilter.GaussianBlur(1.0))
b.paste(ov, (0, 0), ov); b.save(f"{out}/fundo2.png")

# 3: monograma RA gigante e suave atrás + filetes
c = gradiente(W / 2, H * 0.3, H * 0.8)
lg = Image.open(logo).convert("RGB")
lw, lh = lg.size
mono = lg.crop((int(lw * 0.36), int(lh * 0.36), int(lw * 0.63), int(lh * 0.65))).resize((1250, 1340))
g = mono.convert("L").point(lambda v: 255 if v > 90 else 0).filter(ImageFilter.GaussianBlur(3))
gold = Image.new("RGBA", mono.size, GOLD + (0,)); gold.putalpha(g.point(lambda v: int(v * 0.16)))
c.paste(gold, (int(W / 2 - 625), int(H * 0.08)), gold)
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for yy in (int(H * 0.06), int(H * 0.94)):
    d.line([(120, yy), (W - 120, yy)], fill=GOLD + (120,), width=3)
c.paste(ov, (0, 0), ov); c.save(f"{out}/fundo3.png")

# 4: chão para o layout com a lista (topo livre)
e = gradiente(W / 2, H * 0.2, H * 0.6); e.save(f"{out}/fundo4.png")
print("ok")
