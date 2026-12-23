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

# Dây đèn lặp ngang, bóng năm màu
W, H = 300, 60
sag = lambda x: 5 + 24 * (1 - (2 * x / W - 1) ** 2)
colors = ['#e5484d', '#f2b63c', '#3fae6a', '#4c8df0', '#ee8a3a']
bulbs = [(x, colors[i % 5]) for i, x in enumerate(range(15, W, 30))]
tile = lambda body, defs='': f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}{body}</svg>'
bulb = lambda x, c: (f'<g transform="translate({x} {f(sag(x))}) rotate({f((x - W / 2) / 15)})"><path d="M0-1v5" stroke="#2f4a35" stroke-width="5"/>'
                     f'<path d="M-3.600 4H3.600C6.500 9 4 15 0 18.500-4 15-6.500 9-3.600 4Z" fill="{c}"/><path d="M-1.800 7q-1 3 .3 5.500" fill="none" stroke="#fff" stroke-opacity=".65" stroke-width="1.2" stroke-linecap="round"/></g>')
(out / 'day-den.svg').write_text(tile(f'<path d="M0 5Q{W / 2} 53 {W} 5" fill="none" stroke="#2f4a35" stroke-width="2"/>' + ''.join(bulb(x, c) for x, c in bulbs)))
glow = '<defs>' + ''.join(f'<radialGradient id="g{i}"><stop stop-color="#fff" stop-opacity=".9"/><stop offset=".28" stop-color="{c}" stop-opacity=".7"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for i, c in enumerate(colors)) + '</defs>'
for name, part in (('a', bulbs[::2]), ('b', bulbs[1::2])):
    (out / f'day-den-{name}.svg').write_text(tile(''.join(f'<circle cx="{x}" cy="{f(sag(x) + 11)}" r="15" fill="url(#g{colors.index(c)})"/>' for x, c in part), glow))
