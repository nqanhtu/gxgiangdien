"""Hòa âm và tổng hợp bản không lời "Đêm Thánh Vô Cùng" (Stille Nacht, Franz Xaver Gruber, 1818, đã hết bản quyền).
Âm thanh tự tạo, không dùng bản thu nào. Cần numpy và ffmpeg. Chạy: python3 tranh-ve/soan-dem-thanh.py"""
import pathlib, subprocess
import numpy as np

SR = 44100
BEAT = 0.78  # giây mỗi phách, ba phách một ô nhịp
BAR = 3 * BEAT
rng = np.random.default_rng(25)
NAMES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
# Hạ một cung (Si giáng trưởng) cho ấm
midi = lambda n: NAMES[n[0]] + 12 * (int(n[1]) + 1) - 2
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

MELODY = '''G4:1.5 A4:.5 G4:1|E4:3|G4:1.5 A4:.5 G4:1|E4:3|D5:2 D5:1|B4:3|C5:2 C5:1|G4:3|A4:2 A4:1|C5:1.5 B4:.5 A4:1|G4:1.5 A4:.5 G4:1|E4:3|
A4:2 A4:1|C5:1.5 B4:.5 A4:1|G4:1.5 A4:.5 G4:1|E4:3|D5:2 D5:1|F5:1.5 D5:.5 B4:1|C5:3|E5:3|C5:1 G4:1 E4:1|G4:1.5 F4:.5 D4:1|C4:3|C4:0'''.replace('\n', '')
# Bè hai đi quãng ba, quãng sáu ở lần thứ hai
SECOND = '''E4:1.5 F4:.5 E4:1|C4:3|E4:1.5 F4:.5 E4:1|C4:3|B4:2 B4:1|G4:3|E4:2 E4:1|E4:3|F4:2 F4:1|A4:1.5 G4:.5 F4:1|E4:1.5 F4:.5 E4:1|C4:3|
F4:2 F4:1|A4:1.5 G4:.5 F4:1|E4:1.5 F4:.5 E4:1|C4:3|B4:2 B4:1|D5:1.5 B4:.5 G4:1|E4:3|G4:3|E4:1 E4:1 C4:1|D4:1.5 D4:.5 B3:1|C4:0|C4:0'''.replace('\n', '')
CHORDS = {'C': ['C3', 'G3', 'C4', 'E4'], 'F': ['F2', 'C3', 'A3', 'F4'], 'G': ['G2', 'D3', 'B3', 'F4']}
HARMONY = 'C C C C G G C C F F C C F F C C G G C C C G C C'.split()
INTRO, OUTRO = 2, 2
bars = INTRO + 24 + 24 + OUTRO
total = bars * BAR + 5
N = int(total * SR)
dry, wet = np.zeros((2, N)), np.zeros((2, N))

def put(signal, start, gain, pan, send):
    i = int(start * SR)
    signal = signal[: N - i] * gain
    for ch, g in enumerate((np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4))):
        dry[ch, i:i + len(signal)] += signal * g
        wet[ch, i:i + len(signal)] += signal * g * send

def bell(f, length=4.0):
    """Tiếng celesta: hài âm thưa, tắt dần"""
    t = np.arange(int(length * SR)) / SR
    s = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * d) for k, a, d in ((1, 1, 1.5), (2, .28, 2.6), (4, .16, 5.5), (6.7, .035, 12)))
    return s * np.minimum(1, t / 0.006) * np.minimum(1, (length - t) / 0.3)

def harp(f, length=3.0):
    t = np.arange(int(length * SR)) / SR
    s = sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (1.7 + .9 * k)) / k ** 1.7 for k in range(1, 7))
    return s * np.minimum(1, t / 0.004) * np.minimum(1, (length - t) / 0.3)

