"""The sound of the film, made from nothing but sums: python3 sound.py  (reads timing.json, writes sound.wav)
With x behind it, it makes sound-x.wav, for the film that begins with the comparison.

The organ plays the first notes of Bach's Toccata in D minor, which belong to everybody."""
import json, sys, numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
from scipy.io import wavfile
SR = 48000
T = json.load(open('timing.json')); SHORT, CUT, BEATS = 'x' in sys.argv, T.pop('cut'), T.pop('beats')
if SHORT: T = {k: [x - CUT for x in v] if isinstance(v, list) else v - CUT for k, v in T.items()}
END = T['stop'] + .2
rng = np.random.default_rng(1897)  # the year Dracula came out
mix = {k: np.zeros((int(END * SR), 2)) for k in ('dry', 'wet', 'beat')}

def secs(n): return np.arange(int(n * SR)) / SR
def put(x, at, gain=1., pan=0., bus='dry', send=0.):
    """Adds a sound at a time. `pan` goes from -1 to 1, and `send` is how much of it goes to the hall."""
    i = int(at * SR)
    if x.ndim == 1: x = np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], 1) * 1.414
    if i < 0: x, i = x[-i:], 0
    n = min(len(x), len(mix[bus]) - i)
    if n <= 0: return
    mix[bus][i:i + n] += x[:n] * gain
    if send: mix['wet'][i:i + n] += x[:n] * gain * send
def band(x, lo, hi, order=2): return sosfilt(butter(order, [lo, hi], 'band', fs=SR, output='sos'), x, axis=0)
def low(x, f, order=2): return sosfilt(butter(order, f, 'low', fs=SR, output='sos'), x, axis=0)
def high(x, f, order=2): return sosfilt(butter(order, f, 'high', fs=SR, output='sos'), x, axis=0)
def noise(d): return rng.standard_normal(int(d * SR))
def sweep(f0, f1, d, bend=1.): t = secs(d) / d; f = f0 * (f1 / f0) ** (t ** bend); return np.sin(2 * np.pi * np.cumsum(f) / SR)
def fade(x, a=.002, r=.01): n, m = min(int(a * SR), len(x)), min(int(r * SR), len(x)); x = x.copy(); x[:n] *= np.linspace(0, 1, n)[:, None] if x.ndim > 1 else np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m)[:, None] if x.ndim > 1 else np.linspace(1, 0, m); return x
def midi(n): return 440 * 2 ** ((n - 69) / 12)

# --- instruments ---------------------------------------------------------------------------------------------
def thud(k):  # a box that lands
    d = .2; t = secs(d); x = sweep(120 - 30 * k, 44, d, .6) * np.exp(-t * 22); return fade(x + band(noise(d), 300, 1800) * np.exp(-t * 70) * .35 + band(noise(d), 90, 260) * np.exp(-t * 30) * .5)
def slam():
    d = 1.3; t = secs(d); x = sweep(110, 30, d, .35) * np.exp(-t * 4.2) * 1.3 + low(noise(d), 900) * np.exp(-t * 13) * .9 + high(noise(d), 2500) * np.exp(-t * 32) * .3; return fade(np.tanh(x * 1.5), r=.2)
def plink(f=620, size=1.):  # a drop that falls in water: the pitch jumps up
    d = .42; t = secs(d); a = np.sin(2 * np.pi * np.cumsum(f * (1 + 1.5 * np.clip(t / .075, 0, 1) ** 1.6)) / SR) * np.exp(-t * 27 / size); b = np.zeros_like(a); q = int(.085 * SR); t2 = t[:-q]
    b[q:] = np.sin(2 * np.pi * np.cumsum(f * 1.9 * (1 + .8 * np.clip(t2 / .05, 0, 1))) / SR) * np.exp(-t2 * 40) * .45; return fade(a + b + high(noise(d), 3000) * np.exp(-t * 190) * .12)
def bubble(f, d=.07): t = secs(d); return fade(np.sin(2 * np.pi * np.cumsum(f * (1 + .9 * t / d)) / SR) * np.sin(np.pi * t / d) ** 1.3)
def whoosh(d, f0, f1, peak=.7):
    n, out, t = noise(d), np.zeros(int(d * SR)), secs(d) / d; f = f0 * (f1 / f0) ** t; edges = np.geomspace(min(f0, f1) * .7, max(f0, f1) * 1.4, 13)
    for a, b in zip(edges, edges[1:]): out += band(n, a, b, 1) * np.exp(-(np.log(f / np.sqrt(a * b)) / .33) ** 2)
    env = np.where(t < peak, (t / peak) ** 2, ((1 - t) / (1 - peak)) ** 1.5); return fade(out * env * 2.2)
