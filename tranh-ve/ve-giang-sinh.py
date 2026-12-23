"""Vẽ bầu trời sao và dây đèn Giáng Sinh ra src/assets/giang-sinh. Chạy: python3 tranh-ve/ve-giang-sinh.py"""
import math, pathlib, random

out = pathlib.Path(__file__).parent.parent / 'src/assets/giang-sinh'
random.seed(25)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')

# Cùng khung 1800x1000 với hero.jpg. Chừa tán lá, tháp chuông và ngôi sao dẫn đường.
sky = lambda body, defs='': f'<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="1000" viewBox="0 0 1800 1000">{defs}{body}</svg>'
stars = [[], []]
while sum(map(len, stars)) < 130:
    x, y = random.uniform(700, 1590), random.uniform(20, 340) ** 1.0
    if (x > 1450 and y > 200) or math.hypot(x - 1120, y - 170) < 75 or random.random() < y / 420:
        continue
    r = random.choice([1.1, 1.4, 1.4, 1.9, 2.6])
    stars[random.randrange(2)].append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" opacity="{f(random.uniform(.55, 1))}"/>')
for name, group in zip('ab', stars):
    (out / f'sao-{name}.svg').write_text(sky(f'<g fill="#fff4d6">{"".join(group)}</g>'))

ray = lambda a, l, w: f'<path transform="rotate({a})" d="M0 {-l}Q{w} {-w} {w} 0Q{w} {w} 0 {l}Q{-w} {w} {-w} 0Q{-w} {-w} 0 {-l}Z"/>'
(out / 'sao-dan-duong.svg').write_text(sky(
    '<path d="M1112 170L1096 400H1144L1128 170Z" fill="url(#t)"/>'
    '<g transform="translate(1120 170)"><circle r="130" fill="url(#q)"/>'
    f'<g fill="#fff6dc">{ray(0, 78, 6)}{ray(90, 52, 5)}{ray(45, 26, 4)}{ray(135, 26, 4)}</g><circle r="8" fill="#fff"/></g>',
    '<defs><radialGradient id="q"><stop stop-color="#ffe9b0" stop-opacity=".75"/><stop offset=".3" stop-color="#ffd67e" stop-opacity=".28"/><stop offset="1" stop-color="#ffd67e" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffe9b0" stop-opacity=".5"/><stop offset="1" stop-color="#ffe9b0" stop-opacity="0"/></linearGradient></defs>'))

# Dây đèn lặp ngang, mỗi nhịp treo một đèn ông sao
W, H = 300, 74
sag = lambda x: 5 + 26 * (1 - (2 * x / W - 1) ** 2)
wire = f'<path d="M0 5Q{W / 2} 57 {W} 5" fill="none" stroke="#6d5426" stroke-width="1.6"/>'
bulbs = [x for x in range(15, W, 30) if abs(x - W / 2) > 12]
bulb = lambda x, c: f'<path d="M{x} {f(sag(x))}v4" stroke="#6d5426" stroke-width="3"/><ellipse cx="{x}" cy="{f(sag(x) + 8)}" rx="3.2" ry="4.6" fill="{c}"/>'
pts = lambda R, r: ' '.join(f'{f((R if i % 2 == 0 else r) * math.sin(i * math.pi / 5))},{f(-(R if i % 2 == 0 else r) * math.cos(i * math.pi / 5))}' for i in range(10))
lantern = (f'<path d="M{W / 2} 31v5" stroke="#6d5426" stroke-width="1.4"/><g transform="translate({W / 2} 51)">'
           f'<circle r="15.5" fill="none" stroke="#d9a441" stroke-width="1.4"/><polygon points="{pts(15.5, 6.4)}" fill="#c3272f"/>'
           f'<polygon points="{pts(8.5, 3.5)}" fill="#ffd77a"/><path d="M-9 12.500l-2 8M9 12.500l2 8" stroke="#d9a441" stroke-width="1.6"/></g>')
tile = lambda body, defs='': f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}{body}</svg>'
(out / 'day-den.svg').write_text(tile(wire + ''.join(bulb(x, '#d6a54e') for x in bulbs) + lantern))
glow = '<defs><radialGradient id="g"><stop stop-color="#fff3c9"/><stop offset=".3" stop-color="#ffd67e" stop-opacity=".6"/><stop offset="1" stop-color="#ffc65c" stop-opacity="0"/></radialGradient></defs>'
for name, part in (('a', bulbs[::2]), ('b', bulbs[1::2])):
    (out / f'day-den-{name}.svg').write_text(tile(''.join(f'<circle cx="{x}" cy="{f(sag(x) + 8)}" r="11" fill="url(#g)"/>' for x in part), glow))
