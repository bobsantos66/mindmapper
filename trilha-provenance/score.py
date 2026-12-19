"""Trilha Provenance: partitura em codigo (MIDI via mido) -> FluidSynth (FluidR3 GM) -> pedalboard.
D maior, 72 BPM, 4/4 (compasso = 3,333 s). 20 compassos = 66,7 s + cauda natural.
Locucao entra aos 3,0 s. Mapa de fala (transcrito do mp3, +3 s):
  3.0-17.4 shots1-4 | 18.5-25.5 shot5 | 26.6-36.8 shots7-9 | 37.9-43.4 shot10 | 44.4-51.8 shot11 | 52.5-59.3 shots12-13
"""
import os, subprocess, sys
import mido
import numpy as np

OUT = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(OUT, '_work')
os.makedirs(WORK, exist_ok=True)
SF2 = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
BPM, TPB = 72, 480
SPB = 60 / BPM            # segundos por tempo
TOTAL_S = 74.0            # render com cauda


def T(bar, beat=0.0):     # compasso (1-based) + tempo -> posicao em tempos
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


# ---- envelope de energia (segundos -> 0..1) ---------------------------------
ENERGY = [(0, .15), (3, .20), (6.67, .28), (16.67, .35), (18, .50), (19.5, .38), (20, .42), (30, .50),
          (33.33, .58), (40, .66), (43.33, .55), (44.4, .36), (46.67, .40), (50, .56), (52.4, .68),
          (53.33, .85), (56.5, 1.0), (60, .88), (63.33, .50), (65, .30), (66.67, .13), (68, .03), (70, 0), (74, 0)]
_es = np.array([e[0] for e in ENERGY]); _ev = np.array([e[1] for e in ENERGY])


def E(beat):
    return float(np.interp(sec(beat), _es, _ev))


def V(beat, lo, hi):
    return int(round(lo + (hi - lo) * E(beat)))


# ---- gravador de eventos -----------------------------------------------------
class Score:
    def __init__(self):
        self.ev = {}       # canal -> lista (tick, ordem, msg)
        self.prog = {}

    def _add(self, ch, beat, ordem, msg):
        self.ev.setdefault(ch, []).append((int(round(beat * TPB)), ordem, msg))

    def program(self, ch, p):
        self.prog[ch] = p

    def note(self, ch, beat, dur, pitch, vel):
        pitch = P(pitch)
        vel = max(1, min(127, int(vel)))
        self._add(ch, beat, 1, mido.Message('note_on', channel=ch, note=pitch, velocity=vel))
        self._add(ch, beat + max(dur, 0.05), 0, mido.Message('note_off', channel=ch, note=pitch, velocity=0))

    def cc(self, ch, beat, num, val):
        self._add(ch, beat, 0, mido.Message('control_change', channel=ch, control=num, value=max(0, min(127, int(val)))))

    def expr(self, ch, b0, b1, lo, hi, step=0.25):
        """CC11 seguindo a curva de energia entre b0 e b1."""
        b = b0
        while b <= b1 + 1e-6:
            self.cc(ch, b, 11, lo + (hi - lo) * E(b))
            b += step

    def write(self, path, channels):
        mid = mido.MidiFile(ticks_per_beat=TPB)
        tr0 = mido.MidiTrack()
        tr0.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(BPM)))
        mid.tracks.append(tr0)
        for ch in channels:
            tr = mido.MidiTrack()
            evs = sorted(self.ev.get(ch, []), key=lambda e: (e[0], e[1]))
            if ch in self.prog:
                tr.append(mido.Message('program_change', channel=ch, program=self.prog[ch], time=0))
            tr.append(mido.Message('control_change', channel=ch, control=7, value=100, time=0))
            last = 0
            for tick, _, msg in evs:
                tr.append(msg.copy(time=tick - last))
                last = tick
            # evento final para o render incluir a cauda
            end = int(TOTAL_S / SPB * TPB)
            tr.append(mido.Message('control_change', channel=ch, control=121, value=0, time=max(0, end - last)))
            mid.tracks.append(tr)
        mid.save(path)


S = Score()
CH = dict(piano=0, harp=1, strA=2, strB=3, bass=4, cello=5, horn=6, timp=7, flute=8, perc=9, rev=10, choir=11, trem=13)
for k, p in dict(piano=0, harp=46, strA=48, strB=49, bass=43, cello=42, horn=60, timp=47, flute=73, rev=119,
                 choir=52, trem=44).items():
    S.program(CH[k], p)

