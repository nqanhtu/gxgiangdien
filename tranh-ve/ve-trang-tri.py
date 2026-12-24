"""Vẽ trang trí Giáng Sinh ở mặt tiền nhà thờ ra src/assets/giang-sinh, chồng khít lên hero-nha-tho.webp.
Chạy: uv run --no-project --with fonttools python tranh-ve/ve-trang-tri.py
Mỗi năm đổi YEAR ở đây và ngày hết hạn `decorUntil` trong Hero.astro."""
import io, math, pathlib, urllib.request
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

YEAR = '2026'
out = pathlib.Path(__file__).parent.parent / 'src/assets/giang-sinh'
# Baloo 2, giấy phép OFL: nét tròn, đậm, đủ dấu tiếng Việt. Chữ được đổi thành nét vẽ nên máy người xem không cần phông này
FONT = 'https://github.com/google/fonts/raw/main/ofl/baloo2/Baloo2%5Bwght%5D.ttf'
font = instantiateVariableFont(TTFont(io.BytesIO(urllib.request.urlopen(FONT).read())), {'wght': 800})
glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
cap = font['OS/2'].sCapHeight
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
sky = lambda body, defs='': f'<svg xmlns="http://www.w3.org/2000/svg" width="2880" height="1000" viewBox="-320 0 2880 1000"><defs>{defs}</defs>{body}</svg>'
CX = 1120


def text(line, base, width, height, gap):
    """Một dòng chữ giữa CX, chân chữ ở base, chữ hoa cao height, rộng đúng width"""
    k = height / cap
    advance = [glyphs[cmap[ord(c)]].width * k + gap for c in line]
    stretch = width / (sum(advance) - gap)
    pen, x = SVGPathPen(glyphs, ntos=f), CX - width / 2
    for c, w in zip(line, advance):
        glyphs[cmap[ord(c)]].draw(TransformPen(pen, (k * stretch, 0, 0, -k, x, base)))
        x += w * stretch
    return pen.getCommands()


title = text('MỪNG CHÚA GIÁNG SINH', 648, 500, 36, 3)
year = text(YEAR, 673, 66, 17, 3)

star = lambda x, y, r, c: f'<path d="M' + 'L'.join(f'{f(x + (r if i % 2 == 0 else r * .42) * math.sin(i * math.pi / 5))} {f(y - (r if i % 2 == 0 else r * .42) * math.cos(i * math.pi / 5))}' for i in range(10)) + f'Z" fill="{c}"/>'
# Hai băng rôn trên hai cột bên cửa chính. Không có chữ vì chưa biết trọn nội dung
COLUMNS = (1011, 1243)
banner = lambda x: (f'<path d="M{x - 10} 722H{x + 10}V806L{x} 799L{x - 10} 806Z" fill="#2069bb"/><path d="M{x - 8} 724V802M{x + 8} 724V802" stroke="#8fc3f2" stroke-width="1"/>'
                    + ''.join(star(x, y, 4, '#eaf4ff') for y in (748, 766, 784))
                    + f'<path d="M{x} 725L{x - 13} 718V732ZM{x} 725L{x + 13} 718V732ZM{x} 725L{x - 7} 742L{x - 1} 738ZM{x} 725L{x + 7} 742L{x + 1} 738Z" fill="#cf2f3a"/><circle cx="{x}" cy="725" r="3" fill="#a51f2b"/>' + star(x, 711, 8, '#ffe08a'))
# Dây bóng đèn dưới mái hiên
bulbs = [(x, 680 + 3 * math.sin((x - 760) / 26 * math.pi) ** 2) for x in range(760, 1540, 26)]
dots = lambda r, c: ''.join(f'<circle cx="{x}" cy="{f(y)}" r="{r}" fill="{c}"/>' for x, y in bulbs)

