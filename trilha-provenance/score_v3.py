"""Trilha Provenance v3: sanfona solista + zabumba/triangulo (sintetizados em synth_v3.py) + arranjo de orquestra.
Xote a 80 BPM (4/4; compasso = 3,0 s; compasso n comeca em (n-1)*3 s). Re mixolidio. Sem harpa, sem viola, sem coro.
Locucao aos 3,0 s (compasso 2). Fala (+3 s): 3.0-17.4 | 18.5-25.5 | 26.6-36.8 | 37.9-43.4 | 44.4-51.8 | 52.5-59.3
Acorde final em 60,0 s (compasso 21), apos a fala (~59,6 s).
"""
import os, subprocess
import mido
import numpy as np

OUT = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(OUT, '_work')
os.makedirs(WORK, exist_ok=True)
SF2 = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
BPM, TPB = 80, 480
SPB = 60 / BPM
TOTAL_S = 76.0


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


ENERGY = [(0, .12), (2, .18), (3, .22), (6, .30), (18, .38), (19.5, .35), (27, .48), (36, .60), (42, .50),
          (43.4, .30), (48, .36), (51, .55), (53.5, .72), (54, .85), (57, 1.0), (60, .85), (63, .45), (65, .25),
          (67, .12), (69, .04), (72, 0), (76, 0)]
_es = np.array([e[0] for e in ENERGY]); _ev = np.array([e[1] for e in ENERGY])


def E(beat):
    return float(np.interp(sec(beat), _es, _ev))


def V(beat, lo, hi):
    return int(round(lo + (hi - lo) * E(beat)))


PROG = dict(sf1=21, sf2=23, sfLH=21, piano=0, flute=73, strA=48, strB=49, bass=43, cello=42, trem=44, pizz=45,
            horn=60, trombone=57, tuba=58, timp=47)
BEND = dict(sf1=-287, sf2=287)          # +-7 cents: afinacao "musette" (duas palhetas levemente desafinadas)
GROUPS = {'sanfona': [('sf1', 0), ('sf2', 1), ('sfLH', 2)],
          'keys': [('piano', 0), ('flute', 1)],
          'cordas': [('strA', 0), ('strB', 1), ('bass', 2), ('cello', 3), ('trem', 4), ('pizz', 5)],
          'metais': [('horn', 0), ('trombone', 1), ('tuba', 2), ('timp', 3)]}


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
            if name in PROG:
                tr.append(mido.Message('program_change', channel=ch, program=PROG[name], time=0))
            if name in BEND:
                tr.append(mido.Message('pitchwheel', channel=ch, pitch=BEND[name], time=0))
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

# ---- harmonia (compasso -> acorde) ---------------------------------------------------
CHORD = {1: 'D', 2: 'D', 3: 'C', 4: 'G', 5: 'D', 6: 'D', 7: 'C', 8: 'G', 9: 'D', 10: 'D', 11: 'C', 12: 'G', 13: 'D',
         14: 'G', 15: 'D', 16: 'D', 17: 'C', 18: 'D', 19: 'G', 20: 'A', 21: 'D', 22: 'D'}
PADHI = {'D': ['a3', 'd4', 'f#4'], 'C': ['g3', 'c4', 'e4'], 'G': ['g3', 'b3', 'd4'], 'A': ['a3', 'c#4', 'e4']}
PADLO = {'D': ['d3', 'a3'], 'C': ['c3', 'g3'], 'G': ['d3', 'g3'], 'A': ['e3', 'a3']}
PADTOP = {'D': 'a3', 'C': 'e4', 'G': 'b3', 'A': 'c#4'}
ROOT = {'D': 'd2', 'C': 'c2', 'G': 'g1', 'A': 'a1'}
ARP = {'D': ['d3', 'a3', 'd4', 'f#4', 'a4', 'f#4', 'd4', 'a3'], 'C': ['c3', 'g3', 'c4', 'e4', 'g4', 'e4', 'c4', 'g3'],
       'G': ['g2', 'd3', 'g3', 'b3', 'd4', 'b3', 'g3', 'd3'], 'A': ['a2', 'e3', 'a3', 'c#4', 'e4', 'c#4', 'a3', 'e3']}
PZ = {'D': ('d3', 'a3', 'd4', 'f#4'), 'C': ('c3', 'g3', 'c4', 'e4'), 'G': ('g2', 'd3', 'g3', 'b3'),
      'A': ('a2', 'e3', 'a3', 'c#4')}