def strings(f, length, attack=0.9, release=1.4, bright=1.9):
    """Dàn dây mềm: nhiều bè lệch nhẹ cao độ"""
    t = np.arange(int((length + release) * SR)) / SR
    s = np.zeros_like(t)
    for detune in (-6, -2.5, 2, 5.5):
        vib = 0.0016 * np.sin(2 * np.pi * rng.uniform(4.3, 5.2) * t + rng.uniform(0, 6)) * np.minimum(1, t / 1.2)
        phase = 2 * np.pi * np.cumsum(f * 2 ** (detune / 1200) * (1 + vib)) / SR + rng.uniform(0, 6)
        s += sum(np.sin(k * phase) / k ** bright for k in range(1, 9) if k * f < 7000)
    env = np.minimum(1, t / attack) * np.clip((length + release - t) / release, 0, 1) ** 1.5
    return s / 4 * (np.sin(np.minimum(env, 1) * np.pi / 2) ** 2)

def notes(part):
    for b, bar in enumerate(part.split('|')):
        at = 0.0
        for token in bar.split():
            name, dur = token.split(':')
            if float(dur): yield b, at, midi(name), float(dur)
            at += float(dur)

human = lambda: rng.uniform(-0.012, 0.012)
for verse in range(2):
    base = (INTRO + 24 * verse) * BAR
    for b, at, m, dur in notes(MELODY):
        start = base + b * BAR + at * BEAT + 0.02 + human()
        put(bell(hz(m + 12)), start, 0.17, 0.12, 0.9)
        put(bell(hz(m)), start, 0.12, 0.05, 0.7)
        if verse: put(strings(hz(m), dur * BEAT, 0.25, 0.5), start - 0.02, 0.10, -0.15, 0.8)
    if verse:
        for b, at, m, dur in notes(SECOND):
            put(strings(hz(m), dur * BEAT, 0.3, 0.5), base + b * BAR + at * BEAT, 0.06, 0.35, 0.8)
for b, c in enumerate(['C', 'C'] + HARMONY * 2 + ['C', 'C']):
    tones = [midi(n) for n in CHORDS[c]]
    for i, m in enumerate(tones):
        put(strings(hz(m), BAR, 1.0, 1.5, 2.3), b * BAR, 0.05 if i else 0.075, (-0.5, -0.2, 0.25, 0.5)[i], 0.6)
    if b < bars - 1:
        for i, k in enumerate((0, 1, 2, 3, 2, 1)):
            put(harp(hz(tones[k])), b * BAR + i * BEAT / 2 + human(), 0.085 if i == 0 else 0.055, -0.35 + 0.12 * i, 0.5)

# Vang như trong lòng nhà thờ
length = int(3.4 * SR)
t = np.arange(length) / SR
size = 2 ** int(np.ceil(np.log2(N + length)))
freq = np.fft.rfftfreq(size, 1 / SR)
out = np.zeros((2, N))
for ch in range(2):
    impulse = rng.standard_normal(length) * np.exp(-t * 2.0) * np.minimum(1, t / 0.02)
    impulse /= np.sqrt((impulse ** 2).sum())
    spectrum = np.fft.rfft(wet[ch], size) * np.fft.rfft(impulse, size) / (1 + (freq / 3200) ** 2) * (freq > 120)
    out[ch] = dry[ch] + 0.55 * np.fft.irfft(spectrum, size)[:N]
fade = np.minimum(1, np.arange(N) / (0.4 * SR)) * np.clip((N - np.arange(N)) / (3.5 * SR), 0, 1)
out = np.tanh(out * fade / np.abs(out).max() * 1.05) * 0.8

target = pathlib.Path(__file__).parent.parent / 'public/nhac/dem-thanh-vo-cung.mp3'
target.parent.mkdir(exist_ok=True)
pcm = (out.T * 32767).astype('<i2').tobytes()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-map_metadata', '-1',
                '-codec:a', 'libmp3lame', '-b:a', '80k', str(target)], input=pcm, check=True)
print(f'{total:.0f} giây, {target.stat().st_size // 1024} KB')
