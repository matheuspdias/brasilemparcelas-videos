"""Thumb do ep10: Dolphin Mini x HB20 (fotos reais), corte diagonal."""
import sys, os; sys.path.insert(0, '.')
from engine.base import *
from PIL import Image, ImageDraw, ImageEnhance
TW, TH = 1280, 720
def cover(p, w, h, cx=.5, cy=.5, z=1.0):
    s = Image.open(p).convert('RGB'); k = max(w / s.width, h / s.height) * z
    s = s.resize((round(s.width * k), round(s.height * k)), Image.LANCZOS)
    x = int((s.width - w) * cx); y = int((s.height - h) * cy)
    s = s.crop((x, y, x + w, y + h))
    return ImageEnhance.Contrast(ImageEnhance.Color(s).enhance(1.35)).enhance(1.12)
im = Image.new('RGB', (TW, TH))
im.paste(cover('media/ep01/img/dolphin_mini_1.jpg', 760, TH, .45, .6), (0, 0))
r = cover('media/ep10/img/hb20_2.jpg', 760, TH, .35, .6)
m = Image.new('L', (760, TH), 0); ImageDraw.Draw(m).polygon([(160, 0), (760, 0), (760, TH), (60, TH)], fill=255)
im.paste(r, (520, 0), m)
d = ImageDraw.Draw(im); d.line([(680, 0), (580, TH)], fill=(255, 255, 255), width=14)
g = Image.new('L', (1, TH)); [g.putpixel((0, y), int(max(0, 1 - y / 330) * 225)) for y in range(TH)]
im.paste((0, 0, 0), (0, 0, TW, TH), g.resize((TW, TH)))
d = ImageDraw.Draw(im)
f = font(128, 'DBlack'); a, b = 'QUAL SAI ', 'MAIS BARATO?'
f = font(int(128 * 1210 / f.getlength(a + b)), 'DBlack'); x = (TW - f.getlength(a + b)) / 2
for s, c in ((a, (255, 255, 255)), (b, (255, 214, 0))):
    d.text((x, 34), s, font=f, fill=c, stroke_width=11, stroke_fill=(0, 0, 0)); x += f.getlength(s)
def tag(cx, cy, txt, fill, rot):
    f = font(82, 'DBlack'); w = int(f.getlength(txt) + 60)
    t = Image.new('RGBA', (w, 124), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
    td.rounded_rectangle((0, 0, w - 1, 123), 20, fill=fill + (255,), outline=(0, 0, 0, 255), width=7)
    td.text((w / 2, 62), txt, font=f, fill='white', anchor='mm')
    t = t.rotate(rot, expand=True, resample=Image.BICUBIC); im.paste(t, (int(cx - t.width / 2), int(cy - t.height / 2)), t)
tag(290, 630, 'R$ 119 MIL', (222, 44, 44), 2)
tag(1000, 630, 'R$ 96 MIL', (22, 150, 82), -2)
os.makedirs('build/ep10', exist_ok=True); im.save('build/ep10/thumb.jpg', quality=92)
