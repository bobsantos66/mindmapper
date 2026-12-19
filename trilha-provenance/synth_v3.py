"""Zabumba + triangulo (xote 80 BPM) e ambiencia rural (galo, passaros, sino de vaca), tudo sintetizado em numpy.
Sem amostras reais: soa como sintese, nao como gravacao. Gera _work/v3_percussao_raw.wav e _work/v3_ambiente_raw.wav (48 kHz).
"""
import os
import numpy as np
import soundfile as sf

SR = 48000
BPM = 80
SPB = 60 / BPM
S16 = SPB / 4
LEN = 76.0
N = int(LEN * SR)
rng = np.random.default_rng(7)
WORK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_work')

ENERGY = [(0, .12), (2, .18), (3, .22), (6, .30), (18, .38), (19.5, .35), (27, .48), (36, .60), (42, .50),
          (43.4, .30), (48, .36), (51, .55), (53.5, .72), (54, .85), (57, 1.0), (60, .85), (63, .45), (65, .25),
          (67, .12), (69, .04), (72, 0), (76, 0)]
es = np.array([e[0] for e in ENERGY]); ev = np.array([e[1] for e in ENERGY])


def energy(t):
    return float(np.interp(t, es, ev))


def add(buf, t, x, gain=1.0):
    i = int(t * SR)
    if i < 0 or i >= len(buf):
        return
    j = min(len(buf), i + len(x))
    buf[i:j] += x[:j - i] * gain


def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x); s = 0.0
    for k in range(len(x)):
        s = (1 - a) * x[k] + a * s
        y[k] = s
    return y


def bp(x, f0, f1):
    from scipy.signal import butter, sosfilt
    sos = butter(2, [f0, f1], btype='band', fs=SR, output='sos')
    return sosfilt(sos, x)


def zab_dum(v):                                   # bumbo grave: sweep de seno + pancada de pele
    n = int(0.42 * SR); t = np.arange(n) / SR
    f = 62 + 70 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 9)
    click = bp(rng.standard_normal(n), 900, 3500) * np.exp(-t * 90) * 0.35
    return (body + click) * v


def zab_ta(v):                                    # baqueta na pele: estalo curto, medio-grave
    n = int(0.16 * SR); t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 38) * 0.6
    nz = bp(rng.standard_normal(n), 1200, 5200) * np.exp(-t * 55)
    return (tone + nz) * v


PART = np.array([2870, 4120, 5890, 7340, 9650], float)


def tri(open_, v):
    dur = 0.9 if open_ else 0.11
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for k, f in enumerate(PART):
        x += np.sin(2 * np.pi * f * (1 + rng.uniform(-0.002, 0.002)) * t) * np.exp(-t * (7 + 3 * k if open_ else 40 + 10 * k)) / (k + 1.5)
    x += bp(rng.standard_normal(n), 5000, 11000) * np.exp(-t * (30 if open_ else 80)) * 0.15
    return x * v


