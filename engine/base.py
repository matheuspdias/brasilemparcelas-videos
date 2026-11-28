"""Desenho base do Brasil em Parcelas: paleta, fontes, easing e primitivas (Pillow, 1920x1080)."""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
FPS = 30

# paleta da marca
DARK = (14, 42, 31)        # verde-escuro (fundo)
DARK2 = (21, 58, 44)       # cartão sobre o escuro
CREAM = (245, 241, 230)    # creme (fundo claro / texto no escuro)
INK = (14, 42, 31)         # texto no claro
GREEN = (45, 190, 126)     # verde de destaque
GREEN_D = (14, 122, 79)    # verde no claro
YELLOW = (242, 194, 48)
RED = (229, 72, 77)
MUTED = (185, 199, 190)    # texto secundário no escuro
MUTED_L = (90, 84, 70)     # texto secundário no claro
LINE = (52, 84, 70)

_F = '/usr/share/fonts/opentype/inter/'
_cache = {}


def font(size, weight='Bold'):
    name = {'Black': 'Inter-Black.otf', 'ExtraBold': 'Inter-ExtraBold.otf', 'Bold': 'Inter-Bold.otf',
            'SemiBold': 'Inter-SemiBold.otf', 'Medium': 'Inter-Medium.otf', 'Regular': 'Inter-Regular.otf',
            'DBlack': 'InterDisplay-Black.otf', 'DBold': 'InterDisplay-Bold.otf',
            'DExtraBold': 'InterDisplay-ExtraBold.otf'}[weight]
    k = (name, size)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(_F + name, size)
    return _cache[k]


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(t, t0, t1):
    """0→1 com easeOutCubic entre t0 e t1."""
    if t1 <= t0:
        return 1.0 if t >= t0 else 0.0
    x = clamp((t - t0) / (t1 - t0))
    return 1 - (1 - x) ** 3


def mix(c1, c2, a):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * a) for i in range(3))


def canvas(bg=DARK):
    im = Image.new('RGB', (W, H), bg)
    return im, ImageDraw.Draw(im)


def text(d, xy, s, f, fill, anchor='la', a=1.0, bg=None, spacing=10):
    """Texto com opacidade a (mistura com bg)."""
    if a <= 0:
        return
    col = fill if (a >= 1 or bg is None) else mix(bg, fill, a)
    d.text(xy, s, font=f, fill=col, anchor=anchor, spacing=spacing)


def slide_text(d, xy, s, f, fill, t, t0, bg, dur=0.45, dy=24, anchor='la'):
    a = ease(t, t0, t0 + dur)
    if a <= 0:
        return
    x, y = xy
    text(d, (x, y + (1 - a) * dy), s, f, fill, anchor=anchor, a=a, bg=bg)


def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ''
    for w in words:
        test = (cur + ' ' + w).strip()
        if f.getlength(test) <= maxw:
            cur = test
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def source(d, s, bg=DARK, a=1.0):
    """Rodapé de fonte, canto inferior esquerdo."""
    col = MUTED if bg == DARK else MUTED_L
    text(d, (80, H - 56), 'Fonte: ' + s, font(24, 'Medium'), col, a=a, bg=bg)


def brand(d, bg=DARK):
    """Selo discreto da marca, canto superior direito."""
    col = MUTED if bg == DARK else MUTED_L
    draw_ring(d, (W - 92, 62), 20, bg=bg, small=True)
    text(d, (W - 124, 62), 'Brasil em Parcelas', font(22, 'SemiBold'), col, anchor='rm')


def draw_ring(d, c, r, bg=DARK, small=False, filled=5, cur=True, prog=1.0):
    """Anel de 8 parcelas (o símbolo do canal)."""
    cx, cy = c
    wdt = max(3, int(r * 0.38))
    for i in range(8):
        if i / 8 > prog:
            break
        a0 = -90 + i * 45 + 3
        a1 = a0 + 39
        if i < filled:
            col = GREEN if bg == DARK else GREEN_D
        elif i == filled and cur:
            col = YELLOW
        else:
            col = LINE if bg == DARK else (217, 210, 191)
        d.arc((cx - r, cy - r, cx + r, cy + r), a0, a1, fill=col, width=wdt)


def number(v, dec=1):
    s = f'{v:.{dec}f}'.replace('.', ',')
    return s


