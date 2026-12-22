"""Thumbnail do ep07: voltou pro MEI x ficou de fora."""
import sys; sys.path.insert(0, '.')
from engine.base import *
from PIL import Image, ImageDraw
TW, TH = 1280, 720
src = Image.open('media/ep07/img/cena.jpg').convert('RGB')
s = max(TW / src.width, TH / src.height)
im = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
ox = (im.width - TW) // 2
im = im.crop((ox, 0, ox + TW, TH))
d = ImageDraw.Draw(im)


def tag(cx, cy, txt, fill, size=64, rot=0):
    f = font(size, 'DBlack')
    w = d.textlength(txt, font=f)
    t = Image.new('RGBA', (int(w + 70), size + 50), (0, 0, 0, 0))
    td = ImageDraw.Draw(t)
    td.rounded_rectangle((0, 0, t.width - 1, t.height - 1), 18, fill=fill + (255,), outline=(0, 0, 0, 255), width=6)
    td.text((t.width / 2, t.height / 2 + 2), txt, font=f, fill=(255, 255, 255), anchor='mm')
    t = t.rotate(rot, expand=True, resample=Image.BICUBIC)
    im.paste(t, (int(cx - t.width / 2), int(cy - t.height / 2)), t)


tag(300, 640, 'VOLTOU', (30, 160, 90), size=78, rot=2)
tag(965, 640, 'FICOU DE FORA', (229, 60, 60), size=62, rot=-2)
d = ImageDraw.Draw(im)
d.ellipse((530, 40, 760, 270), fill=YELLOW, outline=(0, 0, 0), width=8)
d.text((645, 100), 'R$', font=font(46, 'DBlack'), fill=(20, 20, 20), anchor='mm')
d.text((645, 162), '110', font=font(92, 'DBlack'), fill=(20, 20, 20), anchor='mm')
d.text((645, 224), 'MIL', font=font(42, 'DBlack'), fill=(20, 20, 20), anchor='mm')
import os; os.makedirs('build/ep07', exist_ok=True)
im.save('build/ep07/thumb.jpg', quality=92)