# ---- harmonia ------------------------------------------------------------------
LOOP = ['D', 'A', 'Bm', 'G']
CHORD = {1: 'D', 2: 'D', 19: 'D', 20: 'D'}
for b in range(3, 19):
    CHORD[b] = LOOP[(b - 3) % 4]
PADHI = {'D': ['a3', 'd4', 'f#4'], 'A': ['a3', 'c#4', 'e4'], 'Bm': ['b3', 'd4', 'f#4'], 'G': ['b3', 'd4', 'g4']}
PADLO = {'D': ['d3', 'a3'], 'A': ['e3', 'a3'], 'Bm': ['f#3', 'b3'], 'G': ['d3', 'g3']}
ROOT = {'D': 'd2', 'A': 'a1', 'Bm': 'b1', 'G': 'g1'}
ARP = {'D': ['d3', 'a3', 'd4', 'f#4', 'a4', 'f#4', 'd4', 'a3'], 'A': ['a2', 'e3', 'a3', 'c#4', 'e4', 'c#4', 'a3', 'e3'],
       'Bm': ['b2', 'f#3', 'b3', 'd4', 'f#4', 'd4', 'b3', 'f#3'], 'G': ['g2', 'd3', 'g3', 'b3', 'd4', 'b3', 'g3', 'd3']}
HARP4 = {'D': ['d4', 'a4', 'd5', 'f#5'], 'A': ['a3', 'e4', 'a4', 'c#5'], 'Bm': ['b3', 'f#4', 'b4', 'd5'],
         'G': ['g3', 'd4', 'g4', 'b4']}
# tema (eighths): (nota, duracao em colcheias) por compasso do loop D A Bm G
THEME = [[('a4', 3), ('b4', 1), ('d5', 4)], [('c#5', 3), ('b4', 1), ('a4', 4)],
         [('d5', 3), ('e5', 1), ('f#5', 4)], [('e5', 2), ('d5', 2), ('b4', 4)]]


def theme(ch, bar0, bars, shift, vlo, vhi, bar_idx0=0, legato=0.06):
    """Toca o tema em compassos [bar0, bar0+bars) a partir do compasso `bar_idx0` do tema."""
    for k in range(bars):
        t = T(bar0 + k)
        for n, e in THEME[(bar_idx0 + k) % 4]:
            S.note(ch, t, e * 0.5 + legato, P(n) + shift, V(t, vlo, vhi))
            t += e * 0.5


# ---- PIANO (ch0) ---------------------------------------------------------------
pn = CH['piano']
S.note(pn, T(1), 4, 'd3', 40); S.note(pn, T(1, 1), 3, 'a3', 36); S.note(pn, T(1, 2.0), 2, 'f#4', 38); S.note(pn, T(1, 3.2), 1.6, 'a4', 34)
for b in range(2, 14):
    c = CHORD[b]
    dense = not (7 <= b <= 10)          # loop 2: cello leva o tema, piano mais ralo
    for i, n in enumerate(ARP[c]):
        if not dense and i % 2:
            continue
        t = T(b, i * 0.5)
        S.note(pn, t, 0.9 if dense else 1.4, n, V(t, 30, 62) + (7 if i == 0 else 0))
# vale ("espaco e silencio"): so o piano com o fim do tema
S.note(pn, T(14), 4, 'g2', 40); S.note(pn, T(14), 4, 'd3', 34)
t = T(14, 0.5)
for n, e in [('e5', 2), ('d5', 2), ('b4', 4)]:
    S.note(pn, t, e * 0.5 + 0.2, n, 44); t += e * 0.5
# subida
for b in (15, 16):
    c = CHORD[b]
    for beat in range(4):
        t = T(b, beat)
        for n in [ARP[c][0]] + PADHI[c]:
            S.note(pn, t, 0.95, n, V(t, 22, 60) - (0 if n == ARP[c][0] else 10))
for b in (17, 18):
    c = CHORD[b]
    for beat in (0, 2):
        t = T(b, beat)
        S.note(pn, t, 1.9, ARP[c][0], V(t, 40, 80)); S.note(pn, t, 1.9, P(ARP[c][0]) - 12, V(t, 36, 70))
        for n in PADHI[c]:
            S.note(pn, t, 1.9, n, V(t, 30, 66))
# final
for n, v in [('d2', 62), ('d3', 58), ('a3', 54), ('d4', 54), ('f#4', 52), ('a4', 52)]:
    S.note(pn, T(19), 8, n, v)
t = T(20)
S.note(pn, t, 4, 'd3', 34)
for n, e in [('a4', 3), ('b4', 1), ('d5', 4)]:
    S.note(pn, t, e * 0.5 + 0.1, n, 46); t += e * 0.5
