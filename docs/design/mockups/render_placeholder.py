#!/usr/bin/env python3
"""No-thumbnail placeholders for the 136x124 slot: orange box and orange sphere on black.
Ray-cast per pixel, 4x4 supersampling (smooth AA), key light top-left, soft fill, rim light from behind-right,
contact shadow on an invisible floor. Optional ordered (Bayer) dithering down to RGB565.
Output = PNG the FW can store as QOI in xflash (0 B MCU flash). Pepík Cajzl lights his scenes with a Žiguli headlamp.
"""
import os
import numpy as np
from PIL import Image

W, H, SS = 136, 124, 4
ORANGE = np.array([0xF8, 0x65, 0x1B]) / 255.0
OUT = os.path.expanduser('~/Projects/Buza_MK2.7_work/out/docs/mockups/')


def norm(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


KEY = norm(np.array([-0.45, 0.85, 0.35]))    # top-left-front
FILL = norm(np.array([0.7, 0.2, 0.6]))      # right-front, weak
RIM = norm(np.array([-0.3, 0.5, -0.85]))   # behind-right -> edge glow


def shade(n, view, ao=1.0, spec_pow=40):
    lam = lambda L: np.clip((n * L).sum(-1), 0, 1)[..., None]
    h = norm(KEY + view)
    spec = np.clip((n * h).sum(-1), 0, 1)[..., None] ** spec_pow
    fres = (1 - np.clip((n * view).sum(-1), 0, 1)) ** 3
    rim = (fres * np.clip((n * RIM).sum(-1) + 0.6, 0, 1))[..., None]
    col = ORANGE * (0.10 + 0.95 * lam(KEY) + 0.25 * lam(FILL)) * ao
    col = col + 0.55 * spec + rim * np.array([1.0, 0.85, 0.65]) * 1.6
    return col


def camera():
    ys, xs = np.mgrid[0:H * SS, 0:W * SS]
    u = (xs + 0.5) / SS - W / 2
    v = H / 2 - (ys + 0.5) / SS
    # orthographic camera looking down at 30 deg, from front-right
    yaw, pitch = np.radians(35), np.radians(30)  # camera front-right, 30 deg above
    to_cam = np.array([np.sin(yaw) * np.cos(pitch), np.sin(pitch), np.cos(yaw) * np.cos(pitch)])
    fwd = -to_cam
    right = norm(np.cross(fwd, [0, 1, 0]))
    up = np.cross(right, fwd)
    scale = 1 / 30.0
    org = -fwd * 6 + (u[..., None] * right + v[..., None] * up) * scale + np.array([0, 0.15, 0])
    d = np.broadcast_to(fwd, org.shape)
    return org, d


def floor_shadow(org, d, cx, r):
    t = -(org[..., 1] + 1.0) / d[..., 1]  # floor y = -1
    p = org + d * t[..., None]
    dist = np.hypot(p[..., 0] - cx[0], p[..., 2] - cx[1])
    s = np.clip(1 - dist / r, 0, 1) ** 1.6
    return s  # 0..1 shadow strength on black: show as faint orange bounce light instead


def render(kind):
    org, d = camera()
    col = np.zeros(org.shape)
    hit = np.zeros(org.shape[:2], bool)
    if kind == 'sphere':
        oc = org - np.array([0, 0, 0])
        b = (oc * d).sum(-1)
        c = (oc * oc).sum(-1) - 1.0
        disc = b * b - c
        hit = disc > 0
        t = -b - np.sqrt(np.clip(disc, 0, None))
        p = org + d * t[..., None]
        n = norm(p)
        col = shade(n, -d)
    else:  # box: slab test on [-0.8,0.8]^3, slightly rounded look via normal blend at edges
        lo, hi = -0.8, 0.8
        inv = 1 / np.where(d == 0, 1e-9, d)
        t1, t2 = (lo - org) * inv, (hi - org) * inv
        tmin = np.minimum(t1, t2).max(-1)
        tmax = np.maximum(t1, t2).min(-1)
        hit = tmax > np.maximum(tmin, 0)
        p = org + d * tmin[..., None]
        a = np.abs(p) / hi
        idx = a.argmax(-1)
        n = np.zeros_like(p)
        np.put_along_axis(n, idx[..., None], np.sign(np.take_along_axis(p, idx[..., None], -1)), -1)
        # bevel: soften normals within 4 % of an edge (catches the rim light like a real chamfer)
        edge = np.clip((a - 0.92) / 0.08, 0, 1)
        n = norm(n + 0.6 * np.sign(p) * edge * (1 - (np.arange(3) == idx[..., None])))
        col = shade(n, -d, spec_pow=24)
    # bounce light on the floor under the object (orange glow, fades into black)
    glow = floor_shadow(org, d, (0, 0), 1.9 if kind == 'sphere' else 2.1)
    contact = floor_shadow(org, d, (0, 0), 1.15 if kind == 'sphere' else 1.25)
    bg = ORANGE[None, None] * (0.24 * glow * (1 - 0.85 * contact))[..., None]
    img = np.where(hit[..., None], col, bg)
    img = img.reshape(H, SS, W, SS, 3).mean((1, 3))
    return np.clip(img, 0, 1)


BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0 - 0.5


def blue_noise(h, w, seed=7, iters=6):
    """Cheap blue-ish noise: white noise high-passed a few times and re-ranked to a flat -0.5..0.5 histogram.
    Stochastic like film grain, but without the clumps of white noise (Pepík Cajzl's dither is called dandruff)."""
    def gaussian_filter(a, sigma, mode='wrap'):  # periodic blur via FFT, no scipy needed
        fy = np.fft.fftfreq(a.shape[0])[:, None]
        fx = np.fft.fftfreq(a.shape[1])[None, :]
        k = np.exp(-2 * (np.pi * sigma) ** 2 * (fx ** 2 + fy ** 2))
        return np.real(np.fft.ifft2(np.fft.fft2(a) * k))
    rng = np.random.default_rng(seed)
    n = rng.random((h, w))
    for _ in range(iters):
        n = n - gaussian_filter(n, 1.2, mode='wrap')
        n = (np.argsort(np.argsort(n.ravel())).reshape(h, w) + 0.5) / n.size
    return n - 0.5


def to565(img, dither):
    x = img * 255
    if dither == 'stochastic':
        th = np.stack([blue_noise(H, W, s) for s in (1, 2, 3)], -1)  # own noise per channel, no colour banding
        x = x + th * np.array([8, 4, 8])
    elif dither:
        th = np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W][..., None]
        x = x + th * np.array([8, 4, 8])
    r = np.clip(np.round(x[..., 0] / 8), 0, 31)
    g = np.clip(np.round(x[..., 1] / 4), 0, 63)
    b = np.clip(np.round(x[..., 2] / 8), 0, 31)
    return np.stack([r * 255 / 31, g * 255 / 63, b * 255 / 31], -1).astype(np.uint8)


if __name__ == '__main__':
    tiles = []
    for kind, modes in (('box', (False, True, 'stochastic')), ('sphere', (False, True, 'stochastic'))):
        img = render(kind)
        for dith in modes:
            a = to565(img, dith)
            tag = {False: '', True: '_dither', 'stochastic': '_stochastic'}[dith]
            Image.fromarray(a).save(OUT + f'placeholder_{kind}{tag}.png')
            tiles.append((f'{kind} {dith if dith else "plain 565"}'.replace('True', 'bayer'), Image.fromarray(a)))
    from PIL import ImageDraw, ImageFont
    f = ImageFont.load_default(size=22)
    s = Image.new('RGB', (len(tiles) * (W * 3 + 12), H * 3 + 40), (40, 40, 40))
    dd = ImageDraw.Draw(s)
    for k, (lab, im) in enumerate(tiles):
        x = k * (W * 3 + 12)
        dd.text((x + 4, 6), lab, fill='white', font=f)
        s.paste(im.resize((W * 3, H * 3), Image.NEAREST), (x, 36))
    s.save(OUT + 'placeholder_sheet.png')
    print(OUT + 'placeholder_sheet.png')
