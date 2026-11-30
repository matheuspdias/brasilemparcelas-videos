import sys; sys.path.insert(0, '.')
from engine.base import *
from episodes.ep01_cortes import vcanvas
im, d = vcanvas(DARK)
# tudo dentro da faixa central 3:4 (y 240–1680), que é o recorte da grade do perfil
d.text((540, 380), 'CARRO DE', font=font(96, 'DBlack'), fill=CREAM, anchor='mm')
d.text((540, 530), 'R$ 100 MIL', font=font(150, 'DBlack'), fill=CREAM, anchor='mm')
d.text((540, 660), 'FINANCIADO', font=font(96, 'DBlack'), fill=MUTED, anchor='mm')
car(d, 150, 1060, 780, (168, 170, 176), kind='suv')
rrect(d, (90, 1150, 990, 1470), 40, fill=RED)
d.text((540, 1230), 'CUSTA', font=font(80, 'DBlack'), fill=CREAM, anchor='mm')
d.text((540, 1370), 'R$ 157 MIL', font=font(150, 'DBlack'), fill=YELLOW, anchor='mm', stroke_width=4, stroke_fill=(120, 20, 25))
d.text((540, 1580), 'a conta completa', font=font(56, 'Bold'), fill=CREAM, anchor='mm')
im.save('build/curtos/cortes/capa_carro100mil.jpg', quality=92)