# Ngôi sao đèn LED trên đỉnh tháp chuông, đặt sau thánh giá trắng của tháp nên thánh giá vẫn thấy rõ
SX, SY = 1585, 224
polar = lambda r, a: (SX + r * math.sin(math.radians(a)), SY - r * math.cos(math.radians(a)))
path = lambda points: 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in points) + 'Z'
TIPS = [66, 34, 60, 34, 104, 34, 60, 34]  # tia dưới dài như sao Bê-lem
led_star = lambda k=1: path([polar((TIPS[i // 2] if i % 2 == 0 else 17) * k, i * 22.5) for i in range(16)])
RAYS = [(a, 72, 106) for a in range(0, 360, 15) if not 165 <= a <= 195]
LED = ['#b06bff', '#28d17c', '#ffd23f', '#ff4d4d']
ray_dots = lambda r, part=None, soft=False: ''.join(
    f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{f"url(#l{i})" if soft else LED[i]}"/>'
    for n, (a, near, far) in enumerate(RAYS) if part is None or n % 2 == part for i in range(4) for x, y in [polar(near + (far - near) * i / 3.4, a)])
ray_bars = ''.join('<path d="M{} {}L{} {}"/>'.format(*map(f, polar(near - 4, a) + polar(far, a))) for a, near, far in RAYS)
tower_cross = (f'<path d="M{SX - 3.6} 254.6V209H{SX + 3.6}V254.6ZM{SX - 20} 220.3H{SX + 20}V227.6H{SX - 20}Z" fill="#f4f6f7" stroke="#5b6472" stroke-width="1.6" paint-order="stroke"/>')
star_day = (f'<g stroke="#8b929c" stroke-width="1.5">{ray_bars}</g>{ray_dots(1.9)}<path d="{led_star()}" fill="#3f8f7d" stroke="#f3f0ff" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="{led_star(.62)}" fill="#e3cf5a"/>{tower_cross}')
star_lit = (f'<circle cx="{SX}" cy="{SY}" r="150" fill="url(#h)"/><g stroke="#6f7690" stroke-width="1.2">{ray_bars}</g>'
            + ''.join(f'<g class="t{k}">{ray_dots(6.5, k, True)}{ray_dots(2.1, k)}</g>' for k in (0, 1))
            + f'<path d="{led_star()}" fill="#b9a4ff" stroke="#b9a4ff" stroke-width="10" filter="url(#b)" opacity=".75"/>'
            f'<path d="{led_star()}" fill="url(#s)" stroke="#fff" stroke-width="3" stroke-linejoin="round" stroke-dasharray="1.2 2.6" stroke-linecap="round"/>{tower_cross}')
star_defs = ('<radialGradient id="h"><stop stop-color="#8dffc4" stop-opacity=".5"/><stop offset=".45" stop-color="#8f7bff" stop-opacity=".2"/><stop offset="1" stop-color="#8f7bff" stop-opacity="0"/></radialGradient>'
             f'<radialGradient id="s" gradientUnits="userSpaceOnUse" cx="{SX}" cy="{SY}" r="104"><stop stop-color="#fffbd0"/><stop offset=".2" stop-color="#ffe94a"/><stop offset=".45" stop-color="#27cf86"/><stop offset=".75" stop-color="#2aa7d8"/><stop offset="1" stop-color="#8a63f0"/></radialGradient>'
             + ''.join(f'<radialGradient id="l{i}"><stop stop-color="{c}" stop-opacity=".9"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for i, c in enumerate(LED))
             # Hai nhóm tia thay nhau sáng, chậm và nhẹ; máy tắt chuyển động thì đứng yên
             + '<style>@media (prefers-reduced-motion:no-preference){.t0,.t1{animation:n 1.8s ease-in-out infinite alternate}.t1{animation-delay:-1.8s}}@keyframes n{from{opacity:.45}to{opacity:1}}</style>')

(out / 'trang-tri.svg').write_text(sky(
    star_day + ''.join(map(banner, COLUMNS)) + dots(2.4, '#fff1cc')
    + f'<g stroke-linejoin="round" paint-order="stroke"><path d="{title}" fill="#fff8e6" stroke="#d9781f" stroke-width="7"/><path d="{year}" fill="#fff8e6" stroke="#b9591a" stroke-width="3.5"/></g>'))
(out / 'trang-tri-sang.svg').write_text(sky(
    star_lit +
    f'<path d="{title}" fill="#ffb347" stroke="#ffb347" stroke-width="16" filter="url(#b)" opacity=".8"/><path d="{year}" fill="#ffb347" stroke="#ffb347" stroke-width="8" filter="url(#b)" opacity=".7"/>'
    f'<g stroke-linejoin="round" paint-order="stroke"><path d="{title}" fill="#fffaf0" stroke="#ff9a35" stroke-width="6"/><path d="{year}" fill="#fffaf0" stroke="#f08a2c" stroke-width="3"/></g>'
    # Lớp đèn của tranh gốc vẽ lại hai cột sáng, nên băng rôn phải có mặt ở cả lớp này
    + ''.join(map(banner, COLUMNS)) + dots(7, 'url(#g)') + dots(2.2, '#fff6da') + ''.join(f'<circle cx="{x}" cy="711" r="22" fill="url(#g)"/>' + star(x, 711, 8, '#fff3c4') for x in COLUMNS),
    '<filter id="b" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="9"/></filter><radialGradient id="g"><stop stop-color="#ffe2a0" stop-opacity=".85"/><stop offset="1" stop-color="#ffc766" stop-opacity="0"/></radialGradient>' + star_defs))