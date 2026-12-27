"""Thumb do ep11: três carros, quanto cada um perde."""
import sys, os; sys.path.insert(0, '.')
from engine.base import *
from PIL import Image, ImageDraw, ImageEnhance
TW, TH = 1280, 720
I = 'media/ep11/img/'
def cover(p, w, h, cx, cy, z):
    s = Image.open(p).convert('RGB'); k = max(w / s.width, h / s.height) * z
    s = s.resize((round(s.width * k), round(s.height * k)), Image.LANCZOS)
    x = int((s.width - w) * cx); y = int((s.height - h) * cy)
    return ImageEnhance.Contrast(ImageEnhance.Color(s.crop((x, y, x + w, y + h))).enhance(1.35)).enhance(1.1)
im = Image.new('RGB', (TW, TH))
for k, (p, cx, cy, z) in enumerate([(I + 'mobi_3.jpg', .52, .9, 1.0), (I + 'kwid_1.jpg', .62, .75, 1.0), (I + 'c3x_1.jpg', .68, .7, 1.0)]):
    m = Image.new('L', (520, TH), 0)
    ImageDraw.Draw(m).polygon([(50 if k else 0, 0), (520, 0), (520, TH), (0, TH)], fill=255)
    im.paste(cover(p, 520, TH, cx, cy, z), (k * 427 - (25 if k else 0), 0), m)
d = ImageDraw.Draw(im)
for k in (1, 2):
    d.line([(k * 427 + 25, 0), (k * 427 - 25, TH)], fill='white', width=12)
g = Image.new('L', (1, TH)); [g.putpixel((0, y), int(max(0, 1 - y / 320) * 235)) for y in range(TH)]
im.paste((0, 0, 0), (0, 0, TW, TH), g.resize((TW, TH))); d = ImageDraw.Draw(im)
a, b = 'QUAL ', 'COMPRAR?'
f = font(int(100 * 1080 / font(100, 'DBlack').getlength(a + b)), 'DBlack'); x = (TW - f.getlength(a + b)) / 2
for s, c in ((a, 'white'), (b, (255, 214, 0))):
    d.text((x, 30), s, font=f, fill=c, stroke_width=11, stroke_fill='black'); x += f.getlength(s)
def tag(cx, cy, txt, fill, rot, size=62, fg='white'):
    f = font(size, 'DBlack'); w = int(f.getlength(txt) + 48); h = size + 40
    t = Image.new('RGBA', (w, h), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
    td.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=fill + (255,), outline=(0, 0, 0, 255), width=6)
    td.text((w / 2, h / 2), txt, font=f, fill=fg, anchor='mm')
    t = t.rotate(rot, expand=True, resample=Image.BICUBIC); im.paste(t, (int(cx - t.width / 2), int(cy - t.height / 2)), t)
for cx, n, r in ((205, 'MOBI', 2), (635, 'KWID', -2), (1070, 'C3', 2)):
    tag(cx, 635, n, (20, 20, 20), r, 78, (255, 214, 0))
tag(635, 300, '− R$ 20 MIL', (222, 44, 44), -4, 60)
os.makedirs('build/ep11', exist_ok=True); im.save('build/ep11/thumb.jpg', quality=92)