LH_BASS = {'D': ('d2', 'a2'), 'C': ('c2', 'g2'), 'G': ('g1', 'd2'), 'A': ('a1', 'e2')}
LH_CHORD = {'D': ['a2', 'd3', 'f#3'], 'C': ['g2', 'c3', 'e3'], 'G': ['g2', 'b2', 'd3'], 'A': ['a2', 'c#3', 'e3']}

# ---- tema (colcheias) ----------------------------------------------------------------
LD1 = [('a4', 3), ('b4', 1), ('d5', 4)]
LC = [('c5', 3), ('b4', 1), ('g4', 4)]
LG = [('d5', 3), ('e5', 1), ('g5', 4)]
LD2 = [('e5', 2), ('d5', 2), ('a4', 4)]
LA = [('e5', 3), ('d5', 1), ('c#5', 4)]
THEME_BY_BAR = {2: LD1, 3: LC, 4: LG, 5: LD2, 6: LD1, 7: LC, 8: LG, 9: LD2, 10: LD1, 11: LC, 12: LG, 13: LD2,
                14: LG, 19: LG, 20: LA}
PCS_D = [0, 2, 4, 6, 7, 9, 11]
PCS_A = [1, 2, 4, 6, 7, 9, 11]


def third_below(m, pcs):
    n, steps = m, 0
    while steps < 2:
        n -= 1
        if n % 12 in pcs:
            steps += 1
    return n


def theme(name, bars, shift, vlo, vhi, legato=0.1, third=False, orn=False, v3=0.78, layers=None):
    for b in bars:
        pcs = PCS_A if b == 20 else PCS_D
        t = T(b)
        for k, (n, e) in enumerate(THEME_BY_BAR[b]):
            m = P(n) + shift
            v = V(t, vlo, vhi)
            if orn and k == 0:                                  # apojatura (nota de graca) como a sanfona faz
                _emit(name, t - 0.14, 0.14, m - 2, int(v * 0.8), layers)
            _emit(name, t, e * 0.5 + legato, m, v, layers)
            if third:
                _emit(name, t, e * 0.5 + legato, third_below(m, pcs), int(v * v3), layers)
            t += e * 0.5


def _emit(name, t, dur, m, v, layers):
    if name == 'sf':
        S.note('sf1', t, dur, m, v); S.note('sf2', t, dur, m, v * 0.8)
    else:
        S.note(name, t, dur, m, v)


def sf(t, dur, pitch, vel):
    _emit('sf', t, dur, P(pitch), vel, None)


def run(t, pitches, step, vel, last_dur=1.0):
    for i, n in enumerate(pitches):
        last = i == len(pitches) - 1
        sf(t + i * step, last_dur if last else step * 1.1, n, vel + (6 if last else 0))


# ---- SANFONA (mao direita = solista) ------------------------------------------------------
sf(T(1, 2.67), 1.9, 'd4', 34); sf(T(1, 2.67), 1.9, 'a4', 34); sf(T(1, 2.75), 1.9, 'd5', 38)   # entra aos ~2,0 s
theme('sf', range(2, 6), 0, 40, 70, orn=True)
theme('sf', range(6, 10), 0, 50, 88, orn=True)
run(T(6, 3.2), ['d5', 'e5', 'f#5', 'g5', 'a5'], 0.2, V(T(6, 3.2), 44, 76), 0.8)                # respostas nas pausas da fala
run(T(9, 2.0), ['a5', 'g5', 'f#5', 'e5', 'd5'], 0.2, V(T(9, 2.0), 44, 76), 0.8)
RIFF = {'D': ['f#4', 'a4'], 'C': ['e4', 'g4'], 'G': ['b3', 'd4'], 'A': ['c#4', 'e4']}               # forro: terças em ritmo de xote
for b in (10, 11, 12):
    for cell in (0, 2):
        for off in (0.0, 0.75, 1.0, 1.5):
            t = T(b, cell + off)
            for n in RIFF[CHORD[b]]:
                sf(t, 0.4, P(n) + 12, V(t, 40, 78) - (6 if off in (0.75, 1.5) else 0))
run(T(13, 1.07), ['d5', 'e5', 'f#5', 'g5', 'a5', 'g5', 'a5'], 0.17, 62, 1.0)
theme('sf', (13, 14), 0, 56, 92, third=True)
run(T(15, 1.87), ['a5', 'g5', 'e5', 'd5'], 0.3, 44, 1.6)
for n, d, t in [('d5', 3.4, T(15, 2.6)), ('a4', 1.6, T(15, 2.6))]:      # vale: notas longas, so a sanfona
    sf(t, d, n, 34)
