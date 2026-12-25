#!/usr/bin/env python3
"""No-thumbnail picture, variant 'B': the letter B in a Helvetica-like grotesque (Nimbus Sans Bold),
extruded by its own stem width, ray-marched (signed distance field), axonometric view like the cube.
Cinematic light: warm key top-left, cool-free dim fill, strong rim from behind, soft shadows, AO,
orange floor bounce fading into black, sfumato haze (soft depth falloff + bloom), blue-noise (stochastic)
dither to RGB565. 136x124, black background. Pepík Cajzl's B stands for 'Bohužel, Praha'.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, SS = 136, 124, 3
FONT = '/usr/share/fonts/gsfonts/NimbusSans-Bold.otf'
OUT = os.path.expanduser('~/Projects/Buza_MK2.7_work/out/docs/mockups/')
ORANGE = np.array([0xF8, 0x65, 0x1B]) / 255.0


# ---------------------------------------------------------------- 2D glyph SDF
def edt_1d(f):
    n = len(f); v = np.zeros(n, int); z = np.zeros(n + 1); d = np.zeros(n); k = 0
    v[0] = 0; z[0] = -1e20; z[1] = 1e20
    for q in range(1, n):
        s = ((f[q] + q * q) - (f[v[k]] + v[k] * v[k])) / (2 * q - 2 * v[k])
        while s <= z[k]:
            k -= 1
            s = ((f[q] + q * q) - (f[v[k]] + v[k] * v[k])) / (2 * q - 2 * v[k])
        k += 1; v[k] = q; z[k] = s; z[k + 1] = 1e20
    k = 0
    for q in range(n):
        while z[k + 1] < q:
            k += 1
        d[q] = (q - v[k]) ** 2 + f[v[k]]
    return d


def edt(mask):  # squared distance to the nearest True pixel (Felzenszwalb)
    f = np.where(mask, 0.0, 1e20)
    f = np.array([edt_1d(c) for c in f.T]).T
    f = np.array([edt_1d(r) for r in f])
    return np.sqrt(f)


N = 640
img = Image.new('L', (N, N), 0)
font = ImageFont.truetype(FONT, 600)
d = ImageDraw.Draw(img)
bb = d.textbbox((0, 0), 'B', font=font)
d.text(((N - (bb[2] - bb[0])) / 2 - bb[0], (N - (bb[3] - bb[1])) / 2 - bb[1]), 'B', fill=255, font=font)
mask = np.asarray(img) > 127
sdf_px = edt(mask) - edt(~mask)  # >0 outside, <0 inside, in pixels
glyph_h_px = bb[3] - bb[1]
UNIT = 2.0 / glyph_h_px  # glyph height = 2 world units
SDF2 = sdf_px * UNIT
STEM = -SDF2.min() * 2  # ductus = thickest stroke
DEPTH = STEM  # extruded by its own stroke width
BEVEL = 0.035


def sdf2d(x, y):  # bilinear lookup, world coords, glyph centred at origin, y up
    gx = x / UNIT + N / 2 - 0.5
    gy = N / 2 - 0.5 - y / UNIT
    gx = np.clip(gx, 0, N - 1.001); gy = np.clip(gy, 0, N - 1.001)
    x0 = gx.astype(int); y0 = gy.astype(int); fx = gx - x0; fy = gy - y0
    a = SDF2[y0, x0] * (1 - fx) + SDF2[y0, x0 + 1] * fx
    b = SDF2[y0 + 1, x0] * (1 - fx) + SDF2[y0 + 1, x0 + 1] * fx
    out = a * (1 - fy) + b * fy
    # outside the grid: grow the distance
    ox = np.maximum(np.abs(x) - (N / 2 - 1) * UNIT, 0); oy = np.maximum(np.abs(y) - (N / 2 - 1) * UNIT, 0)
    return out + np.hypot(ox, oy)


def scene(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    d2 = sdf2d(x, y) + BEVEL
    dz = np.abs(z) - DEPTH / 2 + BEVEL
    w0, w1 = np.maximum(d2, 0), np.maximum(dz, 0)
    return np.minimum(np.maximum(d2, dz), 0) + np.hypot(w0, w1) - BEVEL


def normal(p, e=0.012):
    ex = np.array([e, 0, 0]); ey = np.array([0, e, 0]); ez = np.array([0, 0, e])
    n = np.stack([scene(p + ex) - scene(p - ex), scene(p + ey) - scene(p - ey), scene(p + ez) - scene(p - ez)], -1)
    return n / (np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9)


def nrm(v):
    v = np.asarray(v, float); return v / np.linalg.norm(v)


# ---------------------------------------------------------------- camera + march
yaw, pitch = np.radians(32), np.radians(24)
to_cam = np.array([np.sin(yaw) * np.cos(pitch), np.sin(pitch), np.cos(yaw) * np.cos(pitch)])
fwd = -to_cam
right = nrm(np.cross(fwd, [0, 1, 0])); up = np.cross(right, fwd)
ys, xs = np.mgrid[0:H * SS, 0:W * SS]
u = ((xs + 0.5) / SS - W / 2) / 38.0
v = (H / 2 - (ys + 0.5) / SS) / 38.0 + 0.12
org = to_cam * 8 + u[..., None] * right + v[..., None] * up
dirv = np.broadcast_to(fwd, org.shape)

t = np.zeros(org.shape[:2]); hit = np.zeros(org.shape[:2], bool); alive = np.ones_like(hit)
for _ in range(160):
    p = org + dirv * t[..., None]
    dist = scene(p)
    newhit = alive & (dist < 0.0015)
    hit |= newhit; alive &= ~newhit & (t < 16)
    t = np.where(alive, t + np.maximum(dist * 0.9, 0.002), t)
P = org + dirv * t[..., None]
Nn = normal(P)
V = -dirv

KEY = nrm([-0.55, 0.8, 0.45]); FILL = nrm([0.8, 0.1, 0.6]); RIM = nrm([-0.35, 0.55, -0.85])
FLOOR_Y = -1.0 - 0.02


def soft_shadow(p, L, k=10.0):
    res = np.ones(p.shape[:2]); tt = np.full(p.shape[:2], 0.02)
    for _ in range(48):
        h = scene(p + L * tt[..., None])
        res = np.minimum(res, np.clip(k * h / tt, 0, 1))
        tt = tt + np.clip(h, 0.01, 0.15)
    return np.clip(res, 0, 1)


def ao(p, n):
    occ = 0.0; sca = 1.0
    for i in range(1, 6):
        h = 0.04 * i
        occ = occ + (h - scene(p + n * h)) * sca; sca *= 0.7
    return np.clip(1 - 2.2 * occ, 0, 1)


ndl = lambda L: np.clip((Nn * L).sum(-1), 0, 1)
sh = soft_shadow(P + Nn * 0.003, KEY)
occ = ao(P, Nn)
hv = (KEY + V); hv = hv / np.linalg.norm(hv)
spec = np.clip((Nn * hv).sum(-1), 0, 1) ** 36 * sh
fres = (1 - np.clip((Nn * V).sum(-1), 0, 1)) ** 2.5
rim = fres * np.clip((Nn * RIM).sum(-1) + 0.5, 0, 1)
bounce = np.clip(-Nn[..., 1], 0, 1) * 0.35  # orange floor light from below
col = (ORANGE * (0.06 + 1.0 * (ndl(KEY) * sh)[..., None] + 0.22 * ndl(FILL)[..., None] + bounce[..., None]) * occ[..., None]
       + 0.6 * spec[..., None] * np.array([1, 0.92, 0.82]) + 2.4 * rim[..., None] * np.array([1.0, 0.82, 0.6]))

# floor: invisible black, only warm bounce glow + contact shadow (key light shadow on the floor)
tf = (FLOOR_Y - org[..., 1]) / dirv[..., 1]
PF = org + dirv * tf[..., None]
r = np.hypot(PF[..., 0] * 0.8, PF[..., 2])
glow = np.clip(1 - r / 2.4, 0, 1) ** 1.8
fsh = soft_shadow(PF + np.array([0, 0.01, 0]), KEY, 6.0)
floor = ORANGE * (0.2 * glow * (0.35 + 0.65 * fsh))[..., None]
img = np.where(hit[..., None], col, floor)

# sfumato: depth haze towards black at the back + soft bloom of the bright parts
depth = np.where(hit, t, tf)
fog = np.clip((depth - 7.4) / 2.2, 0, 1)[..., None]
img = img * (1 - 0.55 * fog)
img = img.reshape(H, SS, W, SS, 3).mean((1, 3))
bright = np.clip(img - 0.55, 0, None)
bl = np.stack([np.asarray(Image.fromarray((bright[..., c] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3.0))) / 255.0 for c in range(3)], -1)
img = np.clip(img + 0.3 * bl, 0, 1)
img = img ** 0.95  # tiny lift


# ---------------------------------------------------------------- blue-noise dither to RGB565
def blue_noise(h, w, seed):
    rng = np.random.default_rng(seed); n = rng.random((h, w))
    fy = np.fft.fftfreq(h)[:, None]; fx = np.fft.fftfreq(w)[None, :]
    k = np.exp(-2 * (np.pi * 1.2) ** 2 * (fx ** 2 + fy ** 2))
    for _ in range(6):
        n = n - np.real(np.fft.ifft2(np.fft.fft2(n) * k))
        n = (np.argsort(np.argsort(n.ravel())).reshape(h, w) + 0.5) / n.size
    return n - 0.5


x = img * 255 + np.stack([blue_noise(H, W, s) for s in (11, 12, 13)], -1) * np.array([8, 4, 8])
q = np.stack([np.clip(np.round(x[..., 0] / 8), 0, 31) * 255 / 31, np.clip(np.round(x[..., 1] / 4), 0, 63) * 255 / 63,
              np.clip(np.round(x[..., 2] / 8), 0, 31) * 255 / 31], -1).astype(np.uint8)
Image.fromarray(q).save(OUT + 'placeholder_B_stochastic.png')
Image.fromarray(q).resize((W * 4, H * 4), Image.NEAREST).save(OUT + 'placeholder_B_4x.png')
print('stem/depth', round(STEM, 3), 'hit px', int(hit.sum()))
