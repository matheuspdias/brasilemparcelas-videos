"""Thumbnail do ep06: Diego entrega a chave (financiou 60x) x você (à vista)."""
import sys; sys.path.insert(0, '.')
from engine.base import *
from PIL import Image, ImageDraw
TW, TH = 1280, 720
src = Image.open('media/ep06/img/porta.jpg').convert('RGB')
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


tag(300, 640, 'FINANCIOU 60x', (229, 60, 60), size=54, rot=2)
tag(1040, 560, 'À VISTA', (30, 160, 90), size=64, rot=-3)
d = ImageDraw.Draw(im)
d.ellipse((1040, 60, 1220, 240), fill=YELLOW, outline=(0, 0, 0), width=7)
d.text((1130, 125), '3 ANOS', font=font(40, 'DBlack'), fill=(20, 20, 20), anchor='mm')
d.text((1130, 178), 'DEPOIS', font=font(34, 'DBlack'), fill=(20, 20, 20), anchor='mm')
import os; os.makedirs('build/ep06', exist_ok=True)
im.save('build/ep06/thumb.jpg', quality=92)
