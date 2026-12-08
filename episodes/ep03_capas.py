"""Capas do TikTok dos cortes do ep03."""
import sys; sys.path.insert(0, '.')
from engine.base import *
from episodes.ep01_cortes import vcanvas
from episodes.ep02_capas import big
OUT = 'build/capas/'

im, d = vcanvas(DARK)
car(d, 190, 330, 700, CREAM, kind='hatch')
big(d, 820, 'IPVA', 170, CREAM)
rrect(d, (90, 940, 990, 1300), 40, fill=DARK2)
d.text((300, 1030), 'à vista', font=font(56, 'Bold'), fill=MUTED, anchor='mm')
d.text((300, 1160), 'R$ 72', font=font(110, 'DBlack'), fill=GREEN, anchor='mm')
d.text((780, 1030), 'parcelado', font=font(56, 'Bold'), fill=MUTED, anchor='mm')
d.text((780, 1160), 'R$ 40', font=font(110, 'DBlack'), fill=CREAM, anchor='mm')
d.text((540, 1420), 'fiz a conta pra você', font=font(60, 'ExtraBold'), fill=YELLOW, anchor='mm')
im.save(OUT + 'capa_avista.jpg', quality=92)

im, d = vcanvas(DARK)
big(d, 420, 'PAGAR SÓ', 140, CREAM)
big(d, 570, 'O MÍNIMO?', 140, CREAM)
rrect(d, (90, 720, 990, 1160), 40, fill=RED)
big(d, 900, '446%', 230, CREAM)
d.text((540, 1070), 'de juros ao ano', font=font(60, 'Bold'), fill=CREAM, anchor='mm')
d.text((540, 1320), 'assiste antes da fatura', font=font(60, 'ExtraBold'), fill=YELLOW, anchor='mm')
im.save(OUT + 'capa_rotativo13.jpg', quality=92)

im, d = vcanvas(DARK)
big(d, 400, 'SEU 13º', 170, CREAM)
big(d, 560, 'NA ORDEM CERTA', 96, YELLOW)
for i, (s, col) in enumerate([('1  Dívida cara', RED), ('2  Impostos', (196, 140, 10)), ('3  Escola', (60, 110, 200)), ('4  Reserva', GREEN_D)]):
    y = 700 + i * 180
    rrect(d, (140, y, 940, y + 150), 30, fill=col)
    d.text((540, y + 75), s, font=font(72, 'DBlack'), fill=CREAM, anchor='mm')
im.save(OUT + 'capa_ordem13.jpg', quality=92)
