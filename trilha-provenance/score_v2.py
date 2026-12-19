"""Trilha Provenance v2: orquestra + Nordeste (sanfona, viola caipira, violao, zabumba/triangulo, pifano).
Sem harpa e sem coro. Ré mixolídio (D C G D; cadência G-A-D no fim). 72 BPM, 4/4, compasso = 3,333 s.
Locução aos 3,0 s. Fala (transcrita, +3 s): 3.0-17.4 | 18.5-25.5 | 26.6-36.8 | 37.9-43.4 | 44.4-51.8 | 52.5-59.3
"""
import os, subprocess
import mido
import numpy as np

OUT = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(OUT, '_work')
os.makedirs(WORK, exist_ok=True)
SF2 = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
BPM, TPB = 72, 480
SPB = 60 / BPM
TOTAL_S = 74.0


def T(bar, beat=0.0):
    return (bar - 1) * 4 + beat


def sec(beat):
    return beat * SPB


NOTE = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}


def P(n):
    if isinstance(n, int):
        return n
    acc, i = 0, 1
    while n[i] in '#b':
        acc += 1 if n[i] == '#' else -1
        i += 1
    return 12 * (int(n[i:]) + 1) + NOTE[n[0].lower()] + acc


ENERGY = [(0, .15), (3, .20), (6.67, .28), (16.67, .35), (18, .50), (19.5, .38), (20, .42), (30, .50),
          (33.33, .58), (40, .66), (43.33, .55), (44.4, .36), (46.67, .40), (50, .56), (52.4, .68),
          (53.33, .85), (56.5, 1.0), (60, .88), (63.33, .50), (65, .30), (66.67, .13), (68, .03), (70, 0), (74, 0)]
_es = np.array([e[0] for e in ENERGY]); _ev = np.array([e[1] for e in ENERGY])


def E(beat):
    return float(np.interp(sec(beat), _es, _ev))


def V(beat, lo, hi):
    return int(round(lo + (hi - lo) * E(beat)))


PROG = dict(piano=0, accordion=21, flute=73, viola=25, violao=24, strA=48, strB=49, bass=43, cello=42, trem=44,
            pizz=45, horn=60, trombone=57, tuba=58, timp=47, rev=119)
GROUPS = {'keys': [('piano', 0), ('accordion', 1), ('flute', 2)],
          'violoes': [('viola', 0), ('violao', 1)],
          'strings': [('strA', 0), ('strB', 1), ('bass', 2), ('cello', 3), ('trem', 4), ('pizz', 5)],
          'metais': [('horn', 0), ('trombone', 1), ('tuba', 2), ('timp', 3)],
          'percussao': [('perc', 9), ('rev', 10)]}


class Score:
    def __init__(self):
        self.ev = {}

    def _add(self, name, beat, ordem, msg):
        self.ev.setdefault(name, []).append((int(round(beat * TPB)), ordem, msg))

    def note(self, name, beat, dur, pitch, vel):
        pitch = P(pitch)
        vel = max(1, min(127, int(vel)))
        self._add(name, beat, 1, mido.Message('note_on', channel=0, note=pitch, velocity=vel))
        self._add(name, beat + max(dur, 0.05), 0, mido.Message('note_off', channel=0, note=pitch, velocity=0))

    def cc(self, name, beat, num, val):
        self._add(name, beat, 0, mido.Message('control_change', channel=0, control=num, value=max(0, min(127, int(val)))))

    def expr(self, name, b0, b1, lo, hi, step=0.25):
        b = b0
        while b <= b1 + 1e-6:
            self.cc(name, b, 11, lo + (hi - lo) * E(b))
            b += step

    def write(self, path, mapping):
        mid = mido.MidiFile(ticks_per_beat=TPB)
        tr0 = mido.MidiTrack()
        tr0.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(BPM)))
        mid.tracks.append(tr0)
        for name, ch in mapping:
            tr = mido.MidiTrack()
            if ch != 9 and name in PROG:
                tr.append(mido.Message('program_change', channel=ch, program=PROG[name], time=0))
            tr.append(mido.Message('control_change', channel=ch, control=7, value=100, time=0))
            last = 0
            for tick, _, msg in sorted(self.ev.get(name, []), key=lambda e: (e[0], e[1])):
                tr.append(msg.copy(channel=ch, time=tick - last))
                last = tick
            end = int(TOTAL_S / SPB * TPB)
            tr.append(mido.Message('control_change', channel=ch, control=121, value=0, time=max(0, end - last)))
            mid.tracks.append(tr)
        mid.save(path)


