"""Capas do TikTok dos cortes do ep02 (1080x1920; texto na faixa central 3:4)."""
import sys; sys.path.insert(0, '.')
from engine.base import *
from episodes.ep01_cortes import vcanvas
OUT = 'build/capas/'
import os; os.makedirs(OUT, exist_ok=True)


def big(d, y, s, size, col, stroke=None):
    d.text((540, y), s, font=font(size, 'DBlack'), fill=col, anchor='mm',
           **({'stroke_width': 4, 'stroke_fill': stroke} if stroke else {}))


# serviços
im, d = vcanvas(DARK)
photo(im, 'media/ep02/img/manicure_0.jpg', (60, 250, 1020, 790), radius=36)
big(d, 900, 'SALÃO, ACADEMIA,', 84, CREAM)
big(d, 1010, 'CONTADOR...', 110, CREAM)
rrect(d, (90, 1110, 990, 1430), 40, fill=RED)
big(d, 1200, 'MAIS CAROS', 110, CREAM)
big(d, 1340, 'EM JANEIRO?', 96, YELLOW, (120, 20, 25))
d.text((540, 1560), 'a reforma chegou nos serviços', font=font(50, 'Bold'), fill=CREAM, anchor='mm')
im.save(OUT + 'capa_servicos.jpg', quality=92)

# cashback
im, d = vcanvas(DARK)
big(d, 420, 'IMPOSTO', 150, CREAM)
big(d, 570, 'DE VOLTA', 150, YELLOW)
rrect(d, (90, 720, 990, 1100), 40, fill=DARK2)
big(d, 850, '27,7 mi', 160, GREEN)
d.text((540, 1000), 'de famílias em 2027', font=font(56, 'Bold'), fill=CREAM, anchor='mm')
rrect(d, (90, 1180, 990, 1420), 40, fill=YELLOW)
big(d, 1300, 'VOCÊ ESTÁ NA LISTA?', 72, DARK)
d.text((540, 1550), 'veja como receber', font=font(56, 'Bold'), fill=CREAM, anchor='mm')
im.save(OUT + 'capa_cashback.jpg', quality=92)

# imposto do pecado
im, d = vcanvas(DARK)
big(d, 400, 'IMPOSTO', 140, CREAM)
big(d, 550, 'DO PECADO', 140, RED)
for i, (lab, v) in enumerate([('Cerveja', '4,2%'), ('Refri', '2,6%'), ('Carro', '6,3%'), ('Cigarro', '66,7%')]):
    x, y = 90 + (i % 2) * 460, 700 + (i // 2) * 300
    rrect(d, (x, y, x + 440, y + 270), 34, fill=DARK2)
    d.text((x + 220, y + 80), lab, font=font(56, 'Bold'), fill=MUTED, anchor='mm')
    d.text((x + 220, y + 185), v, font=font(110, 'DBlack'), fill=YELLOW, anchor='mm')
d.text((540, 1370), 'começa em fevereiro', font=font(64, 'ExtraBold'), fill=CREAM, anchor='mm')
d.text((540, 1460), 'mas tem um detalhe', font=font(56, 'Bold'), fill=YELLOW, anchor='mm')
im.save(OUT + 'capa_pecado.jpg', quality=92)