def organ(notes, d, bright=1., attack=.012, release=.16):
    t = secs(d); out = np.zeros((len(t), 2)); bars = [(.5, .55), (1, 1.), (1.5, .32), (2, .75 * bright), (3, .42 * bright), (4, .42 * bright), (5, .16 * bright), (6, .2 * bright), (8, .22 * bright)]
    for n in notes:
        f = midi(n)
        for m, g in bars:
            for ch, cents in ((0, -3.5), (1, 3.5)): out[:, ch] += np.sin(2 * np.pi * f * m * 2 ** (cents / 1200) * t + rng.uniform(0, 6.28)) * g
    chiff = high(noise(d), 1800)[:, None] * np.exp(-t * 60)[:, None] * .25
    return fade(out / len(notes) ** .7 * .3 + chiff * .3, attack, release)
def saw(f, d): t = secs(d); return 2 * ((f * t) % 1) - 1
def bass(n, d=.21): t = secs(d); f = midi(n); return fade((low(saw(f, d) + .6 * saw(f * 1.004, d), 420) * 1.3 + np.sin(2 * np.pi * f * t)) * np.exp(-t * 5.5), .003, .04)
def kick(): d = .3; t = secs(d); return fade(np.tanh((sweep(165, 46, d, .32) * np.exp(-t * 11) + high(noise(d), 2000) * np.exp(-t * 260) * .5) * 1.6))
def clap(): d = .24; t = secs(d); e = sum(np.exp(-np.clip(t - o, 0, 9) * k) * (t >= o) for o, k in ((0, 190), (.011, 190), (.023, 26))); return fade(band(noise(d), 900, 3800) * e * .8)
def hat(o=False): d = .16 if o else .05; t = secs(d); return fade(high(noise(d), 7500) * np.exp(-t * (22 if o else 85)))
def tick(f=2100): d = .05; t = secs(d); return fade(np.sin(2 * np.pi * f * t) * np.exp(-t * 130) + high(noise(d), 4000) * np.exp(-t * 320) * .5)
def pluck(n, d=.5): t = secs(d); f = midi(n); return fade((np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9) + .25 * np.sin(2 * np.pi * f * 4.01 * t) * np.exp(-t * 24)) * np.exp(-t * 9))
def heart_beat(g=1., f=62): d = .26; t = secs(d); return g * fade(np.sin(2 * np.pi * np.cumsum(f * (1 - .35 * t / d)) / SR) * np.exp(-t * 15) + low(noise(d), 160) * np.exp(-t * 24) * .8, .006, .05)
def heart(at, g=1.):  # lub-dub
    for o, f, k in ((0, 62, 1.), (.2, 78, .7)): put(heart_beat(1., f), at + o, g * k, send=.12)

# --- 0. the blood that runs off the screen -------------------------------------------------------------------
def splat(): d = .5; t = secs(d); return fade(band(noise(d), 180, 1500) * np.exp(-t * 15) + band(noise(d), 1500, 5200) * np.exp(-t * 42) * .5 + sweep(150, 38, d, .4) * np.exp(-t * 9))
if not SHORT:
  put(slam(), 0, .75, send=.4); put(splat(), 0, .8, send=.35); put(organ([38, 45, 50], .5, .6, release=.35), 0, .55, send=.6); put(whoosh(.95, 1500, 130, .34), .02, .8, send=.25)
  for i in range(38): u = rng.random(); put(bubble(rng.uniform(260, 1100) * (1.25 - .7 * u), rng.uniform(.035, .09)), .05 + .8 * u, rng.uniform(.08, .26), pan=rng.uniform(-.9, .9), send=.3)

# --- 1. four boxes -------------------------------------------------------------------------------------------
def crate(k): d = .55; t = secs(d); return fade(np.tanh((sweep(92 - 7 * k, 33, d, .45) * np.exp(-t * 9) * 1.2 + band(noise(d), 80, 420) * np.exp(-t * 20) * .8 + band(noise(d), 500, 2600) * np.exp(-t * 60) * .3) * 1.3), r=.08)
for i, at in enumerate([] if SHORT else T['lands']): put(crate(i), at, .85, pan=(-.3, .2)[i % 2], send=.22)
I = T['intro']; put(slam(), I + 1.85, .95, send=.3)
put(organ([69, 81, 57], .13), I + 1.86, .8, send=.5); put(organ([67, 79, 55], .11), I + 1.99, .75, send=.5); put(organ([69, 81, 57, 45], .52, release=.3), I + 2.10, .85, send=.7)   # A, G, A
put(plink(560, 1.3), .03 if SHORT else T['drop'] + .02, .85, pan=.35, send=.6)
if SHORT: put(heart_beat(.9), BEATS[0], pan=.3, send=.12); put(heart_beat(.75, 78), BEATS[1], pan=.3, send=.12)
run = np.linspace(T['dive'] + .02, T['price'] - .1, 5)
for at, n in zip(run, (67, 65, 64, 62, 61)): put(organ([n, n + 12, n - 12], .125 if n != 61 else .15), at, .62, send=.45)   # G, F, E, D, C sharp
put(whoosh(.62, 250, 2600, .93), T['dive'], .5, send=.2)