sf(T(16, 0), 1.6, 'e5', 36); sf(T(16, 1.6), 1.2, 'd5', 34); sf(T(16, 2.8), 2.6, 'a4', 32)
for b in (17, 18):                                                                           # subida: acordes sincopados
    for cell in (0, 2):
        for off in (0.0, 0.75, 1.0, 1.5):
            t = T(b, cell + off)
            for n in PADHI[CHORD[b]]:
                sf(t, 0.4, P(n) + 12 if b == 18 else n, V(t, 40, 86) - (6 if off in (0.75, 1.5) else 0))
run(T(18, 1.07), ['d5', 'e5', 'f#5', 'g5', 'a5', 'b5', 'd6'], 0.15, 70, 0.5)
theme('sf', (19, 20), 0, 72, 112, third=True)
theme('sf', (19, 20), 12, 50, 78)                                                           # oitava acima no pico
for n in ['d3', 'a3', 'd4', 'e4', 'f#4', 'a4']:
    sf(T(21), 4.2, n, 68); sf(T(22), 5.4, n, 46)
t = T(22)
for n, e in LD1:
    sf(t, e * 0.5 + 0.1, n, 48); t += e * 0.5
for name in ('sf1', 'sf2'):                      # expressao: sobe com a energia, mas cede espaco a orquestra no climax
    b = T(1, 2.6)
    while b <= T(23):
        e = E(b)
        S.cc(name, b, 11, 40 + 80 * e if e <= 0.6 else 88 - (e - 0.6) / 0.4 * 28)
        b += 0.25

# ---- SANFONA mao esquerda (baixo + acorde, "um-pa") ----------------------------------------------
for b in list(range(3, 15)) + [17, 18, 19, 20]:
    c = CHORD[b]
    for beat in range(4):
        t = T(b, beat)
        if beat in (0, 2):
            S.note('sfLH', t, 0.85, LH_BASS[c][0 if beat == 0 else 1], V(t, 34, 70))
        else:
            for n in LH_CHORD[c]:
                S.note('sfLH', t, 0.55, n, V(t, 26, 56))
S.expr('sfLH', T(3), T(21), 44, 110)

# ---- PIANO e PIFANO -----------------------------------------------------------------------
for b in (15, 16):
    c = CHORD[b]
    for i, n in enumerate(ARP[c]):
        if i % 2:
            continue
        t = T(b, i * 0.5); S.note('piano', t, 1.4, n, V(t, 22, 40) + (4 if i == 0 else 0))
for b in (19, 20):
    c = CHORD[b]
    for beat in (0, 2):
        t = T(b, beat)
        S.note('piano', t, 1.9, ARP[c][0], V(t, 40, 80)); S.note('piano', t, 1.9, P(ARP[c][0]) - 12, V(t, 36, 70))
        for n in PADHI[c]:
            S.note('piano', t, 1.9, n, V(t, 30, 64))
for n, v in [('d2', 62), ('d3', 58), ('a3', 54), ('d4', 54), ('f#4', 52), ('a4', 52)]:
    S.note('piano', T(21), 8, n, v)
t = T(22)
S.note('piano', t, 4, 'd3', 32)
for n, e in LD1:
    S.note('piano', t, e * 0.5 + 0.1, n, 40); t += e * 0.5
for b in (15, 16, 19, 20, 21):
    S.cc('piano', T(b, 0.02), 64, 127); S.cc('piano', T(b + 1, -0.12), 64, 0)
S.cc('piano', T(21, 0.02), 64, 127); S.cc('piano', T(23), 64, 0)
theme('flute', (10, 11), 12, 36, 56, legato=0.0)
for i, n in enumerate(['d6', 'c6', 'b5', 'a5', 'g5', 'f#5', 'e5', 'd5']):
    S.note('flute', T(12, 2.0 + i * 0.25), 0.3, n, 44 + (i == 0) * 6)
S.expr('flute', T(10), T(13), 52, 84)

# ---- CORDAS --------------------------------------------------------------------------------
def pad(name, bars, voicing, vlo, vhi):
    for b in bars:
        for n in voicing[CHORD[b]]:
            S.note(name, T(b), 4.12, n, V(T(b), vlo, vhi))