S = Score()

# ---- harmonia: D C G D (x3) | D C G A | D | D -------------------------------------
CHORD = {1: 'D', 2: 'D', 19: 'D', 20: 'D'}
for _b in range(3, 19):
    CHORD[_b] = ['D', 'C', 'G', 'D'][(_b - 3) % 4]
CHORD[18] = 'A'
PADHI = {'D': ['a3', 'd4', 'f#4'], 'C': ['g3', 'c4', 'e4'], 'G': ['g3', 'b3', 'd4'], 'A': ['a3', 'c#4', 'e4']}
PADLO = {'D': ['d3', 'a3'], 'C': ['c3', 'g3'], 'G': ['d3', 'g3'], 'A': ['e3', 'a3']}
PADTOP = {'D': 'a3', 'C': 'e4', 'G': 'b3', 'A': 'c#4'}
ROOT = {'D': 'd2', 'C': 'c2', 'G': 'g1', 'A': 'a1'}
ARP = {'D': ['d3', 'a3', 'd4', 'f#4', 'a4', 'f#4', 'd4', 'a3'], 'C': ['c3', 'g3', 'c4', 'e4', 'g4', 'e4', 'c4', 'g3'],
       'G': ['g2', 'd3', 'g3', 'b3', 'd4', 'b3', 'g3', 'd3'], 'A': ['a2', 'e3', 'a3', 'c#4', 'e4', 'c#4', 'a3', 'e3']}
VIOLA4 = {'D': ['d4', 'a4', 'd5', 'f#5'], 'C': ['c4', 'g4', 'c5', 'e5'], 'G': ['g3', 'd4', 'g4', 'b4'],
          'A': ['a3', 'e4', 'a4', 'c#5']}
PZ = {'D': ('d3', 'a3', 'd4', 'f#4'), 'C': ('c3', 'g3', 'c4', 'e4'), 'G': ('g2', 'd3', 'g3', 'b3'),
      'A': ('a2', 'e3', 'a3', 'c#4')}
BASS_GT = {'D': ('d3', 'a2'), 'C': ('c3', 'g2'), 'G': ('g2', 'd3'), 'A': ('a2', 'e3')}   # raiz e quinta do violao
CHORD_GT = {'D': ['d3', 'a3', 'd4', 'f#4'], 'C': ['c3', 'g3', 'c4', 'e4'], 'G': ['g2', 'd3', 'g3', 'b3'],
            'A': ['a2', 'e3', 'a3', 'c#4']}

# ---- tema (colcheias) ----------------------------------------------------------------
LD1 = [('a4', 3), ('b4', 1), ('d5', 4)]
LC = [('c5', 3), ('b4', 1), ('g4', 4)]
LG = [('d5', 3), ('e5', 1), ('g5', 4)]
LD2 = [('e5', 2), ('d5', 2), ('a4', 4)]
LA = [('e5', 3), ('d5', 1), ('c#5', 4)]
LOOP_LINES = [LD1, LC, LG, LD2]
PCS_D = [0, 2, 4, 6, 7, 9, 11]       # ré mixolídio
PCS_A = [1, 2, 4, 6, 7, 9, 11]       # sobre o A: dó sustenido


def third_below(m, pcs):
    n, steps = m, 0
    while steps < 2:
        n -= 1
        if n % 12 in pcs:
            steps += 1
    return n


def play(name, bar, line, shift, vlo, vhi, legato=0.08, third=False, pcs=PCS_D, v3=0.78):
    t = T(bar)
    for n, e in line:
        m = P(n) + shift
        v = V(t, vlo, vhi)
        S.note(name, t, e * 0.5 + legato, m, v)
        if third:
            S.note(name, t, e * 0.5 + legato, third_below(m, pcs), int(v * v3))
        t += e * 0.5


def loop_theme(name, bars, shift, vlo, vhi, **kw):
    for b in bars:
        line = LA if b == 18 else LOOP_LINES[(b - 3) % 4]
        play(name, b, line, shift, vlo, vhi, pcs=PCS_A if b == 18 else PCS_D, **kw)


# ---- PIANO -------------------------------------------------------------------------
S.note('piano', T(1), 4, 'd3', 40); S.note('piano', T(1, 1), 3, 'a3', 36)
S.note('piano', T(1, 2.0), 2, 'f#4', 38); S.note('piano', T(1, 3.2), 1.6, 'a4', 34)
for b in range(2, 9):
    c = CHORD[b]
    dense = b <= 6
    for i, n in enumerate(ARP[c]):
        if not dense and i % 2:
            continue
        t = T(b, i * 0.5)
        S.note('piano', t, 0.9 if dense else 1.4, n, V(t, 26, 50) + (6 if i == 0 else 0))