def build_perc():
    out = np.zeros(N)
    total_slots = int(LEN / S16)
    for s in range(total_slots):
        t = s * S16
        bar = int(t // (4 * SPB)) + 1
        active = (3 <= bar <= 20) or (bar == 2 and t >= 3.0 + 0.0 and False)
        if not active:
            continue
        e = energy(t)
        slot = s % 8
        jit = rng.normal(0, 0.003)
        hv = 0.30 + 0.70 * e ** 0.8
        if slot in (0, 4):
            add(out, t + jit, zab_dum(hv * (1.0 if slot == 0 else 0.8)), 0.9)
        elif slot in (3, 7):
            add(out, t + jit, zab_ta(hv * 0.8), 0.8)
        # triangulo: fechado nos tempos pares, aberto no 4o e 8o slots
        if slot in (3, 7):
            add(out, t + jit, tri(True, 0.55 + 0.25 * e), 0.6)
        elif slot % 2 == 0:
            add(out, t + jit, tri(False, 0.35 + 0.2 * e), 0.5)
    # fecho: ultima batida seca no acorde final (60 s = compasso 21)
    add(out, 60.0, zab_dum(1.0), 0.9)
    add(out, 60.0, tri(True, 0.8), 0.6)
    return out


# ---- ambiencia ----------------------------------------------------------------------------
def chirp(f0, f1, dur, fm=0.0, fmf=0.0):
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 + (f1 - f0) * (t / dur) ** 1.5
    ph = 2 * np.pi * np.cumsum(f) / SR + fm * np.sin(2 * np.pi * fmf * t)
    env = np.sin(np.pi * t / dur) ** 2
    return np.sin(ph) * env


def bird_phrase(base):
    seq = []
    for _ in range(rng.integers(3, 7)):
        f0 = base * rng.uniform(0.9, 1.25); f1 = f0 * rng.uniform(0.7, 1.5)
        seq.append(chirp(f0, f1, rng.uniform(0.05, 0.14), fm=rng.uniform(0, 3), fmf=rng.uniform(20, 60)))
        seq.append(np.zeros(int(rng.uniform(0.02, 0.08) * SR)))
    return np.concatenate(seq)


def rooster():
    segs = [(0.0, 0.26, 560, 760), (0.34, 0.2, 640, 700), (0.6, 0.34, 620, 940), (1.02, 0.95, 900, 520)]
    out = np.zeros(int(2.3 * SR))
    for st, dur, f0, f1 in segs:
        n = int(dur * SR); t = np.arange(n) / SR
        f = f0 + (f1 - f0) * (t / dur)
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = sum(np.sin(h * ph) / h ** 1.2 for h in range(1, 9))
        x *= 1 + 0.12 * np.sin(2 * np.pi * 38 * t)           # roughness vocal
        env = np.minimum(1, t / 0.02) * np.minimum(1, (dur - t) / 0.05)
        i = int(st * SR); out[i:i + n] += x * env
    out = bp(out, 300, 4500)
    return out / np.max(np.abs(out))


COW_MODES = [(1.0, 1.0, 5.5), (1.52, 0.7, 7), (2.14, 0.5, 9), (2.76, 0.3, 12)]


def cowbell(f=640, dur=1.6, v=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for r, a, d in COW_MODES:
        x += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d)
    x *= np.minimum(1, t / 0.002)
    return x / np.max(np.abs(x)) * v


def build_amb():
    out = np.zeros(N)
    # fundo: brisa leve
    nz = lp(rng.standard_normal(N), 700) * 0.02
    for k in range(5):
        pass
    t = np.arange(N) / SR
    amb_env = np.interp(t, [0, 3, 10, 22, 24, 56, 64, 72, 76], [1, .85, .35, .3, .2, .15, .15, .12, .1])
    out += nz * amb_env * 3
    # galo em ~0,35 s (longe, com filtragem)
    r = lp(rooster(), 3800)
    add(out, 0.35, r, 0.7)
    # passaros: varios, cada um com direcao (ganho) propria
    for base, times in [(3600, [0.2, 1.1, 2.2, 3.4, 5.0, 6.8, 9.5, 13, 21, 33, 47, 63]),
                        (4600, [0.7, 1.7, 2.6, 4.2, 5.8, 8.2, 11, 17, 28, 40, 58]),
                        (2800, [1.4, 3.0, 4.6, 7.4, 12, 25, 38, 52, 61])]:
        for tt in times:
            ph = bird_phrase(base)
            add(out, tt + rng.uniform(-0.15, 0.15), ph, 0.22 * float(np.interp(tt, [0, 4, 10, 30, 70], [1, .95, .5, .3, .35])))
    # sino de vaca: badaladas distantes (grupos irregulares), mais presentes na abertura
    for tt, f, v in [(0.6, 660, .6), (1.3, 620, .5), (2.05, 660, .55), (4.3, 640, .35), (5.1, 590, .3),
                     (8.5, 650, .25), (15.2, 620, .2), (23.8, 640, .15), (47.6, 630, .18), (66.0, 650, .10), (67.0, 600, .08)]:
        c = lp(cowbell(f, 1.6, v), 5000)
        add(out, tt, c, 0.35)
    # segundo galo ao fundo, bem distante, no final
    add(out, 64.0, lp(rooster(), 2200), 0.10)
    out *= np.minimum(1, np.interp(t, [0, 0.05], [0.0, 1.0]))
    return out


if __name__ == '__main__':
    os.makedirs(WORK, exist_ok=True)
    p = build_perc(); a = build_amb()
    sf.write(os.path.join(WORK, 'v3_percussao_raw.wav'), np.stack([p, p], 1).astype(np.float32) * 0.8, SR, subtype='FLOAT')
    sf.write(os.path.join(WORK, 'v3_ambiente_raw.wav'), np.stack([a, a], 1).astype(np.float32), SR, subtype='FLOAT')
    print('ok perc/amb', round(float(np.abs(p).max()), 2), round(float(np.abs(a).max()), 2))
