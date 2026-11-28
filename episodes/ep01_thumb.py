import sys; sys.path.insert(0,'.')
from engine.base import *
from PIL import Image, ImageDraw, ImageFilter
TW, TH = 1280, 720
im = Image.new('RGB', (TW, TH), DARK)
# elétrico chinês ao fundo, desfocado
bg = Image.new('RGB', (TW, TH), DARK); bd = ImageDraw.Draw(bg)
car(bd, 640, 470, 640, (70, 130, 185), kind='hatch')
bg = bg.filter(ImageFilter.GaussianBlur(10))
im.paste(bg)
d = ImageDraw.Draw(im)
# carro comum em primeiro plano
car(d, 40, 690, 760, (168, 170, 176), kind='suv')
# etiqueta de preço
d.rounded_rectangle((560, 120, 1240, 420), 30, fill=CREAM)
d.text((600, 150), 'Fipe', font=font(54, 'Bold'), fill=MUTED_L)
d.text((600, 210), 'R$ 100 mil', font=font(92, 'DBlack'), fill=MUTED_L)
d.line([(590, 268), (1080, 258)], fill=RED, width=14)
d.text((600, 310), 'R$ 90 mil', font=font(92, 'DBlack'), fill=RED)
# título
d.rounded_rectangle((40, 30, 520, 130), 20, fill=RED)
d.text((280, 80), 'NÃO CONFIE', font=font(60, 'DBlack'), fill=CREAM, anchor='mm')
d.text((40, 150), 'NA FIPE', font=font(120, 'DBlack'), fill=YELLOW)
im.save('build/ep01/thumb.jpg', quality=92)
