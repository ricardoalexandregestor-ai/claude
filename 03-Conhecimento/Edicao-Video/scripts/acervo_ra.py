"""Gera a parte própria do Acervo RA: light leaks dourados, grão de filme,
bokeh, efeitos sonoros sintetizados e LUTs .cube. Uso: python3 -I acervo_ra.py <pasta_saida>"""
import sys, os, subprocess, numpy as np, wave
O = sys.argv[1]; [os.makedirs(f"{O}/{d}", exist_ok=True) for d in ("luz", "textura", "som", "lut")]
W, H, FPS = 540, 960, 30
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

def video(nome, frames, n, pasta="luz"):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-vf", "scale=1080:1920:flags=bicubic,format=yuv420p", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", f"{O}/{pasta}/{nome}.mp4"], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(frames(i, n).tobytes())
    p.stdin.close(); p.wait()

GOLD = [np.array(c, np.float32) for c in ((255, 190, 90), (255, 140, 40), (255, 220, 150), (235, 120, 60))]
def leak(seed):
    r = np.random.default_rng(seed); blobs = [(r.uniform(-.3, 1.3), r.uniform(-.2, 1.2), r.uniform(.25, .6), r.uniform(-.5, .5), r.uniform(-.4, .4), GOLD[r.integers(4)]) for _ in range(4)]
    def f(i, n):
        t = i / n; env = np.sin(np.pi * t) ** 1.5; img = np.zeros((H, W, 3), np.float32)
        for cx, cy, rad, vx, vy, col in blobs:
            x = (cx + vx * t) * W; y = (cy + vy * t) * H; d = ((xx - x) ** 2 + ((yy - y) * .6) ** 2) / (rad * W) ** 2
            img += np.exp(-d)[..., None] * col
        return np.clip(img * env * .9, 0, 255).astype(np.uint8)
    return f
for k in range(4): video(f"light_leak_dourado_{k+1:02d}", leak(k + 7), FPS * 4)

def bokeh(i, n, r=np.random.default_rng(3)):
    if i == 0: bokeh.p = [(r.uniform(0, W), r.uniform(0, H), r.uniform(8, 40), r.uniform(-.4, .4), r.uniform(-1.2, -.3), r.uniform(.3, 1)) for _ in range(45)]
    img = np.zeros((H, W, 3), np.float32)
    for x, y, s, vx, vy, a in bokeh.p:
        X = (x + vx * i) % W; Y = (y + vy * i) % H; d = np.sqrt((xx - X) ** 2 + (yy - Y) ** 2)
        img += (np.clip(s - d, 0, 1.5) / 1.5 * .55 + (d < s) * .25)[..., None] * GOLD[2] * a * (.6 + .4 * np.sin(i / 9 + x))
    return np.clip(img, 0, 255).astype(np.uint8)
video("bokeh_dourado", bokeh, FPS * 6)

def grao(i, n, r=np.random.default_rng(5)):
    g = r.normal(128, 18, (H, W)).astype(np.float32)
    for _ in range(r.integers(0, 4)): x = r.integers(W); g[:, max(0, x - 1):x + 1] += r.uniform(-60, 60)  # riscos
    for _ in range(r.integers(2, 9)): cx, cy, s = r.integers(W), r.integers(H), r.uniform(1, 4); g[((xx - cx) ** 2 + (yy - cy) ** 2) < s * s] = r.choice([20, 235])  # poeira
    return np.repeat(np.clip(g, 0, 255).astype(np.uint8)[..., None], 3, 2)
video("grao_filme_poeira", grao, FPS * 5, "textura")

SR = 48000
def wav(nome, x):
    x = (x / max(1e-9, np.abs(x).max()) * .89 * 32767).astype(np.int16); s = np.stack([x, x], 1)
    with wave.open(f"{O}/som/{nome}.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.tobytes())
def t_(d): return np.arange(int(SR * d)) / SR
def lowpass(x, a):  # passa-baixa de 1 polo com coeficiente variável
    y = np.empty_like(x); v = 0.
    for i in range(len(x)): v += a[i] * (x[i] - v); y[i] = v
    return y
r = np.random.default_rng(1)
t = t_(4); ruido = r.normal(0, 1, len(t))
wav("riser_tensao_4s", lowpass(ruido, np.linspace(.01, .6, len(t))) * (t / 4) ** 2 + .4 * np.sin(2 * np.pi * (80 + 300 * (t / 4) ** 2) * t) * (t / 4) ** 2)
t = t_(1.2); e = np.sin(np.pi * np.clip(t / 1.2, 0, 1)) ** 2
wav("whoosh_cinematico_grave", lowpass(r.normal(0, 1, len(t)), .02 + .25 * e) * e)
t = t_(2.5); wav("sub_drop", np.sin(2 * np.pi * (90 * np.exp(-t * 1.2) + 30) * t) * np.exp(-t * 1.3) + .3 * r.normal(0, 1, len(t)) * np.exp(-t * 30))
t = t_(2); sh = sum(np.sin(2 * np.pi * f * t + r.uniform(0, 6)) * (np.sin(2 * np.pi * r.uniform(3, 9) * t) > .7) for f in r.uniform(2500, 7000, 24))
wav("brilho_shimmer", sh * np.exp(-t * 1.4) * np.minimum(1, t * 20))
t = t_(.6); wav("impacto_seco", (np.sin(2 * np.pi * 55 * t) * 1.2 + lowpass(r.normal(0, 1, len(t)), np.full(len(t), .3))) * np.exp(-t * 9))

def cube(nome, fn, N=33):
    g = np.linspace(0, 1, N); b, gg, rr = np.meshgrid(g, g, g, indexing="ij"); rgb = np.stack([rr, gg, b], -1).reshape(-1, 3)
    out = np.clip(fn(rgb), 0, 1)
    with open(f"{O}/lut/{nome}.cube", "w") as f:
        f.write(f'TITLE "{nome}"\nLUT_3D_SIZE {N}\n'); f.writelines(f"{a:.5f} {c:.5f} {d:.5f}\n" for a, c, d in out)
def S(x, k): return x + k * (x - .5) * (1 - np.abs(2 * x - 1))  # curva em S
def luma(c): return (c @ np.array([.299, .587, .114]))[:, None]
def sat(c, s): L = luma(c); return L + (c - L) * s
cube("RA_Luxo", lambda c: S(sat(c, 1.02) * [1.04, 1.01, .93] + [.01, .005, -.01], .35).clip(0, 1) ** 1.05)
cube("RA_Dourado_Quente", lambda c: S(sat(c, .95) * [1.07, 1.0, .85] + (1 - luma(c)) * [.02, .01, 0], .25))
cube("RA_Navy_Cinema", lambda c: S(c + (1 - luma(c)) ** 2 * [-.03, .0, .06] + luma(c) ** 2 * [.05, .025, -.05], .4))
cube("RA_Matte_Elegante", lambda c: .06 + .88 * S(sat(c, .85), .2))
print("ok")