S.note('piano', T(14), 4, 'd2', 40); S.note('piano', T(14), 4, 'a2', 34)           # vale
t = T(14, 0.5)
for n, e in LD2:
    S.note('piano', t, e * 0.5 + 0.2, n, 44); t += e * 0.5
for b in (15, 16):
    c = CHORD[b]
    for beat in range(4):
        t = T(b, beat)
        S.note('piano', t, 0.95, ARP[c][0], V(t, 22, 56))
        for n in PADHI[c]:
            S.note('piano', t, 0.95, n, V(t, 18, 46))
for b in (17, 18):
    c = CHORD[b]
    for beat in (0, 2):
        t = T(b, beat)
        S.note('piano', t, 1.9, ARP[c][0], V(t, 40, 80)); S.note('piano', t, 1.9, P(ARP[c][0]) - 12, V(t, 36, 70))
        for n in PADHI[c]:
            S.note('piano', t, 1.9, n, V(t, 30, 64))
for n, v in [('d2', 62), ('d3', 58), ('a3', 54), ('d4', 54), ('f#4', 52), ('a4', 52)]:
    S.note('piano', T(19), 8, n, v)
t = T(20)
S.note('piano', t, 4, 'd3', 34)
for n, e in LD1:
    S.note('piano', t, e * 0.5 + 0.1, n, 46); t += e * 0.5
S.note('piano', T(20, 2), 2.6, 'f#5', 28)
for b in range(1, 19):
    S.cc('piano', T(b, 0.02), 64, 127); S.cc('piano', T(b + 1, -0.12), 64, 0)
S.cc('piano', T(19, 0.02), 64, 127); S.cc('piano', T(21), 64, 0)

# ---- SANFONA -------------------------------------------------------------------------
for b in range(3, 11):
    for n in PADHI[CHORD[b]]:
        S.note('accordion', T(b), 4.12, n, V(T(b), 28, 56))
loop_theme('accordion', range(11, 14), 0, 44, 80, legato=0.1)
S.note('accordion', T(14), 4.2, 'd4', 34); S.note('accordion', T(14), 4.2, 'a4', 30)     # vale: nota longa
for b in (15, 16):                                      # forro: acordes sincopados (fole)
    for cell in (0, 2):
        for off in (0.75, 1.5):
            t = T(b, cell + off)
            for n in PADHI[CHORD[b]]:
                S.note('accordion', t, 0.4, n, V(t, 34, 70))
loop_theme('accordion', (17, 18), 0, 62, 100, legato=0.1, third=True)
for n in ['d3', 'a3', 'd4', 'e4', 'f#4', 'a4']:
    S.note('accordion', T(19), 4.2, n, 66); S.note('accordion', T(20), 5.6, n, 48)
S.expr('accordion', T(3), T(22), 34, 118)

# ---- PIFANO (flauta) ---------------------------------------------------------------
loop_theme('flute', (9, 10), 12, 36, 56, legato=0.0)
for i, n in enumerate(['d6', 'c6', 'b5', 'a5', 'g5', 'f#5', 'e5', 'd5']):
    S.note('flute', T(13, 2.0 + i * 0.25), 0.3, n, 44 + (i == 0) * 6)
S.expr('flute', T(9), T(14), 52, 84)

# ---- VIOLA CAIPIRA -----------------------------------------------------------------
for i, n in enumerate(['d4', 'a4', 'd5', 'f#5', 'a5']):
    S.note('viola', T(1, 2.0 + i * 0.22), 2.5, n, 56 - i * 2)
for b in range(3, 9):
    for i, n in enumerate(VIOLA4[CHORD[b]]):
        t = T(b, i + 0.5); S.note('viola', t, 2.0, n, V(t, 36, 58))
loop_theme('viola', (9, 10), 0, 44, 74, legato=0.12, third=True)                       # tema em terças paralelas
for b in (11, 12, 13):                                                                    # ponteado em colcheias
    c = VIOLA4[CHORD[b]]
    pat = [c[0], c[1], c[2], c[3], c[2], c[1], c[2], c[3]]
    for i, n in enumerate(pat):
        t = T(b, i * 0.5); S.note('viola', t, 0.9, n, V(t, 34, 58) + (6 if i % 4 == 0 else 0))
