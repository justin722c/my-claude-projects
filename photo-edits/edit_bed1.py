import sys
import numpy as np
from PIL import Image, ImageFilter

P = dict(
    k1=-0.02,        # barrel correction (negative = pull edges in at source)
    a=-3.9e-5,       # keystone: verticals converge toward bottom
    roll=0.0156,     # radians of roll
    ev=-0.30,        # global exposure change (stops)
    shadow=0.40,     # shadow lift strength
    win_amt=0.55,    # window highlight compression
    fan_amt=0.55,    # fan bulb highlight compression
)

src = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32) / 255.0
H, W, _ = src.shape
xc, yc = W / 2, H / 2
norm = np.hypot(xc, yc)


def to_lin(x): return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)
def to_srgb(x):
    x = np.clip(x, 0, 1)
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - 0.055)


def soft_mask(box, feather):
    m = Image.new('L', (W, H), 0)
    m.paste(255, box)
    m = m.filter(ImageFilter.GaussianBlur(feather))
    return np.asarray(m).astype(np.float32) / 255.0


# ---------------- tone (done in source geometry) ----------------
lin = to_lin(src)
L = 0.2126 * lin[..., 0] + 0.7152 * lin[..., 1] + 0.0722 * lin[..., 2]

# local (blurred) luminance for halo-free shadow / highlight masks
Limg = Image.fromarray((np.clip(L, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8))
Lb = np.asarray(Limg.filter(ImageFilter.GaussianBlur(25))).astype(np.float32) / 255.0  # perceptual

# 1) global exposure down
gain = 2 ** P['ev']
# 2) shadow lift: up to +1.2 stops where local area is dark, fading out by mid-tones
shadow_w = np.clip((0.45 - Lb) / 0.35, 0, 1) ** 1.5
gain = gain * 2 ** (P['shadow'] * 2.6 * shadow_w)

out = lin * gain[..., None]
out = out / (1 + 0.15 * np.clip(out - 0.75, 0, None))
img = to_srgb(out)

def roll(x, knee, top):
    # monotonic shoulder, slope 1 at knee, maps 1.0 -> top
    t = np.clip((x - knee) / (1 - knee), 0, 1)
    return x - (1 - top) * t ** 2

lum = img.mean(2)
# 3) window: shoulder + a little midtone contrast so trees / slats read
win = soft_mask((868, 212, 1050, 760), 6)
w_l = roll(lum, 0.5, 0.93)
mid = 0.6
w_l = np.clip(mid + (w_l - mid) * 1.18, 0, 0.97)   # contrast about mid
w_l = np.minimum(w_l, roll(lum, 0.55, 0.95) + 0.08)
ratio_w = np.where(lum > 1e-3, w_l / np.maximum(lum, 1e-3), 1)
# 4) fan glow: smooth darkening driven by blurred brightness (globe + its bloom together)
fan = soft_mask((880, 0, 1200, 170), 20)
lb = np.asarray(Image.fromarray((lum*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(12))).astype(np.float32)/255
ratio_f = 1 - 0.20 * np.clip((lb - 0.75) / 0.25, 0, 1) ** 1.2
ratio = 1 + (ratio_w - 1) * win * P['win_amt'] / 0.55 + (ratio_f - 1) * fan * P['fan_amt'] / 0.55
img = np.clip(img * ratio[..., None], 0, 1)

# ---------------- geometry ----------------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
dx, dy = xx - xc, yy - yc
# roll
rx = dx + P['roll'] * dy
ry = dy - P['roll'] * dx
# keystone (per-row horizontal scale about centre)
kx = rx * (1 + P['a'] * ry)
ky = ry
# lens distortion
r2 = (kx ** 2 + ky ** 2) / norm ** 2
f = 1 + P['k1'] * r2
sx = xc + kx * f
sy = yc + ky * f

# find scale that keeps all samples inside (crop to fill, same aspect)
def valid_scale():
    for s in np.linspace(1.0, 0.85, 151):
        bx = xc + (xx[::8, ::8] - xc) * s
        by = yc + (yy[::8, ::8] - yc) * s
        ddx, ddy = bx - xc, by - yc
        rx_ = ddx + P['roll'] * ddy; ry_ = ddy - P['roll'] * ddx
        kx_ = rx_ * (1 + P['a'] * ry_)
        f_ = 1 + P['k1'] * (kx_ ** 2 + ry_ ** 2) / norm ** 2
        X = xc + kx_ * f_; Y = yc + ry_ * f_
        if X.min() >= 0 and Y.min() >= 0 and X.max() <= W - 1 and Y.max() <= H - 1:
            return s
    return 0.85

s = valid_scale()
print('crop scale', round(float(s), 4))
dx, dy = (xx - xc) * s, (yy - yc) * s
rx = dx + P['roll'] * dy; ry = dy - P['roll'] * dx
kx = rx * (1 + P['a'] * ry)
f = 1 + P['k1'] * (kx ** 2 + ry ** 2) / norm ** 2
sx = np.clip(xc + kx * f, 0, W - 1.001); sy = np.clip(yc + ry * f, 0, H - 1.001)

x0 = np.floor(sx).astype(int); y0 = np.floor(sy).astype(int)
fx = (sx - x0)[..., None]; fy = (sy - y0)[..., None]
res = (img[y0, x0] * (1 - fx) * (1 - fy) + img[y0, x0 + 1] * fx * (1 - fy)
       + img[y0 + 1, x0] * (1 - fx) * fy + img[y0 + 1, x0 + 1] * fx * fy)

o = Image.fromarray((np.clip(res, 0, 1) * 255 + 0.5).astype(np.uint8))
o = o.filter(ImageFilter.UnsharpMask(radius=1.2, percent=40, threshold=2))  # recover remap softness
o.save(sys.argv[2], quality=95, subsampling=0)
