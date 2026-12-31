"""The wet blood at the start of the film, and the picture that stands for the film: python3 blood.py [poster|all]

Every drip is a shape with a distance to it. Where shapes come close they flow into each other, and the distance to
the edge says how thick the blood is there, so that light can fall on it."""
import json, re, sys, os, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, gaussian_filter, zoom
W, H, FPS, LAST = 1920, 1080, 60, .92
here = os.path.dirname(os.path.abspath(__file__)); Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
rng = np.random.default_rng(1897)

def letters():
    """The distance to the name, which name.mjs has drawn: below zero inside a letter."""
    m = np.asarray(Image.open(f'{here}/shots/name.png').convert('L'), np.float32) / 255; inside = m > .5; d = (distance_transform_edt(~inside) - distance_transform_edt(inside)).astype(np.float32) / 2
    return (d[::2, ::2] + d[1::2, ::2] + d[::2, 1::2] + d[1::2, 1::2]) / 4

# Every drip has a place, a width, a length, and how fast it runs. Long ones stand apart, with short ones between them.
DRIPS, x = [], -30.
while x < W + 40:
    long = len(DRIPS) % 3 == 1; w = rng.uniform(15, 31) if long else rng.uniform(8, 17)
    x += w * 1.25 + rng.uniform(8, 34); DRIPS.append(dict(x=x, w=w, l=rng.uniform(150, 372) if long else rng.uniform(12, 135), v=rng.uniform(.6, 1.5))); x += w * 1.25
# Drops that have come loose already. They keep away from the drips.
SPOTS = []
while len(SPOTS) < 46:
    x, y, r = rng.uniform(10, W - 10), rng.uniform(850, 1068), float(np.clip(rng.exponential(5.2) + 3, 3, 21))
    if all(abs(x - p['x']) > p['w'] + r + 24 or y > 700 + p['l'] + r + 60 for p in DRIPS) and all(np.hypot(x - a, y - b) > r + c + 26 for a, b, c in SPOTS): SPOTS.append((x, y, r))