for b in (15, 16, 17, 18):
    c = VIOLA4[CHORD[b]]
    up = [P(n) for n in c] + [P(n) + 12 for n in c]
    for i, n in enumerate(up):
        t = T(b, i * 0.5); S.note('viola', t, 1.0, n, V(t, 36, 70))
for i, n in enumerate(['d3', 'a3', 'd4', 'f#4', 'a4', 'd5']):
    S.note('viola', T(19, i * 0.16), 5, n, 70 - i * 2)
S.note('viola', T(20, 2), 5, 'd5', 36)

# ---- VIOLAO (nylon): baixo + acorde em células de 2 tempos -------------------------------
def gt_bars(bars, lo, hi):
    for b in bars:
        c = CHORD[b]
        for cell in (0, 2):
            t0 = T(b, cell)
            S.note('violao', t0, 0.75, BASS_GT[c][0], V(t0, lo + 12, hi + 14))
            S.note('violao', t0 + 1.0, 0.7, BASS_GT[c][1], V(t0, lo + 4, hi + 6))
            for off, vv in ((0.75, 0), (1.5, -6)):
                for k, n in enumerate(CHORD_GT[c][1:]):
                    S.note('violao', t0 + off + k * 0.03, 0.35, n, V(t0, lo, hi) + vv)


gt_bars(range(5, 14), 30, 54)
gt_bars(range(15, 19), 38, 70)
for i, n in enumerate(['d2', 'a2', 'd3', 'f#3', 'a3', 'd4']):
    S.note('violao', T(19, i * 0.2), 5, n, 72 - i * 2)

# ---- CORDAS -------------------------------------------------------------------------
def pad(name, bars, voicing, vlo, vhi):
    for b in bars:
        for n in voicing[CHORD[b]]:
            S.note(name, T(b), 4.12, n, V(T(b), vlo, vhi))


pad('strA', [5, 6, 7, 8, 9, 10], PADHI, 40, 70)
pad('strB', range(5, 19), PADLO, 36, 74)
pad('strB', range(5, 19), {k: [x] for k, x in PADTOP.items()}, 30, 60)
pad('strA', [14], PADHI, 36, 48)
for b in (19, 20):
    for n in ['d3', 'a3', 'd4', 'f#4', 'e4']:
        S.note('strB', T(b), 4.2 if b == 19 else 5.6, n, 66 if b == 19 else 54)
    for n in ['a3', 'd4', 'f#4', 'a4']:
        S.note('strA', T(b), 4.2 if b == 19 else 5.6, n, 66 if b == 19 else 54)
for b in range(5, 19):
    S.note('bass', T(b), 4.15, ROOT[CHORD[b]], V(T(b), 40, 84))
S.note('bass', T(19), 9.6, 'd2', 80)
S.expr('strA', T(5), T(22), 36, 112); S.expr('strB', T(5), T(22), 36, 114); S.expr('bass', T(5), T(22), 40, 110)

loop_theme('cello', range(7, 11), -12, 52, 88, legato=0.12)
loop_theme('cello', range(11, 14), -12, 48, 86, legato=0.12)
loop_theme('cello', range(15, 19), -12, 44, 100, legato=0.12)
S.expr('cello', T(7), T(19), 58, 120)
loop_theme('strA', range(11, 14), 0, 44, 84, legato=0.1)
play('strA', 15, LD1, 0, 36, 66, legato=0.1)
play('strA', 16, LC, 0, 56, 100, legato=0.1)
loop_theme('strA', (17, 18), 12, 66, 104, legato=0.1)
for b in (16, 17, 18):
    for n in PADHI[CHORD[b]]:
        S.note('trem', T(b), 4.12, n, V(T(b), 22, 80))
S.expr('trem', T(16), T(19), 40, 118)


def pizz_bars(bars, lo, hi):
    for b in bars:
        z = PZ[CHORD[b]]
        for cell in (0, 2):
            t0 = T(b, cell)
            for slot, k in ((0, 0), (3, 1), (4, 2), (6, 3)):
                t = t0 + slot * 0.25
                S.note('pizz', t, 0.3, z[k], V(t, lo, hi) - (6 if slot in (3, 6) else 0))


pizz_bars(range(9, 14), 34, 62)
pizz_bars(range(15, 19), 40, 78)

# ---- METAIS e TIMPANOS --------------------------------------------------------------
HORN = {'D': ['a3', 'd4'], 'C': ['g3', 'e4'], 'G': ['b3', 'g4'], 'A': ['a3', 'e4']}
for b in (12, 13):
    for n in HORN[CHORD[b]]:
        S.note('horn', T(b), 4.15, n, V(T(b), 34, 62))