def car(d, x, y, w, col, kind='suv', wheel=(30, 30, 30), win=None):
    """Carro estilizado de perfil, x,y = canto inferior esquerdo, w = comprimento."""
    h = w * (0.36 if kind == 'suv' else 0.30)
    win = win or mix(col, (255, 255, 255), 0.55)
    body_h = h * 0.48
    base = y - w * 0.07
    # carroceria baixa
    d.rounded_rectangle((x, base - body_h, x + w, base), int(body_h * 0.35), fill=col)
    # cabine
    if kind == 'suv':
        cab = [(x + w * 0.16, base - body_h + 2), (x + w * 0.27, y - h), (x + w * 0.80, y - h),
               (x + w * 0.90, base - body_h + 2)]
    else:
        cab = [(x + w * 0.20, base - body_h + 2), (x + w * 0.34, y - h), (x + w * 0.70, y - h),
               (x + w * 0.86, base - body_h + 2)]
    d.polygon(cab, fill=col)
    # janelas
    inset = w * 0.025
    top = y - h + inset * 1.2
    bot = base - body_h - inset * 0.2
    if kind == 'suv':
        wl = [(x + w * 0.20, bot), (x + w * 0.29, top), (x + w * 0.52, top), (x + w * 0.52, bot)]
        wr = [(x + w * 0.545, bot), (x + w * 0.545, top), (x + w * 0.785, top), (x + w * 0.865, bot)]
    else:
        wl = [(x + w * 0.24, bot), (x + w * 0.355, top), (x + w * 0.51, top), (x + w * 0.51, bot)]
        wr = [(x + w * 0.535, bot), (x + w * 0.535, top), (x + w * 0.685, top), (x + w * 0.825, bot)]
    d.polygon(wl, fill=win)
    d.polygon(wr, fill=win)
    # rodas
    rr = w * 0.085
    for fx in (0.22, 0.78):
        cx = x + w * fx
        d.ellipse((cx - rr, base - rr * 0.55, cx + rr, base - rr * 0.55 + 2 * rr), fill=wheel)
        d.ellipse((cx - rr * 0.45, base - rr * 0.55 + rr * 0.55, cx + rr * 0.45,
                   base - rr * 0.55 + rr * 1.45), fill=(200, 200, 200))
    # farol
    d.ellipse((x + w - w * 0.04, base - body_h * 0.75, x + w - w * 0.005, base - body_h * 0.5), fill=YELLOW)


def check(d, c, s, col, width=10):
    x, y = c
    d.line([(x - s * 0.5, y), (x - s * 0.1, y + s * 0.4), (x + s * 0.55, y - s * 0.45)], fill=col, width=width,
           joint='curve')


def cross(d, c, s, col, width=10):
    x, y = c
    d.line([(x - s / 2, y - s / 2), (x + s / 2, y + s / 2)], fill=col, width=width)
    d.line([(x - s / 2, y + s / 2), (x + s / 2, y - s / 2)], fill=col, width=width)


def arrow(d, p0, p1, col, width=8, head=26, prog=1.0):
    x0, y0 = p0
    x1, y1 = p1
    x1 = x0 + (x1 - x0) * prog
    y1 = y0 + (y1 - y0) * prog
    if prog <= 0.02:
        return
    d.line([(x0, y0), (x1, y1)], fill=col, width=width)
    ang = math.atan2(y1 - y0, x1 - x0)
    pts = [(x1 + head * math.cos(ang), y1 + head * math.sin(ang)),
           (x1 + head * math.cos(ang + 2.5), y1 + head * math.sin(ang + 2.5)),
           (x1 + head * math.cos(ang - 2.5), y1 + head * math.sin(ang - 2.5))]
    d.polygon(pts, fill=col)


# ---------- fotos reais (Wikimedia Commons) ----------
import json as _json
import os as _os

_photo_cache = {}


def _load_photo(path):
    if path not in _photo_cache:
        _photo_cache[path] = Image.open(path).convert('RGB')
    return _photo_cache[path]


def photo(im, path, box, radius=28, zoom=1.0, a=1.0, bg=DARK):
    """Cola a foto recortada (cover) dentro de box, com cantos arredondados e zoom lento."""
    if a <= 0:
        return
    x0, y0, x1, y1 = [int(v) for v in box]
    bw, bh = x1 - x0, y1 - y0
    src = _load_photo(path)
    sw, sh = src.size
    s = max(bw / sw, bh / sh) * zoom
    cw, ch = bw / s, bh / s
    cx, cy = sw / 2, sh / 2
    crop = src.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((bw, bh))
    if a < 1:
        crop = Image.blend(Image.new('RGB', (bw, bh), bg), crop, a)
    mask = Image.new('L', (bw, bh), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, bw - 1, bh - 1), radius, fill=255)
    im.paste(crop, (x0, y0), mask)


def credit_line(ep, names):
    c = _json.load(open(f'media/{ep}/img/credits.json'))
    parts = []
    for n in names:
        v = c[n]
        lic = v['licenca'].replace('CC BY-SA', 'CC BY-SA').strip()
        parts.append(f"{v['autor']} ({lic})")
    return 'Fotos: ' + '; '.join(dict.fromkeys(parts)) + ' · Wikimedia Commons'


def photo_credit(d, s, bg=DARK):
    col = MUTED if bg == DARK else MUTED_L
    d.text((W - 80, H - 30), s, font=font(20, 'Medium'), fill=col, anchor='ra')
