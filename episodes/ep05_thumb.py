"""Thumbnail alternativa do ep03: cena ilustrada com contraste (sem plano x com plano)."""
import sys; sys.path.insert(0, '.')
from engine.base import *
from PIL import Image, ImageDraw
TW, TH = 1280, 720
src = Image.open('media/ep05/img/cena_min.jpg').convert('RGB')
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


tag(1030, 78, 'JÁ TEM DONO', (229, 60, 60), size=56, rot=-3)
tag(250, 78, 'AUMENTO', (30, 160, 90), size=56, rot=3)
# selo central
d = ImageDraw.Draw(im)
d.ellipse((560, 22, 720, 182), fill=YELLOW, outline=(0, 0, 0), width=7)
d.text((640, 78), 'R$', font=font(36, 'DBlack'), fill=(20, 20, 20), anchor='mm')
d.text((640, 122), '1.743', font=font(46, 'DBlack'), fill=(20, 20, 20), anchor='mm')
im.save('build/ep05/thumb.jpg', quality=92)