for n in HORN['C']:
    S.note('horn', T(16), 4.15, n, V(T(16), 26, 56))
loop_theme('horn', (17, 18), -12, 76, 100, legato=0.1)
for b in (17, 18):
    S.note('horn', T(b), 4.15, {'G': 'd3', 'A': 'a2'}[CHORD[b]], V(T(b), 50, 84))
for n in ['a3', 'd4', 'f#4']:
    S.note('horn', T(19), 6.0, n, 82); S.note('horn', T(20), 5.4, n, 50)
S.expr('horn', T(12), T(22), 50, 122)
for b in (16, 17, 18, 19):                        # peso: trombone e tuba
    for n in PADLO[CHORD[b]]:
        S.note('trombone', T(b), 4.15, n, V(T(b), 30, 72))
for b in (17, 18, 19):
    S.note('tuba', T(b), 4.15 if b < 19 else 6.0, ROOT[CHORD[b]], V(T(b), 52, 86))
S.expr('trombone', T(16), T(22), 44, 118); S.expr('tuba', T(17), T(22), 50, 118)


def roll(beat, dur, pitch, v0, v1, step=0.25):
    n = int(dur / step)
    for i in range(n):
        S.note('timp', beat + i * step, step * 1.4, pitch, v0 + (v1 - v0) * i / max(1, n - 1))


roll(T(15, 2), 2, 'd3', 28, 52)
roll(T(16, 0), 4, 'd3', 44, 92)
S.note('timp', T(17), 2, 'g2', 100); S.note('timp', T(17, 2), 2, 'd3', 82)
S.note('timp', T(18), 2, 'a2', 98); S.note('timp', T(18, 2), 2, 'e3', 84)
S.note('timp', T(19), 3, 'd3', 100)
roll(T(19, 1), 3, 'd3', 54, 20)

# ---- PERCUSSAO NORDESTINA (zabumba, triangulo, ganza, pandeiro) -----------------------
KICK, STICK, TRI_M, TRI_O, CABASA, TAMB, CRASH = 36, 37, 80, 81, 69, 54, 49


def perc_bars(bars, lo, hi, extras=False):
    for b in bars:
        for cell in (0, 2):
            t0 = T(b, cell)
            v = V(t0, lo, hi)
            S.note('perc', t0, 0.2, KICK, v)
            S.note('perc', t0 + 0.75, 0.2, STICK, v * 0.7)
            S.note('perc', t0 + 1.0, 0.2, KICK, v * 0.75)
            S.note('perc', t0 + 1.75, 0.2, STICK, v * 0.5)
            for slot in (0, 2, 4, 6):
                S.note('perc', t0 + slot * 0.25, 0.2, TRI_M, v * 0.55)
            for slot in (3, 7):
                S.note('perc', t0 + slot * 0.25, 0.3, TRI_O, v * 0.7)
            if extras:
                for slot in (1, 3, 5, 7):
                    S.note('perc', t0 + slot * 0.25, 0.15, CABASA, v * 0.45)
            if extras == 'tamb':
                for slot in (2, 6):
                    S.note('perc', t0 + slot * 0.25, 0.2, TAMB, v * 0.6)


def tri_only(bars, lo, hi):
    for b in bars:
        for cell in (0, 2):
            t0 = T(b, cell)
            v = V(t0, lo, hi)
            for slot in (0, 2, 4, 6):
                S.note('perc', t0 + slot * 0.25, 0.2, TRI_M, v * 0.6)
            S.note('perc', t0 + 0.75, 0.3, TRI_O, v * 0.7)


tri_only((5, 6), 26, 50)
perc_bars(range(7, 9), 34, 64)
perc_bars(range(9, 14), 36, 68, extras=True)
perc_bars(range(15, 19), 44, 90, extras='tamb')
S.note('perc', T(19), 1, CRASH, 64); S.note('perc', T(19), 0.3, KICK, 96)
S.note('rev', T(16, 2.1), 4.0, 'c4', 62)

if __name__ == '__main__':
    for g, mapping in GROUPS.items():
        mid = os.path.join(WORK, f'v2_{g}.mid')
        S.write(mid, mapping)
        wav = os.path.join(WORK, f'v2_{g}_raw.wav')
        subprocess.run(['fluidsynth', '-ni', '-g', '0.7', '-r', '48000', '-R', '0', '-C', '0', '-F', wav, SF2, mid],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print('ok', g)
