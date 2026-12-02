import sys; sys.path.insert(0, '.')
from engine.base import *
from PIL import Image, ImageDraw, ImageEnhance
TW, TH = 1280, 720
src = Image.open('media/ep02/img/manicure_0.jpg').convert('RGB')
s = max(TW / src.width, TH / src.height)
ph = src.resize((int(src.width * s), int(src.height * s)))
ox, oy = (ph.width - TW) // 2, max(0, (ph.height - TH) // 2 - 40)
im = ImageEnhance.Brightness(ph.crop((ox, oy, ox + TW, oy + TH))).enhance(.8)
d = ImageDraw.Draw(im)
d.rectangle((0, 0, TW, 170), fill=(10, 10, 10))
d.text((TW / 2, 88), 'MUDA EM JANEIRO', font=font(118, 'DBlack'), fill=YELLOW, anchor='mm')
# esquerda: PIS e COFINS riscados
d.rounded_rectangle((40, 220, 520, 560), 26, fill=CREAM)
for k, w in enumerate(['PIS', 'COFINS']):
    y = 310 + k * 150
    d.text((280, y), w, font=font(110, 'DBlack'), fill=INK, anchor='mm')
    tw = d.textlength(w, font=font(110, 'DBlack'))
    d.line((280 - tw / 2 - 20, y + 8, 280 + tw / 2 + 20, y + 8), fill=RED, width=20)
d.text((280, 610), 'ACABAM', font=font(64, 'DBlack'), fill=CREAM, anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0))
# direita: serviços sobem
d.rounded_rectangle((760, 360, 1240, 660), 26, fill=RED)
d.text((1000, 430), 'SERVIÇOS', font=font(74, 'DBlack'), fill=CREAM, anchor='mm')
d.text((1000, 560), 'CBS 11,3%', font=font(96, 'DBlack'), fill=CREAM, anchor='mm', stroke_width=3, stroke_fill=(120, 20, 25))
arrow(d, (1000, 350), (1000, 205), RED, width=40, head=80)
im.save('build/ep02/thumb.jpg', quality=92)
