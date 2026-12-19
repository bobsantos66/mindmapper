"""Mixagem e masterizacao dos 4 grupos renderizados por score.py."""
import os, subprocess
import numpy as np
import soundfile as sf
import pyloudnorm as pyln
from pedalboard import (Pedalboard, Reverb, HighpassFilter, LowpassFilter, PeakFilter, HighShelfFilter,
                        Compressor, Limiter, Gain)

OUT = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(OUT, '_work')
SR = 48000
TARGET_LUFS = -18.0
LEN_S = 72.0                      # corte final apos a cauda natural (acorde final em 60 s, fim do compasso 20 em 66,7 s)

CHAINS = {
    'sanfona': (19.0, Pedalboard([HighpassFilter(80), PeakFilter(400, -1.5, 0.8), PeakFilter(2800, -2.0, 0.8),
                                 Reverb(room_size=.60, damping=.5, wet_level=.16, dry_level=.88, width=1.0)])),
    'keys': (4.0, Pedalboard([HighpassFilter(60), PeakFilter(300, -1.5, 0.8), Reverb(room_size=.70, damping=.55, wet_level=.20, dry_level=.85, width=1.0)])),
    'cordas': (2.0, Pedalboard([HighpassFilter(55), PeakFilter(2800, -2.0, 0.8), HighShelfFilter(7000, -2.5, 0.7),
                                Reverb(room_size=.85, damping=.45, wet_level=.28, dry_level=.80, width=1.0)])),
    'metais': (1.0, Pedalboard([HighpassFilter(40), PeakFilter(2500, -2.0, 0.8), HighShelfFilter(6000, -2.0, 0.7),
                                Reverb(room_size=.85, damping=.5, wet_level=.28, dry_level=.80, width=1.0)])),
    'percussao': (-11.0, Pedalboard([HighpassFilter(45), HighShelfFilter(7000, -2.0, 0.7),
                                    Reverb(room_size=.45, damping=.6, wet_level=.12, dry_level=.9, width=1.0)])),
    'ambiente': (-6.0, Pedalboard([HighpassFilter(150), Reverb(room_size=.6, damping=.6, wet_level=.2, dry_level=.8, width=1.0)])),
}
MASTER = Pedalboard([HighpassFilter(32), PeakFilter(2500, -1.5, 0.7),
                     Compressor(threshold_db=-21, ratio=2.0, attack_ms=40, release_ms=300), Limiter(threshold_db=-1.5)])


def load(g):
    x, sr = sf.read(os.path.join(W, f'v3_{g}_raw.wav'), dtype='float32')
    assert sr == SR
    n = int(LEN_S * SR)
    x = x[:n] if len(x) >= n else np.pad(x, ((0, n - len(x)), (0, 0)))
    return x.T            # (canais, amostras)


def fade_end(x, secs=2.5):
    n = int(secs * SR)
    x[:, -n:] *= np.linspace(1, 0, n) ** 2
    return x


stems = {}
for g, (gain_db, chain) in CHAINS.items():
    y = chain(load(g) * 10 ** (gain_db / 20), SR)
    stems[g] = fade_end(y)
mix = sum(stems.values())
pre = mix.copy()
mast = MASTER(mix, SR)
meter = pyln.Meter(SR)
lufs = meter.integrated_loudness(mast.T)
gain = 10 ** ((TARGET_LUFS - lufs) / 20)
mast = mast * gain
peak = 20 * np.log10(np.abs(mast).max())
if peak > -1.0:                    # garante pico <= -1 dBFS
    adj = 10 ** ((-1.0 - peak) / 20); mast *= adj; gain *= adj
os.makedirs(os.path.join(OUT, 'stems_v3'), exist_ok=True)
sf.write(os.path.join(OUT, 'trilha_provenance_v3_master.wav'), mast.T, SR, subtype='PCM_24')
for g, y in stems.items():           # stems: mesma escala do master, sem o bus de master (EQ/compressor/limiter)
    sf.write(os.path.join(OUT, 'stems_v3', f'stem_{g}.wav'), (y * gain).T, SR, subtype='PCM_24')
print(f'master: {mast.shape[1] / SR:.1f}s  LUFS integrado {meter.integrated_loudness(mast.T):.1f}  pico {20 * np.log10(np.abs(mast).max()):.1f} dBFS  (ganho aplicado {20 * np.log10(gain):+.1f} dB)')

# --- checagem de saltos de volume (janelas de 1 s, passo de 0,5 s) ---
m = mast.mean(0)
win = SR
rms = np.array([20 * np.log10(np.sqrt(np.mean(m[i:i + win] ** 2)) + 1e-9) for i in range(0, len(m) - win, SR // 2)])
t = np.arange(len(rms)) * 0.5
d = np.diff(rms)
print('maior subida entre janelas consecutivas de 0,5 s:')
for i in np.argsort(d)[::-1][:6]:
    print(f'  {t[i]+0.5:5.1f}s  {d[i]:+.1f} dB  ({rms[i]:.1f} -> {rms[i+1]:.1f} dBFS rms)')
print('curva rms (dBFS, 1 valor por 2 s):', ' '.join(f'{v:.0f}' for v in rms[::4]))
