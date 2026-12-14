"""Capas do TikTok dos cortes do ep05."""
import sys; sys.path.insert(0, '.')
from engine.base import *
from episodes.ep01_cortes import vcanvas
from episodes.ep02_capas import big
OUT = 'build/capas/'

im, d = vcanvas(DARK)
big(d, 400, 'SALÁRIO', 170, CREAM)
big(d, 560, 'MÍNIMO 2027', 120, YELLOW)
rrect(d, (90, 700, 990, 1080), 40, fill=DARK2)
big(d, 850, 'R$ 1.743', 190, GREEN)
d.text((540, 1010), '+ R$ 122 por mês', font=font(56, 'Bold'), fill=CREAM, anchor='mm')
d.text((540, 1260), 'o que muda além', font=font(64, 'ExtraBold'), fill=YELLOW, anchor='mm')
d.text((540, 1350), 'do seu salário', font=font(64, 'ExtraBold'), fill=YELLOW, anchor='mm')
im.save(OUT + 'capa_minimo.jpg', quality=92)

im, d = vcanvas(DARK)
big(d, 420, 'MEI', 240, YELLOW)
big(d, 600, 'GUIA NOVA', 130, CREAM)
rrect(d, (90, 720, 990, 1100), 40, fill=DARK2)
big(d, 860, 'R$ 81 → 87', 140, RED)
d.text((540, 1020), 'só a parte do INSS', font=font(52, 'Bold'), fill=CREAM, anchor='mm')
rrect(d, (190, 1180, 890, 1400), 40, fill=RED)
big(d, 1290, 'JANEIRO', 120, CREAM)
im.save(OUT + 'capa_mei.jpg', quality=92)

im, d = vcanvas(DARK)
big(d, 400, 'INSS', 220, YELLOW)
big(d, 570, 'ACIMA DO MÍNIMO?', 96, CREAM)
rrect(d, (90, 700, 990, 1080), 40, fill=DARK2)
big(d, 850, 'SEM 7,5%', 170, RED)
d.text((540, 1010), 'o reajuste é outro', font=font(56, 'Bold'), fill=CREAM, anchor='mm')
d.text((540, 1270), 'entenda antes', font=font(64, 'ExtraBold'), fill=YELLOW, anchor='mm')
d.text((540, 1360), 'de fazer as contas', font=font(64, 'ExtraBold'), fill=YELLOW, anchor='mm')
im.save(OUT + 'capa_inss.jpg', quality=92)
