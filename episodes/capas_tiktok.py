"""Capas do TikTok (1080x1920; texto na faixa central 3:4, y 240–1680)."""
import sys; sys.path.insert(0, '.')
from engine.base import *
from episodes.ep01_cortes import vcanvas
from episodes.curtos_cortes import cartao
OUT = 'build/capas/'
import os; os.makedirs(OUT, exist_ok=True)


def big(d, y, s, size, col, stroke=None):
    d.text((540, y), s, font=font(size, 'DBlack'), fill=col, anchor='mm',
           **({'stroke_width': 4, 'stroke_fill': stroke} if stroke else {}))


# rotativo
im, d = vcanvas(DARK)
big(d, 380, 'R$ 1.000', 170, CREAM)
big(d, 520, 'NO ROTATIVO', 100, MUTED)
cartao(d, 540, 820, 600, 1, DARK)
rrect(d, (90, 1110, 990, 1430), 40, fill=RED)
big(d, 1190, 'VIRA', 80, CREAM)
big(d, 1330, 'QUANTO?', 150, YELLOW, (120, 20, 25))
d.text((540, 1550), 'a resposta assusta', font=font(56, 'Bold'), fill=CREAM, anchor='mm')
im.save(OUT + 'capa_rotativo.jpg', quality=92)

# fipe (corte 1)
im, d = vcanvas(DARK)
photo(im, 'media/ep01/img/compass_0.jpg', (60, 250, 1020, 790), radius=36)
big(d, 900, 'NÃO CONFIE', 110, CREAM)
big(d, 1030, 'NA FIPE', 150, YELLOW)
rrect(d, (90, 1130, 990, 1450), 40, fill=DARK2)
d.text((300, 1210), 'Fipe', font=font(56, 'Bold'), fill=MUTED, anchor='mm')
d.text((300, 1330), '−2,4%', font=font(110, 'DBlack'), fill=CREAM, anchor='mm')
d.text((780, 1210), 'Real', font=font(56, 'Bold'), fill=MUTED, anchor='mm')
d.text((780, 1330), '−9,3%', font=font(110, 'DBlack'), fill=RED, anchor='mm')
d.text((540, 1570), 'seu carro vale menos', font=font(56, 'Bold'), fill=CREAM, anchor='mm')
im.save(OUT + 'capa_fipe.jpg', quality=92)

# suv 2023 (corte 2)
im, d = vcanvas(DARK)
big(d, 370, 'COMPROU SUV', 110, CREAM)
big(d, 500, 'EM 2023?', 110, CREAM)
photo(im, 'media/ep01/img/songplus_0.jpg', (60, 600, 1020, 1120), radius=36)
rrect(d, (90, 1180, 990, 1480), 40, fill=RED)
big(d, 1250, 'PERDEU ATÉ', 76, CREAM)
big(d, 1385, '−39%', 160, YELLOW, (120, 20, 25))
d.text((540, 1580), 'veja quem mais caiu', font=font(56, 'Bold'), fill=CREAM, anchor='mm')
im.save(OUT + 'capa_suv2023.jpg', quality=92)

# armadilha (corte 3)
im, d = vcanvas(CREAM)
big(d, 370, 'A ARMADILHA', 110, INK)
big(d, 500, 'DO SEMINOVO', 110, INK)
photo(im, 'media/ep01/img/taos_3.jpg', (60, 600, 1020, 1120), radius=36, bg=CREAM)
rrect(d, (90, 1180, 990, 1480), 40, fill=RED)
big(d, 1250, 'PODE SAIR', 76, CREAM)
big(d, 1385, '+R$ 31 MIL', 130, YELLOW, (120, 20, 25))
d.text((540, 1580), 'faça essa conta antes', font=font(56, 'Bold'), fill=INK, anchor='mm')
im.save(OUT + 'capa_armadilha.jpg', quality=92)
print('ok')