pad('strA', range(6, 10), PADHI, 36, 66)
pad('strA', range(13, 21), PADHI, 36, 70)
pad('strB', range(4, 21), PADLO, 34, 72)
pad('strB', range(4, 21), {k: [x] for k, x in PADTOP.items()}, 28, 58)
for b in (21, 22):
    for n in ['d3', 'a3', 'd4', 'f#4', 'e4']:
        S.note('strB', T(b), 4.2 if b == 21 else 5.6, n, 66 if b == 21 else 52)
    for n in ['a3', 'd4', 'f#4', 'a4']:
        S.note('strA', T(b), 4.2 if b == 21 else 5.6, n, 66 if b == 21 else 52)
for b in list(range(5, 15)) + [17, 18, 19, 20]:
    S.note('bass', T(b), 4.15, ROOT[CHORD[b]], V(T(b), 38, 80))
S.note('bass', T(21), 9.6, 'd2', 80)
S.expr('strA', T(6), T(24), 36, 112); S.expr('strB', T(4), T(24), 36, 114); S.expr('bass', T(5), T(24), 40, 110)
theme('cello', range(6, 10), -12, 44, 80, legato=0.12)
theme('cello', (13, 14), -12, 46, 82, legato=0.12)
theme('cello', (19, 20), -12, 52, 100, legato=0.12)
S.expr('cello', T(6), T(21), 58, 120)
theme('strA', (13, 14), 0, 40, 76, legato=0.1)
theme('strA', (19, 20), 12, 66, 104, legato=0.1)
for b in (18, 19, 20):
    for n in PADHI[CHORD[b]]:
        S.note('trem', T(b), 4.12, n, V(T(b), 22, 80))
S.expr('trem', T(18), T(21), 40, 118)


def pizz_bars(bars, lo, hi):
    for b in bars:
        z = PZ[CHORD[b]]
        for cell in (0, 2):
            t0 = T(b, cell)
            for slot, k in ((0, 0), (3, 1), (4, 2), (6, 3)):
                t = t0 + slot * 0.25
                S.note('pizz', t, 0.3, z[k], V(t, lo, hi) - (6 if slot in (3, 6) else 0))


pizz_bars(range(10, 15), 32, 60)
pizz_bars(range(17, 21), 40, 76)

# ---- METAIS e TIMPANOS ----------------------------------------------------------------------
HORN = {'D': ['a3', 'd4'], 'C': ['g3', 'e4'], 'G': ['b3', 'g4'], 'A': ['a3', 'e4']}
for b in (13, 14):
    for n in HORN[CHORD[b]]:
        S.note('horn', T(b), 4.15, n, V(T(b), 32, 60))
for n in HORN['D']:
    S.note('horn', T(18), 4.15, n, V(T(18), 26, 56))
theme('horn', (19, 20), -12, 76, 100, legato=0.1)
for b in (19, 20):
    S.note('horn', T(b), 4.15, {'G': 'd3', 'A': 'a2'}[CHORD[b]], V(T(b), 50, 84))
for n in ['a3', 'd4', 'f#4']:
    S.note('horn', T(21), 6.0, n, 82); S.note('horn', T(22), 5.4, n, 50)
S.expr('horn', T(13), T(24), 50, 122)
for b in (18, 19, 20, 21):
    for n in PADLO[CHORD[b]]:
        S.note('trombone', T(b), 4.15, n, V(T(b), 28, 70))
for b in (19, 20, 21):
    S.note('tuba', T(b), 4.15 if b < 21 else 6.0, ROOT[CHORD[b]], V(T(b), 52, 86))
S.expr('trombone', T(18), T(24), 44, 118); S.expr('tuba', T(19), T(24), 50, 118)


def roll(beat, dur, pitch, v0, v1, step=0.25):
    n = int(dur / step)
    for i in range(n):
        S.note('timp', beat + i * step, step * 1.4, pitch, v0 + (v1 - v0) * i / max(1, n - 1))


roll(T(17, 2), 2, 'd3', 28, 52)
roll(T(18, 0), 4, 'd3', 44, 92)
S.note('timp', T(19), 2, 'g2', 100); S.note('timp', T(19, 2), 2, 'd3', 82)
S.note('timp', T(20), 2, 'a2', 98); S.note('timp', T(20, 2), 2, 'e3', 84)
S.note('timp', T(21), 3, 'd3', 100)
roll(T(21, 1), 3, 'd3', 54, 20)

if __name__ == '__main__':
    for g, mapping in GROUPS.items():
        mid = os.path.join(WORK, f'v3_{g}.mid')
        S.write(mid, mapping)
        wav = os.path.join(WORK, f'v3_{g}_raw.wav')
        subprocess.run(['fluidsynth', '-ni', '-g', '0.7', '-r', '48000', '-R', '0', '-C', '0', '-F', wav, SF2, mid],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print('ok', g)
