"""Thumbnail do ep08: zero ou usado?"""
import sys, os; sys.path.insert(0, '.')
from engine.base import *
from PIL import Image, ImageDraw
TW, TH = 1280, 720
src = Image.open('media/ep08/img/cena.jpg').convert('RGB')
im = src.resize((TW, round(src.height * TW / src.width)), Image.LANCZOS)
im = im.crop((0, 0, TW, TH))
d = ImageDraw.Draw(im)
f = font(134, 'DBlack')
s1, s2 = 'ZERO OU ', 'USADO?'
w = d.textlength(s1 + s2, font=f)
x = (TW - w) / 2
for s, c in ((s1, (255, 255, 255)), (s2, (255, 214, 0))):
    d.text((x, 34), s, font=f, fill=c, stroke_width=12, stroke_fill=(0, 0, 0))
    x += d.textlength(s, font=f)


def tag(cx, cy, txt, fill, fg=(255, 255, 255), size=64, rot=0):
    f = font(size, 'DBlack')
    w = d.textlength(txt, font=f)
    t = Image.new('RGBA', (int(w + 56), size + 44), (0, 0, 0, 0))
    td = ImageDraw.Draw(t)
    td.rounded_rectangle((0, 0, t.width - 1, t.height - 1), 18, fill=fill + (255,), outline=(0, 0, 0, 255), width=6)
    td.text((t.width / 2, t.height / 2), txt, font=f, fill=fg, anchor='mm')
    t = t.rotate(rot, expand=True, resample=Image.BICUBIC)
    im.paste(t, (int(cx - t.width / 2), int(cy - t.height / 2)), t)


tag(232, 640, 'R$ 147 MIL', (22, 150, 82), size=68, rot=2)
tag(1000, 640, 'R$ 159 MIL', (222, 44, 44), size=68, rot=-2)
os.makedirs('build/ep08', exist_ok=True)
im.save('build/ep08/thumb.jpg', quality=92)
