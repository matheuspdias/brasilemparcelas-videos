import sys; sys.path.insert(0, '.')
from engine.base import *
from PIL import Image, ImageDraw
TW, TH = 1280, 720
src = Image.open('media/ep01/img/compass_0.jpg').convert('RGB')
s = max(TW / src.width, TH / src.height)
ph = src.resize((int(src.width * s), int(src.height * s)))
ox = min((ph.width - TW) // 2 + 40, ph.width - TW)
oy = min((ph.height - TH) // 2 + 60, ph.height - TH)
im = ph.crop((ox, oy, ox + TW, oy + TH))
d = ImageDraw.Draw(im)
# faixa do título, largura total
d.rectangle((0, 0, TW, 170), fill=(10, 10, 10))
d.text((TW / 2, 88), 'NÃO CONFIE NA FIPE', font=font(116, 'DBlack'), fill=YELLOW, anchor='mm')
# seta vermelha descendo
pts = [(70, 250), (340, 440), (450, 370), (660, 540)]
d.line(pts, fill=RED, width=34, joint='curve')
arrow(d, (600, 496), (690, 562), RED, width=34, head=70)
# etiqueta do prejuízo
d.rounded_rectangle((800, 400, 1240, 630), 26, fill=RED)
d.text((1020, 455), 'NA VENDA REAL', font=font(50, 'DBlack'), fill=CREAM, anchor='mm')
d.text((1020, 560), '−9,3%', font=font(124, 'DBlack'), fill=CREAM, anchor='mm', stroke_width=3, stroke_fill=(120, 20, 25))
im.save('build/ep01/thumb_v2.jpg', quality=92)
