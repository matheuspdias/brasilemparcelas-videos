"""Capas do TikTok dos cortes do ep04."""
import sys; sys.path.insert(0, '.')
from engine.base import *
from episodes.ep01_cortes import vcanvas
from episodes.ep02_capas import big
OUT = 'build/capas/'

im, d = vcanvas(DARK)
big(d, 420, 'PIS', 220, YELLOW)
big(d, 600, 'ESQUECIDO', 120, CREAM)
rrect(d, (90, 720, 990, 1100), 40, fill=DARK2)
big(d, 860, 'R$ 304 mi', 150, GREEN)
d.text((540, 1020), 'esperando 276 mil pessoas', font=font(52, 'Bold'), fill=CREAM, anchor='mm')
rrect(d, (190, 1180, 890, 1400), 40, fill=RED)
big(d, 1290, 'ATÉ 28/12', 110, CREAM)
im.save(OUT + 'capa_pis.jpg', quality=92)

im, d = vcanvas(DARK)
big(d, 420, 'DINHEIRO', 150, CREAM)
big(d, 570, 'ESQUECIDO', 150, YELLOW)
rrect(d, (90, 720, 990, 1100), 40, fill=DARK2)
big(d, 860, 'R$ 6 bi', 190, GREEN)
d.text((540, 1030), 'parados em bancos', font=font(56, 'Bold'), fill=CREAM, anchor='mm')
d.text((540, 1280), 'veja em 2 minutos', font=font(64, 'ExtraBold'), fill=YELLOW, anchor='mm')
d.text((540, 1370), 'se tem no seu CPF', font=font(64, 'ExtraBold'), fill=YELLOW, anchor='mm')
im.save(OUT + 'capa_valores.jpg', quality=92)

im, d = vcanvas(DARK)
big(d, 400, 'GOLPE', 200, RED)
big(d, 560, 'DO PIS', 140, CREAM)
rrect(d, (140, 700, 940, 1150), 40, fill=(230, 234, 238))
d.text((190, 760), 'SMS', font=font(44, 'Bold'), fill=MUTED_L, anchor='lm')
for k, ln in enumerate(['Seu PIS foi liberado!', 'Saque agora:', 'bit.ly/pis-agora']):
    d.text((190, 850 + k * 80), ln, font=font(56, 'ExtraBold'), fill=INK if k < 2 else (40, 90, 200), anchor='lm')
cross(d, (540, 1300), 90, RED, width=26)
d.text((540, 1470), 'não clique', font=font(70, 'DBlack'), fill=YELLOW, anchor='mm')
im.save(OUT + 'capa_golpe.jpg', quality=92)