# --- the beat ------------------------------------------------------------------------------------------------
B = .5; start, stop = T['price'], T['race']
put(slam(), start, .55, send=.2); put(organ([50, 57, 62, 65, 69], .8, .8, release=.4), start, .5, send=.5)
line = [38, 38, 50, 38, 41, 38, 43, 41, 38, 38, 50, 38, 44, 43, 41, 37]
for k in range(int(round((stop - start) / B))):
    at = start + k * B; put(kick(), at, .62, bus='beat')
    if k % 2: put(clap(), at, .30, bus='beat', send=.12)
    for j in range(2): put(bass(line[(k * 2 + j) % 16]), at + j * B / 2, .46, bus='beat')
    put(hat(), at + B / 2, .16, pan=.2, bus='beat')
    if start + 2.5 <= at: put(hat(), at + B / 4, .07, pan=-.3, bus='beat'); put(hat(), at + B * .75, .09, pan=.3, bus='beat')
    if k == int(round((stop - start) / B)) - 1:
        for j in range(4): put(clap(), at + j * B / 4, .12 + .05 * j, bus='beat', send=.15)
chords = [[62, 65, 69], [62, 65, 70], [62, 67, 70], [61, 64, 69]]
for k in range(int((stop - start) / 2)):
    for o in (.75, 1.25): put(organ(chords[k % 4], .17, .55), start + k * 2 + o, .24, bus='beat', send=.25)

# --- 2. the price, and the drop that it costs ----------------------------------------------------------------
put(whoosh(.5, 400, 1500, .8), T['price'] + .78, .2, send=.15)
put(tick(1700), T['click'], .8); put(tick(1200), T['click'] + .07, .45); put(bubble(420, .1), T['click'] + .05, .5, send=.2)
put(plink(600, 1.6), T['splash'], .95, pan=-.05, send=.7)
d = T['drain']; put(whoosh(.5, 180, 1100, .85), d - .36, .55, send=.25)

# --- 3. the drips --------------------------------------------------------------------------------------------
put(low(slam(), 1500), d, .5, send=.3); put(whoosh(1.0, 1600, 240, .2), d, .42, send=.2)
for i in range(44): put(bubble(rng.uniform(240, 1100), rng.uniform(.04, .1)), d + .06 + 1.05 * rng.random() ** 1.3, rng.uniform(.06, .22), pan=rng.uniform(-.8, .8), send=.25)
for i, n in enumerate((74, 77, 81, 86)): put(plink(midi(n) * .62, .7), d + .84 + i * .11, .3, pan=-.5 + i * .33, send=.4)

# --- 4 to 7. words, veins, the town and the tubes ------------------------------------------------------------
scale = [62, 65, 67, 69, 72, 74, 77, 79, 81, 84]
for i, at in enumerate(T['rows']): put(pluck(scale[i], .3), at, .34, pan=(-1) ** i * .3, send=.3); put(tick(2400), at, .2)
v = T['veins']; put(whoosh(.85, 260, 900, .6), v, .42, send=.2); heart(v + .02, .95); heart(v + .77, .8)
for i in range(12): put(bubble(300 + 34 * i, .07), v + .06 + i * .05, .15, pan=-.7 + i * .12, send=.2)
m = T['map']; put(plink(360, 1.4), m + .06, .55, send=.5); penta = [62, 65, 67, 69, 72, 74, 77, 79, 81, 84, 86]
for i, at in enumerate(T['pops'][1:]): put(plink(midi(penta[int(i / 48 * 10.9)]) * .55, .5), at, .13, pan=rng.uniform(-.8, .8), send=.4)
for i, at in enumerate(T['fills']):
    d6 = .6; t = secs(d6) / d6; f = (170 + 26 * i) * (1 + 1.9 * t ** 1.7); put(fade((band(noise(d6), 300, 2600) * .22 + np.sin(2 * np.pi * np.cumsum(f) / SR) * .4) * np.sin(np.pi * t.clip(0, .97) ** .6), .02, .05), at, .3, pan=-.7 + .28 * i, send=.2)
    put(pluck([62, 65, 69, 72, 74, 77][i], .4), at + .52, .28, pan=-.7 + .28 * i, send=.35)

