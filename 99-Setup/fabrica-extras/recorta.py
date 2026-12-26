"""Recorta só o Ricardo de um trecho e põe sobre um fundo animado da marca.
uso: recorta.py fonte ini fim cropx cropy cropw corte_x fundo.png saida.mp4 zoom_dir
corte_x: coluna (em px do quadro final 1080) a partir da qual o alfa zera (tira quem está ao lado); 0 = sem corte.
"""
import subprocess, sys
import numpy as np
from PIL import Image, ImageFilter
from rembg import new_session, remove
from scipy import ndimage

src, ini, fim, cx, cy, cw, cut, fundo, saida, zdir = sys.argv[1:11]
ini, fim, cx, cy, cw, cut, zdir = float(ini), float(fim), int(cx), int(cy), int(cw), int(cut), int(zdir)
ch = int(cw * 16 / 9)
W, H, FPS = 1080, 1920, 30
dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(ini), "-to", str(fim), "-i", src,
                        "-vf", f"crop={cw}:{ch}:{cx}:{cy},scale={W}:{H},fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                        "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p", saida],
                       stdin=subprocess.PIPE)
sess = new_session("u2net_human_seg")
bg = Image.open(fundo).convert("RGB")
BW, BH = bg.size
n_total = int((fim - ini) * FPS)
i = 0
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3:
        break
    fr = Image.frombytes("RGB", (W, H), raw)
    small = fr.resize((432, 768))
    m = remove(small, session=sess, only_mask=True)
    a = np.array(m.resize((W, H), Image.BILINEAR)).astype(np.float32)
    if cut:
        a[:, cut:] = 0
    lab, n = ndimage.label(a > 128)
    if n > 1:
        tam = ndimage.sum(np.ones_like(a), lab, range(1, n + 1))
        keep = 1 + int(np.argmax(tam))
        a[(lab != keep) & (lab > 0)] = 0
    alpha = Image.fromarray(a.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
    # fundo: zoom lento + deriva
    t = i / max(1, n_total)
    z = 1.0 + 0.06 * (t if zdir > 0 else 1 - t)
    vw, vh = int(BW / z * 0.85), int(BH / z * 0.85)
    ox = int((BW - vw) / 2 + 30 * np.sin(t * 3.1)); oy = int((BH - vh) / 2 + 40 * t)
    quadro = bg.crop((ox, oy, ox + vw, oy + vh)).resize((W, H))
    # sombra suave e luz dourada atrás da pessoa
    sombra = alpha.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * 0.55))
    quadro.paste((8, 10, 25), (18, 26), sombra)
    brilho = alpha.filter(ImageFilter.GaussianBlur(60)).point(lambda v: int(v * 0.35))
    quadro.paste((226, 194, 122), (0, 0), brilho)
    quadro.paste(fr, (0, 0), alpha)
    enc.stdin.write(quadro.tobytes())
    i += 1
enc.stdin.close(); enc.wait(); dec.wait()
print("ok", saida, i, "quadros")