S.note(pn, T(20, 2), 2.6, 'f#5', 28)
for b in range(1, 19):
    S.cc(pn, T(b, 0.02), 64, 127); S.cc(pn, T(b + 1, -0.12), 64, 0)
S.cc(pn, T(19, 0.02), 64, 127); S.cc(pn, T(21), 64, 0)

# ---- HARPA (ch1) ---------------------------------------------------------------
hp = CH['harp']
for i, n in enumerate(['d4', 'a4', 'd5', 'f#5', 'a5']):
    S.note(hp, T(1, 2.0 + i * 0.22), 2.5, n, 48 - i * 2)
for b in range(3, 7):
    for i, n in enumerate(HARP4[CHORD[b]]):
        t = T(b, i + 0.5); S.note(hp, t, 2.2, n, V(t, 36, 58))
for b in range(7, 9):
    for i, n in enumerate(HARP4[CHORD[b]]):
        t = T(b, i + 0.5); S.note(hp, t, 2.2, n, V(t, 36, 58))
for b in range(9, 12):                    # brincadeira da crianca / cavalo: arpejos em colcheias
    c = HARP4[CHORD[b]]
    pat = [c[0], c[1], c[2], c[3], c[2], c[1], c[2], c[3]]
    for i, n in enumerate(pat):
        t = T(b, i * 0.5); S.note(hp, t, 1.1, n, V(t, 34, 56) + (6 if i % 4 == 0 else 0))
for b in (12, 13):
    for i, n in enumerate(HARP4[CHORD[b]]):
        t = T(b, i + 0.5); S.note(hp, t, 2.2, n, V(t, 36, 56))
for b in (15, 16, 17, 18):
    c = HARP4[CHORD[b]]
    up = [P(n) for n in c] + [P(n) + 12 for n in c]
    for i, n in enumerate(up):
        t = T(b, i * 0.5); S.note(hp, t, 1.2, n, V(t, 34, 66))
for i, n in enumerate(['d3', 'a3', 'd4', 'f#4', 'a4', 'd5', 'f#5']):
    S.note(hp, T(19, i * 0.16), 5, n, 70 - i * 2)
S.note(hp, T(20, 2), 5, 'd5', 38)

# ---- FLAUTA (ch8): eco do tema, uma oitava acima, so nos compassos 9-10 ----------
fl = CH['flute']
theme(fl, 9, 2, 12, 36, 56, bar_idx0=0, legato=0.0)
S.expr(fl, T(9), T(11), 52, 80)

# ---- CORDAS -----------------------------------------------------------------------
A, B, BS, VC, TR = CH['strA'], CH['strB'], CH['bass'], CH['cello'], CH['trem']


def pad(ch, bars, voicing, vlo, vhi):
    for b in bars:
        for n in voicing[CHORD[b]]:
            S.note(ch, T(b), 4.12, n, V(T(b), vlo, vhi))


pad(A, [5, 6, 7, 8, 9, 10], PADHI, 40, 70)          # cama aguda (violinos/violas)
pad(B, range(5, 19), PADLO, 36, 74)                  # cama grave (violas/celos)
pad(B, range(5, 19), {k: [x] for k, x in {'D': 'a3', 'A': 'c#4', 'Bm': 'd4', 'G': 'b3'}.items()}, 30, 60)
pad(A, [14], PADHI, 36, 48)                          # vale: cama bem baixa
for b in (19, 20):
    for n in ['d3', 'a3', 'd4', 'f#4', 'e4']:        # D add9
        S.note(B, T(b), 4.2 if b == 19 else 5.6, n, 66 if b == 19 else 54)
    for n in ['a3', 'd4', 'f#4', 'a4']:
        S.note(A, T(b), 4.2 if b == 19 else 5.6, n, 66 if b == 19 else 54)
for b in range(5, 19):
    S.note(BS, T(b), 4.15, ROOT[CHORD[b]], V(T(b), 40, 84))
S.note(BS, T(19), 9.6, 'd2', 80)
S.expr(A, T(5), T(22), 36, 112); S.expr(B, T(5), T(22), 36, 114); S.expr(BS, T(5), T(22), 40, 110)

# violoncelo solo carrega o tema no loop 2 (compassos 7-10), uma oitava abaixo; depois dobra baixo
theme(VC, 7, 4, -12, 52, 88, legato=0.12)
theme(VC, 11, 3, -12, 48, 86, legato=0.12)
theme(VC, 15, 1, -12, 36, 66, bar_idx0=0, legato=0.12)
theme(VC, 16, 3, -12, 52, 100, bar_idx0=1, legato=0.12)
S.expr(VC, T(7), T(19), 58, 120)