# --- 8. the agent --------------------------------------------------------------------------------------------
a, b = T['typed']; put(low(slam(), 900), T['agent'], .35, send=.2)
for i in range(38): put(tick(rng.uniform(1500, 2300)), a + (b - a) * (i + rng.uniform(-.2, .2)) / 38, rng.uniform(.13, .24), pan=rng.uniform(-.15, .15))
for i, at in enumerate(T['called']): put(tick(1300 + 250 * i), at, .5); put(pluck([69, 72, 76][i], .4), at + .01, .36, send=.35)
put(organ([62, 66, 69, 74], .5, .8, release=.3), T['answer'], .42, send=.55)

# --- 9. the start --------------------------------------------------------------------------------------------
put(slam(), T['race'], .7, send=.35); put(organ([50, 57, 62], .4, .7, release=.3), T['race'], .5, send=.5); put(tick(1400), T['race'] + .25, .45, send=.15)
put(tick(2800), T['go'], .8, send=.2); put(kick(), T['go'], .7); put(plink(640, 1.1), T['go'] + .04, .75, pan=-.45, send=.45)
at, step, end = T['go'] + .125, .125, T['there']
while at < end - .02: put(tick(1150 if int(at * 8) % 2 else 1000), at, .22, pan=.3); at += step
for i in range(4): put(pluck(45 + [0, 3, 7, 10][i], .6), T['go'] + .5 + (end - T['go'] - .5) * (i + 1) / 4, .34, pan=.2 + i * .15, send=.3)
put(slam(), end + .04, .7, send=.35); put(organ([62, 66, 69, 74], .45, .9, release=.3), end + .04, .45, send=.6)

# --- 10. doing nothing ---------------------------------------------------------------------------------------
m = T['memory']; d = .86; t = secs(d) / d; pour = band(noise(d), 200, 2400) * (.5 + .5 * low(noise(d), 24) * 9).clip(0, 1.4); f = 190 * (1 + 2.6 * t ** 1.8)
put(fade((pour * .5 + np.sin(2 * np.pi * np.cumsum(f) / SR) * .35) * np.sin(np.pi * t.clip(0, .97) ** .6), .03, .06), m + .2, .5, pan=-.05, send=.2)
for i in range(24): put(bubble(rng.uniform(200, 500) * (1 + i / 18), .06), m + .22 + i * .034, .13, pan=rng.uniform(-.4, .2))
for k in range(2): put(thud(.4), m + .05 + k * .1, .5, pan=-.1 + k * .4, send=.1)
put(plink(700, 1.4), m + 1.08, .85, pan=.45, send=.75)
put(slam(), T['few'], .7, send=.4); put(organ([50, 57, 62, 65, 69], .9, .8, release=.45), T['few'], .5, send=.6)

# --- 11. the name --------------------------------------------------------------------------------------------
h = T['hit']; put(whoosh(.42, 300, 1800, .95), T['end'], .22)
put(slam(), h, 1., send=.5); put(plink(420, 2.), h, .5, send=.6); put(whoosh(.8, 3800, 500, .06), h, .5, send=.4)
for i in range(26): put(bubble(rng.uniform(300, 1300), .05), h + .15 + .9 * rng.random() ** 1.6, rng.uniform(.04, .14), pan=rng.uniform(-.9, .9), send=.4)
put(organ([38, 50, 57, 62, 66, 69, 74], 2.3, .9, release=1.2), h, .62, send=.8)   # ends in D major, so all is well
heart(h + 1.55, .8); heart(h + 2.4, .62)

# --- the hall, and the balance -------------------------------------------------------------------------------
d = 2.4; t = secs(d); hall = np.stack([low(high(noise(d), 160), 5200) * np.exp(-t * 2.9) for _ in range(2)], 1); hall[:int(.012 * SR)] = 0; hall /= np.sqrt((hall ** 2).sum(0))
wet = np.stack([fftconvolve(mix['wet'][:, c], hall[:, c])[:len(mix['wet'])] for c in range(2)], 1)
# The beat makes way for the big moments.
duck = np.ones(len(mix['beat']))
for at, deep, length in [(T['drain'] - .34, .45, .9), (T['answer'], .3, .5)]: i = int(at * SR); n = int(length * SR); duck[i:i + n] *= 1 - deep * np.linspace(1, 0, n)
out = mix['dry'] + mix['beat'] * duck[:, None] + wet * .55
out = high(out, 28); out = np.tanh(out / np.percentile(np.abs(out), 99.7) * .82); tail = int(.35 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
name = 'sound-x.wav' if SHORT else 'sound.wav'; wavfile.write(name, SR, (out / np.abs(out).max() * .89 * 32767).astype(np.int16)); print(name, round(len(out) / SR, 2), 's')