noise = lambda s, k: gaussian_filter(np.random.default_rng(k).standard_normal((H // 8 + 2, W // 8 + 2)), s / 8)
def field(s, k): n = zoom(noise(s, k), 8, order=1)[:H, :W]; return (n / n.std()).astype(np.float32)
RIPPLE = field(60, 3) * .35 + field(150, 4) * .8
wavy = lambda x, k: 15 * np.sin(x * .0061 + k) + 9 * np.sin(x * .0137 + 2.1 * k) + 5 * np.sin(x * .031 + .7 * k)

def shape(t, drips=DRIPS, spots=SPOTS):
    """How far every place is from the edge of the blood at a time. Below zero is blood."""
    fall = 60 * t + 1750 * t * t; k = 10.; total = np.zeros((H, W), np.float32)
    def add(d, box=None):
        if box is None: total[:] += np.exp(np.clip(-d / k, -30, 30))
        else: total[box] += np.exp(np.clip(-d / k, -30, 30))
    base = 634 + fall
    # The large mass, between the edge it came from and the edge it drips from
    low, high = Y - base - wavy(X, .4), (-260 + 2300 * max(0, t - .1) ** 1.35 * 1.25 + wavy(X, 3.) * 2.2) - Y
    add(np.maximum(low, high) * .94)
    for p in drips:
        end = base + p['l'] * (1 + 1.1 * t) + 260 * t * p['v']; x0, x1, y1 = int(max(0, p['x'] - 110)), int(min(W, p['x'] + 110)), int(min(H, end + 110))
        if x1 <= x0: continue
        b = (slice(0, y1), slice(x0, x1)); x, y = X[b] - p['x'], Y[b]
        top = max(base - 40, -300 + 2300 * max(0, t - .1) ** 1.35 * 1.25)
        cy = np.clip(y, top, end - p['w']); add(np.hypot(x, y - cy) - p['w'] * p.get('neck', .82), b); add(np.hypot(x, (y - (end - p['w'] * 1.1)) * .86) - p['w'] * 1.12, b)
    for x, y, r in spots:
        yy = y + (30 * t + 900 * t * t) * (.25 + r / 26); b = (slice(int(max(0, yy - 60 - 3 * r)), int(max(0, min(H, yy + 60 + 2 * r)))), slice(int(max(0, x - 60 - r)), int(min(W, x + 60 + r))))
        if total[b].size: add(np.hypot(X[b] - x, (Y[b] - yy) * (.86 if Y[b][0, 0] < yy else 1)) - r, b)
    return -k * np.log(total + 1e-13)

NAME = None
def frame(t, name=True, drips=DRIPS, spots=SPOTS):
    """The blood at a time, as colour and how much of it covers what is behind."""
    global NAME
    if NAME is None: NAME = letters()
    d = shape(t, drips, spots)
    # The blood flows around the letters, a little rounded.
    if name: hole = -NAME + 1.5; d = np.where(d > hole, d, hole)
    cover = np.clip(.5 - d, 0, 1); thick = gaussian_filter(np.clip(-d, 0, None), .8); R = 25.
    bulge = R * np.sqrt(np.clip(1 - (1 - np.clip(thick / R, 0, 1)) ** 2, 0, 1)); surface = gaussian_filter(bulge, 1.4) + RIPPLE * np.clip(thick / 60, 0, 1) * 3.4
    gy, gx = np.gradient(surface); n = 1 / np.sqrt(gx * gx * 1.7 + gy * gy * 1.7 + 1); nx, ny = -gx * 1.3 * n, -gy * 1.3 * n
    light = lambda lx, ly, lz, p: np.clip((nx * lx + ny * ly + n * lz) / np.sqrt(lx * lx + ly * ly + lz * lz), 0, 1) ** p
    deep = np.clip(thick / 70, 0, 1)[..., None]; colour = (1 - deep) * np.array([214, 16, 48.]) + deep * np.array([186, 11, 38.])
    colour = colour * (.60 + .46 * light(-.35, -.6, 1, 2.2))[..., None]
    colour += (light(-.55, -.95, .95, 46) * 235)[..., None] * np.array([1, .90, .90]) + (light(-.35, -.55, 1.1, 9) * 34)[..., None] * np.array([1, .35, .42])
    colour += (light(-.95, -.28, .95, 60) * 190)[..., None] * np.array([1, .93, .94])   # the wet streak on the left of every drip
    colour += (light(.85, .55, .55, 22) * 70)[..., None] * np.array([.86, .55, 1.])   # some lavender from the other side
    moved = np.zeros_like(cover); moved[15:, 9:] = cover[:-15, :-9]
    shade = gaussian_filter(moved, 12) * .36 * (1 - cover)
    a = cover + shade; rgb = np.where(a[..., None] > 0, (colour * cover[..., None] + np.array([43, 11, 46.]) * shade[..., None]) / np.maximum(a, 1e-4)[..., None], 0)
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8), 'RGBA')

def save(i): frame(i / FPS).save(f'{here}/shots/intro/{i:03d}.png', compress_level=1); return i
if __name__ == '__main__':
    os.makedirs(f'{here}/shots/intro', exist_ok=True)
    if 'all' in sys.argv:
        with ProcessPoolExecutor(6) as pool: print(len(list(pool.map(save, range(int(LAST * FPS) + 1)))), 'pictures')
    else:
        def still(blood):
            im = Image.new('RGBA', (W, H), '#ece8f3'); ImageDraw.Draw(im).rectangle((0, 948, W, H), fill='#d9ceec'); im.alpha_composite(blood); return im
        still(frame(0)).convert('RGB').save('shots/poster.png')
        # The same with a drop in the middle that says: press here.
        big = dict(x=960., w=84., l=336., v=1., neck=.42)
        im = still(frame(0, drips=[p for p in DRIPS if abs(p['x'] - 960) > 84 + p['w'] + 20] + [big], spots=[q for q in SPOTS if np.hypot(q[0] - 960, (q[1] - 878) * .8) > 150]))
        s = 4; m = Image.new('L', (W * s, H * s)); cx, cy, r = 964, 634 + 336 - 94, 42
        ImageDraw.Draw(m).polygon([((cx + a) * s, (cy + b) * s) for a, b in ((-r * .72, -r), (r * 1.05, 0), (-r * .72, r))], fill=255); ImageDraw.Draw(m).line([((cx + a) * s, (cy + b) * s) for a, b in ((-r * .72, -r), (r * 1.05, 0), (-r * .72, r), (-r * .72, -r), (r * 1.05, 0))], fill=255, width=15 * s, joint='curve')
        im.paste('#ffffff', (0, 0), m.resize((W, H), Image.LANCZOS)); im.convert('RGB').save('shots/play.png')
