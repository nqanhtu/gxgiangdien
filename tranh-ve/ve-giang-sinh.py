"""Vẽ mây, quầng sáng, sao ra src/assets/troi và ngôi sao dẫn đường, dây đèn Giáng Sinh ra src/assets/giang-sinh. Chạy: python3 tranh-ve/ve-giang-sinh.py"""
import math, pathlib, random

out = pathlib.Path(__file__).parent.parent / 'src/assets/giang-sinh'
sky_out = out.parent / 'troi'
sky_out.mkdir(exist_ok=True)
random.seed(25)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')

# Cùng khung 1800x1000 với tranh nhà thờ. Chừa tháp chuông và ngôi sao dẫn đường.
sky = lambda body, defs='': f'<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="1000" viewBox="0 0 1800 1000">{defs}{body}</svg>'
stars = [[], []]
while sum(map(len, stars)) < 220:
    x, y = random.uniform(20, 1780), random.uniform(20, 480)
    if (1530 < x < 1660 and y > 190) or (900 < x < 1340 and y > 360) or math.hypot(x - 1120, y - 170) < 75 or random.random() < y / 520:
        continue
    r = random.choice([1.1, 1.4, 1.4, 1.9, 2.6])
    stars[random.randrange(2)].append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" opacity="{f(random.uniform(.55, 1))}"/>')
for name, group in zip('ab', stars):
    (sky_out / f'sao-{name}.svg').write_text(sky(f'<g fill="#fff4d6">{"".join(group)}</g>'))

clouds = [(300, 170, 560, 15), (860, 240, 560, 14), (120, 320, 460, 13), (1250, 365, 520, 13), (1330, 110, 380, 12)]
(sky_out / 'may.svg').write_text(sky(
    ''.join(f'<ellipse cx="{x + w / 2:g}" cy="{y}" rx="{w / 2:g}" ry="{h}"/><ellipse cx="{x + w * .56:g}" cy="{y - h * .7:g}" rx="{w * .24:g}" ry="{h * 1.05:g}"/>' for x, y, w, h in clouds).join(('<g fill="#fff" fill-opacity=".85" filter="url(#m)">', '</g>')),
    '<defs><filter id="m" x="-10%" y="-20%" width="120%" height="140%"><feGaussianBlur stdDeviation="6"/></filter></defs>'))
(sky_out / 'quang-sang.svg').write_text(sky(
    '<ellipse cx="1210" cy="640" rx="820" ry="460" fill="url(#w)"/>',
    '<defs><radialGradient id="w"><stop stop-color="#ffdf9e" stop-opacity=".95"/><stop offset=".4" stop-color="#fbbf72" stop-opacity=".5"/><stop offset="1" stop-color="#f5a860" stop-opacity="0"/></radialGradient></defs>'))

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
