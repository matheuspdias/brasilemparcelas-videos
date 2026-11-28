import sys; sys.path.insert(0,'.')
from engine.base import *
from PIL import Image, ImageDraw
TW, TH = 1280, 720
im = Image.new('RGB', (TW, TH), DARK)
# foto real em tela cheia à esquerda, escurecendo para a direita
src = Image.open('media/ep01/img/compass_0.jpg').convert('RGB')
s = TH / src.height
ph = src.resize((int(src.width * s), TH))
ph = ph.crop((0, 0, min(ph.width, 900), TH))
im.paste(ph, (0, 0))
grad = Image.new('L', (TW, TH), 0)
gd = ImageDraw.Draw(grad)
for x in range(TW):
    gd.line([(x, 0), (x, TH)], fill=int(255 * clamp((x - 420) / 380)))
im = Image.composite(Image.new('RGB', (TW, TH), DARK), im, grad)
# faixa escura no topo para o título
top = Image.new('L', (TW, TH), 0); td = ImageDraw.Draw(top)
for y in range(260):
    td.line([(0, y), (TW, y)], fill=int(210 * (1 - y / 260)))
im = Image.composite(Image.new('RGB', (TW, TH), DARK), im, top)
d = ImageDraw.Draw(im)
d.rounded_rectangle((40, 30, 520, 130), 20, fill=RED)
d.text((280, 80), 'NÃO CONFIE', font=font(60, 'DBlack'), fill=CREAM, anchor='mm')
d.text((40, 145), 'NA FIPE', font=font(124, 'DBlack'), fill=YELLOW, stroke_width=4, stroke_fill=DARK)
# etiqueta de preço
d.rounded_rectangle((760, 300, 1240, 640), 30, fill=CREAM)
d.text((800, 325), 'Fipe', font=font(50, 'Bold'), fill=MUTED_L)
d.text((800, 385), 'R$ 156 mil', font=font(80, 'DBlack'), fill=MUTED_L)
d.line([(790, 438), (1210, 428)], fill=RED, width=12)
d.text((800, 500), 'R$ 140 mil', font=font(88, 'DBlack'), fill=RED)
im.save('build/ep01/thumb.jpg', quality=92)
