import sys; sys.path.insert(0, '.')
from engine.base import *
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
TW, TH = 1280, 720
src = Image.open('media/ep02/img/notas100.jpg').convert('RGB')
s = max(TW / src.width, TH / src.height)
im = src.resize((int(src.width * s), int(src.height * s))).crop((0, 0, TW, TH))
im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(.85)).enhance(1.15)
# escurece embaixo (gradiente) para o título
grad = Image.new('L', (1, TH))
for y in range(TH):
    grad.putpixel((0, y), int(255 * max(0, (y - 300) / 420) ** 1.2))
im = Image.composite(Image.new('RGB', (TW, TH), (8, 8, 8)), im, grad.resize((TW, TH)))
# carimbo
st = Image.new('RGBA', (900, 260), (0, 0, 0, 0))
sd = ImageDraw.Draw(st)
sd.rounded_rectangle((10, 10, 890, 250), 26, outline=(225, 30, 40, 255), width=18, fill=(255, 255, 255, 235))
sd.text((450, 132), 'NOVO IMPOSTO', font=font(104, 'DBlack'), fill=(225, 30, 40, 255), anchor='mm')
st = st.rotate(8, expand=True, resample=Image.BICUBIC)
sh = Image.new('RGBA', st.size, (0, 0, 0, 0)); sh.putalpha(st.getchannel('A').point(lambda a: a * .5))
sh = sh.filter(ImageFilter.GaussianBlur(14))
im = im.convert('RGBA')
im.alpha_composite(sh, (TW // 2 - st.width // 2 + 10, 60 + 16))
im.alpha_composite(st, (TW // 2 - st.width // 2, 60))
im = im.convert('RGB')
d = ImageDraw.Draw(im)
d.text((TW / 2, 498), 'MUDA EM JANEIRO', font=font(116, 'DBlack'), fill=(255, 255, 255), anchor='mm',
       stroke_width=6, stroke_fill=(0, 0, 0))
d.text((TW / 2, 625), 'O QUE FICA MAIS CARO', font=font(100, 'DBlack'), fill=YELLOW, anchor='mm',
       stroke_width=6, stroke_fill=(0, 0, 0))
im.save('build/ep02/thumb.jpg', quality=92)