# violinos: tema nos loops 3 e 4 (compassos 11-13, 15-16), oitava acima no pico (17-18)
theme(A, 11, 3, 0, 44, 84, legato=0.1)
theme(A, 15, 1, 0, 36, 66, bar_idx0=0, legato=0.1)
theme(A, 16, 1, 0, 56, 100, bar_idx0=1, legato=0.1)
theme(A, 17, 2, 12, 66, 104, bar_idx0=2, legato=0.1)
# tremolo no crescendo
for b in (16, 17, 18):
    for n in PADHI[CHORD[b]]:
        S.note(TR, T(b), 4.12, n, V(T(b), 22, 80))
S.expr(TR, T(16), T(19), 40, 118)

# ---- METAIS, TIMPANOS, CORO ----------------------------------------------------------
HN, TP, CHR = CH['horn'], CH['timp'], CH['choir']
HORN = {'D': ['a3', 'd4'], 'A': ['a3', 'e4'], 'Bm': ['b3', 'f#4'], 'G': ['b3', 'g4']}
for b in (12, 13):
    for n in HORN[CHORD[b]]:
        S.note(HN, T(b), 4.15, n, V(T(b), 34, 62))
for b in (16,):
    for n in HORN[CHORD[b]]:
        S.note(HN, T(b), 4.15, n, V(T(b), 26, 56))
theme(HN, 17, 2, -12, 76, 100, bar_idx0=2, legato=0.1)   # tema nos trompas (d4 e4 f#4 | e4 d4 b3)
for b in (17, 18):
    S.note(HN, T(b), 4.15, {'Bm': 'f#3', 'G': 'd3'}[CHORD[b]], V(T(b), 50, 84))
for n in ['a3', 'd4', 'f#4']:
    S.note(HN, T(19), 6.0, n, 82)
    S.note(HN, T(20), 5.4, n, 50)
S.expr(HN, T(12), T(22), 50, 122)


def roll(beat, dur, pitch, v0, v1, step=0.25):
    n = int(dur / step)
    for i in range(n):
        S.note(TP, beat + i * step, step * 1.4, pitch, v0 + (v1 - v0) * i / max(1, n - 1))


roll(T(15, 2), 2, 'd3', 28, 52)
roll(T(16, 0), 4, 'a2', 44, 92)
S.note(TP, T(17), 2, 'b2', 100); S.note(TP, T(17, 2), 2, 'f#2', 82)
S.note(TP, T(18), 2, 'g2', 98); S.note(TP, T(18, 2), 2, 'd3', 84)
S.note(TP, T(19), 3, 'd3', 100)
roll(T(19, 1), 3, 'd3', 54, 20)
S.cc(TP, T(12), 11, 110)

CHOIR = {'Bm': ['b3', 'd4', 'f#4'], 'G': ['b3', 'd4', 'g4'], 'A': ['a3', 'c#4', 'e4'], 'D': ['a3', 'd4', 'f#4', 'a4']}
for b in (16, 17, 18, 19):
    c = CHORD[b]
    for n in CHOIR[c]:
        S.note(CHR, T(b), 4.2, n, V(T(b), 34, 70))
for n in CHOIR['D']:
    S.note(CHR, T(20), 5.2, n, 44)
S.expr(CHR, T(16), T(22), 36, 112)

# riser (reverse cymbal) e prato final
RV, PC = CH['rev'], CH['perc']
S.note(RV, T(16, 2.1), 4.0, 'c4', 62)   # o riser atinge o pico ~1,2 s depois (medido): chega ao pico logo antes do compasso 17
S.note(PC, T(19), 1, 49, 64)            # crash suave no acorde final (depois da locucao)
S.cc(RV, 0, 11, 127)

GROUPS = {'keys': [CH['piano'], CH['harp'], CH['flute']],
          'strings': [A, B, BS, VC, TR],
          'brass_perc': [HN, TP, PC, RV],
          'choir': [CHR]}

if __name__ == '__main__':
    for g, chs in GROUPS.items():
        mid = os.path.join(WORK, f'{g}.mid')
        S.write(mid, chs)
        wav = os.path.join(WORK, f'{g}_raw.wav')
        subprocess.run(['fluidsynth', '-ni', '-g', '0.7', '-r', '48000', '-R', '0', '-C', '0', '-F', wav, SF2, mid],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print('ok', g, wav)
