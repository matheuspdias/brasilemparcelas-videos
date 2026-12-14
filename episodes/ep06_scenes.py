"""Ep06 — Mesmo salário, mesma rua: a história do Diego. Uma cena por fala."""
from PIL import Image
from engine.base import *
from episodes.ep02_scenes import chip
from episodes.ep03_scenes import card, title, brl, WHITE

IMG = 'media/ep06/img/'
BLK = (10, 14, 12)
SHIRT_D = (178, 42, 46)     # polo do Diego
SHIRT_V = (38, 58, 104)     # camiseta de você
SKIN_D = (170, 112, 78)
SKIN_V = (196, 140, 104)
NAVY = (38, 58, 104)

# ---------------------------------------------------------------- helpers

_grad = {}


def shade(im, top=.18, bottom=.88, start=.35):
    key = (top, bottom, start)
    if key not in _grad:
        m = Image.new('L', (1, H))
        for y in range(H):
            k = clamp((y / H - start) / (1 - start))
            m.putpixel((0, y), int(255 * (top + (bottom - top) * k)))
        _grad[key] = m.resize((W, H))
    im.paste(BLK, (0, 0, W, H), _grad[key])


def bgphoto(im, name, t, D, zoom=1.0, z=.07, top=.18, bottom=.88, start=.35):
    photo(im, IMG + name, (0, 0, W, H), radius=0, zoom=zoom + z * t / max(D, .1))
    shade(im, top, bottom, start)


def count(t, t0, t1, v0, v1):
    return v0 + (v1 - v0) * ease(t, t0, t1)


def person(d, cx, cy, s, shirt, skin, a=1.0, bg=CREAM, beard=False, hair=(34, 26, 22)):
    """Busto simples: cabeça + ombros. cy = centro da cabeça."""
    if a <= 0:
        return
    m = lambda c: mix(bg, c, a)
    d.rounded_rectangle((cx - s * .95, cy + s * .55, cx + s * .95, cy + s * 2.1), int(s * .6), fill=m(shirt))
    d.rectangle((cx - s * .18, cy + s * .3, cx + s * .18, cy + s * .7), fill=m(skin))
    d.ellipse((cx - s * .45, cy - s * .55, cx + s * .45, cy + s * .5), fill=m(skin))
    d.chord((cx - s * .48, cy - s * .62, cx + s * .48, cy + s * .2), 180, 360, fill=m(hair))
    if beard:
        d.chord((cx - s * .45, cy - s * .2, cx + s * .45, cy + s * .5), 20, 160, fill=m(mix(skin, hair, .75)))


def diego(d, cx, cy, s, a=1.0, bg=CREAM):
    person(d, cx, cy, s, SHIRT_D, SKIN_D, a, bg, beard=True)


def voce(d, cx, cy, s, a=1.0, bg=CREAM):
    person(d, cx, cy, s, SHIRT_V, SKIN_V, a, bg, hair=(92, 62, 40))


def tag(d, x, y, s, col, a, bg, size=34, anchor='l'):
    return chip(d, (x, y), s, font(size, 'DBlack'), WHITE, col, a, bg, pad=(26, 12), anchor=anchor)


def kicker(d, s, t, t0=0, bg=BLK, col=YELLOW, x=140, y=110):
    a = ease(t, t0, t0 + .4)
    if a > 0:
        chip(d, (x, y), s, font(34, 'DBlack'), DARK, col, a, bg, pad=(26, 12))


def lower(d, lines, t, D, starts=None, size=62, y=None, bg=BLK, col=WHITE, sub=None):
    """Texto grande no rodapé de uma foto, uma linha por vez."""
    n = len(lines)
    starts = starts or [D * (.05 + .22 * i) for i in range(n)]
    y = y or (H - 130 - (n - 1) * (size + 18) - (60 if sub else 0))
    for i, s in enumerate(lines):
        a = ease(t, starts[i], starts[i] + .45)
        dy = 18 * (1 - a)
        c = col if not isinstance(s, tuple) else s[1]
        s = s if not isinstance(s, tuple) else s[0]
        text(d, (140, y + i * (size + 18) + dy), s, font(size, 'DBlack'), c, a=a, bg=bg)
    if sub:
        a = ease(t, D * .6, D * .6 + .4)
        text(d, (140, y + n * (size + 18) + 10), sub, font(36, 'SemiBold'), MUTED, a=a, bg=bg)


def big(d, xy, s, size, col, a, bg, anchor='mm', w='DBlack'):
    text(d, xy, s, font(size, w), col, anchor=anchor, a=a, bg=bg)


def hbar(d, x, y, w, h, col, prog, bg, r=14):
    if prog <= 0:
        return
    rrect(d, (x, y, x + max(w * prog, 2 * r), y + h), r, fill=col)


def chapter(name, sub, photo_name=None):
    def s(t, D):
        im, d = canvas(DARK)
        if photo_name:
            bgphoto(im, photo_name, t, D, top=.55, bottom=.85, start=0)
            d = ImageDraw.Draw(im)
            bg = BLK
        else:
            bg = DARK
        a = ease(t, 0, .5)
        big(d, (W / 2, 470 + 20 * (1 - a)), name, 170, YELLOW, a, bg)
        big(d, (W / 2, 620), sub, 54, WHITE, ease(t, .4, .9), bg, w='ExtraBold')
        brand(d)
        return im
    return s


# ---------------------------------------------------------------- 0–4  abertura

def s00(t, D):  # Diego na porta
    im, d = canvas(BLK)
    bgphoto(im, 'porta.jpg', t, D, zoom=1.04, z=.09, top=.05, bottom=.8, start=.5)
    d = ImageDraw.Draw(im)
    kicker(d, 'TERÇA-FEIRA, 7H', t, .2)
    lower(d, ['Ele quer vender o carro.', ('Pra você. À vista.', YELLOW)], t, D, starts=[D * .3, D * .6])
    brand(d, BLK)
    return im


def s01(t, D):  # mesma vida
    im, d = canvas(CREAM)
    a = ease(t, 0, .5)
    diego(d, 520, 330, 120, a)
    voce(d, 1400, 330, 120, ease(t, .2, .7))
    tag(d, 520, 640, 'DIEGO', RED, a, CREAM, anchor='m')
    tag(d, 1400, 640, 'VOCÊ', NAVY, ease(t, .2, .7), CREAM, anchor='m')
    items = ['mesma idade', 'mesma empresa', 'R$ 5.200 por mês', 'mesma rua, mesmo aluguel']
    # lista central
    for i, s in enumerate(items):
        c = ease(t, D * (.12 + i * .17), D * (.12 + i * .17) + .4)
        x = [560, 1360][i % 2]
        y = 780 + (i // 2) * 110
        chip(d, (x, y), s, font(42, 'ExtraBold'), INK, WHITE, c, CREAM, anchor='m', pad=(34, 16))
    brand(d, CREAM)
    return im


def s02(t, D):  # carro zero x ônibus (rua)
    im, d = canvas(BLK)
    bgphoto(im, 'rua.jpg', t, D, zoom=1.03, z=.06, top=.05, bottom=.85, start=.45)
    d = ImageDraw.Draw(im)
    kicker(d, 'TRÊS ANOS ATRÁS', t, .2)
    lower(d, [('Ele: carro zero.', WHITE), ('Você: ônibus.', WHITE), ('Hoje, quem tem o dinheiro é você.', YELLOW)], t, D,
          starts=[D * .1, D * .25, D * .55], size=56)
    brand(d, BLK)
    return im


def s03(t, D):  # nenhum real a menos
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    text(d, (W / 2, 330), 'diferença de salário em 36 meses', font(50, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK)
    big(d, (W / 2, 500), 'R$ 0', 220, CREAM, ease(t, .2, .6), DARK)
    big(d, (W / 2, 780), 'Então o que aconteceu?', 72, YELLOW, ease(t, D * .55, D * .55 + .4), DARK)
    brand(d)
    return im


def s04(t, D):  # promessa
    im, d = canvas(DARK)
    title(d, 'Nesse vídeo', DARK, ease(t, 0, .4))
    rows = [('1', 'Os juros de verdade do Brasil de hoje', .1), ('2', 'Como dois salários iguais se separaram', .3),
            ('3', 'No final: as 3 regras que salvariam o Diego', .62)]
    for i, (n, s, f) in enumerate(rows):
        c = ease(t, D * f, D * f + .45)
        y = 300 + i * 200
        card(d, (140, y, 1780, y + 160), DARK, c, fill=DARK2, outline=False)
        rrect(d, (180, y + 35, 270, y + 125), 45, fill=mix(DARK2, YELLOW if i == 2 else GREEN, c))
        big(d, (225, y + 80), n, 56, DARK, c, YELLOW if i == 2 else GREEN)
        text(d, (320, y + 80), s, font(54, 'ExtraBold'), CREAM, anchor='lm', a=c, bg=DARK2)
    brand(d)
    return im


# ---------------------------------------------------------------- 5–9  celular

s05 = chapter('ANO 1', 'primeiro salário cheio, a mesma loja', 'loja_celular.jpg')


def price_card(d, x, y, c, bg, head, val, sub, col):
    card(d, (x, y, x + 700, y + 430), bg, c)
    text(d, (x + 350, y + 80), head, font(40, 'Bold'), MUTED_L, anchor='mm', a=c, bg=WHITE)
    text(d, (x + 350, y + 200), val, font(110, 'DBlack'), col, anchor='mm', a=c, bg=WHITE)
    text(d, (x + 350, y + 320), sub, font(42, 'ExtraBold'), INK, anchor='mm', a=c, bg=WHITE)


def s06(t, D):  # Diego: 12x de 400
    im, d = canvas(CREAM)
    title(d, 'O celular novo', CREAM, ease(t, 0, .4))
    diego(d, 360, 470, 110, ease(t, .1, .5))
    tag(d, 360, 760, 'DIEGO', RED, ease(t, .1, .5), CREAM, anchor='m')
    c = ease(t, D * .1, D * .1 + .45)
    price_card(d, 700, 300, c, CREAM, 'R$ 4.800 em', '12 × R$ 400', '"sem juros"', RED)
    e = ease(t, D * .45, D * .45 + .4)
    chip(d, (1050, 800), '"400 por mês cabe tranquilo"', font(44, 'ExtraBold'), WHITE, RED, e, CREAM, anchor='m')
    brand(d, CREAM)
    return im


def s07(t, D):  # Você: Pix 4.320
    im, d = canvas(CREAM)
    title(d, 'A pergunta diferente', CREAM, ease(t, 0, .4))
    voce(d, 360, 470, 110, ease(t, .1, .5))
    tag(d, 360, 760, 'VOCÊ', NAVY, ease(t, .1, .5), CREAM, anchor='m')
    c = ease(t, D * .15, D * .15 + .45)
    price_card(d, 700, 300, c, CREAM, 'e à vista, no Pix?', 'R$ 4.320', '10% a menos', GREEN_D)
    for k in range(4):
        e = ease(t, D * (.5 + k * .1), D * (.5 + k * .1) + .3)
        x = 820 + k * 125
        rrect(d, (x, 790, x + 100, 870), 16, fill=mix(CREAM, GREEN_D if k == 3 else WHITE, e), outline=mix(CREAM, LINE, e), width=3)
        text(d, (x + 50, 830), f'{k + 1}º', font(34, 'DBlack'), WHITE if k == 3 else INK, anchor='mm', a=e,
             bg=GREEN_D if k == 3 else WHITE)
    text(d, (1350, 830), 'guarda e volta', font(40, 'ExtraBold'), GREEN_D, anchor='lm', a=ease(t, D * .85, D * .85 + .3), bg=CREAM)
    brand(d, CREAM)
    return im


def s08(t, D):  # sem juros tem juros
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    big(d, (W / 2, 330), 'mesmo produto: R$ 4.320 ou R$ 4.800', 52, MUTED, a, DARK, w='Bold')
    c = ease(t, D * .3, D * .3 + .4)
    big(d, (W / 2, 520), '"SEM JUROS"', 150, CREAM, c, DARK)
    p = ease(t, D * .55, D * .55 + .5)
    if p > 0:
        d.line((440, 530, 440 + 1040 * p, 510), fill=RED, width=22)
    big(d, (W / 2, 760), 'tem juros escondidos no desconto', 60, YELLOW, ease(t, D * .7, D * .7 + .4), DARK, w='ExtraBold')
    brand(d)
    return im


def s09(t, D):  # ~26% ao ano
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    big(d, (W / 2, 260), 'abrir mão de 10% pra pagar em 12x', 52, MUTED, a, DARK, w='Bold')
    big(d, (W / 2, 330), 'é como pegar um empréstimo a', 52, MUTED, a, DARK, w='Bold')
    v = count(t, .3, 1.4, 0, 26)
    big(d, (W / 2, 520), f'≈ {v:.0f}% ao ano', 170, YELLOW, ease(t, .3, .6), DARK)
    e = ease(t, D * .55, D * .55 + .4)
    rrect(d, (560, 700, 1360, 800), 50, fill=mix(DARK, DARK2, e))
    big(d, (W / 2, 750), 'guarda esse número', 50, CREAM, e, DARK2, w='ExtraBold')
    source(d, 'cálculo do canal; estudo ValorFinal (10% em 10x ≈ 33% a.a.)')
    brand(d)
    return im


# ---------------------------------------------------------------- 10–17  carro

def s10(t, D):  # concessionária
    im, d = canvas(BLK)
    bgphoto(im, 'concessionaria.jpg', t, D, top=.12, bottom=.88, start=.3)
    d = ImageDraw.Draw(im)
    kicker(d, 'SEIS MESES DEPOIS', t, .2)
    c = ease(t, D * .15, D * .15 + .4)
    chip(d, (140, 190), 'carro popular zero: R$ 75 mil · entrada R$ 5 mil', font(40, 'ExtraBold'), INK, WHITE, c, BLK, pad=(28, 14))
    lower(d, ['"Quanto você consegue', 'pagar por mês?"'], t, D, starts=[D * .55, D * .62], size=72, col=YELLOW)
    photo_credit(d, 'Foto: Vitaly Gariev / Unsplash', BLK)
    brand(d, BLK)
    return im


def s11(t, D):  # 60x de 2 mil
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    car(d, 220 + 120 * ease(t, D * .6, D), 820, 620, (200, 206, 214), kind='hatch')
    big(d, (1260, 330), '60 ×', 120, INK, a, CREAM)
    big(d, (1260, 500), 'R$ 2.000', 150, RED, ease(t, .25, .6), CREAM)
    e = ease(t, D * .35, D * .35 + .4)
    chip(d, (1260, 640), 'assinado', font(44, 'DBlack'), WHITE, GREEN_D, e, CREAM, anchor='m')
    text(d, (1260, 780), 'e foto no grupo da família', font(44, 'ExtraBold'), MUTED_L, anchor='mm', a=ease(t, D * .55, D * .55 + .4), bg=CREAM)
    brand(d, CREAM)
    return im


def s12(t, D):  # rotina com carro, carona, inveja
    im, d = canvas(CREAM)
    title(d, 'As primeiras semanas', CREAM, ease(t, 0, .4))
    items = ['chega antes no trabalho', 'volta mais cedo', 'leva a mãe no mercado', 'te oferece carona']
    for i, s in enumerate(items):
        c = ease(t, D * (.08 + i * .13), D * (.08 + i * .13) + .4)
        y = 290 + i * 120
        rrect(d, (140, y, 980, y + 96), 48, fill=mix(CREAM, WHITE, c), outline=mix(CREAM, LINE, c), width=3)
        text(d, (190, y + 48), s, font(44, 'ExtraBold'), INK, anchor='lm', a=c, bg=WHITE)
    car(d, 1120 + 160 * ease(t, 0, D), 620, 600, (200, 206, 214), kind='hatch')
    e = ease(t, D * .68, D * .68 + .4)
    voce(d, 1460, 760, 70, e)
    chip(d, (1460, 950), 'você: uma pontinha de inveja', font(40, 'DBlack'), WHITE, NAVY, e, CREAM, anchor='m')
    brand(d, CREAM)
    return im


def s13(t, D):  # 26,4% BC
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    big(d, (W / 2, 260), 'financiamento de carro no Brasil', 54, MUTED, a, DARK, w='Bold')
    big(d, (W / 2, 450), '26,4% ao ano', 180, RED, ease(t, .25, .6), DARK)
    e = ease(t, D * .55, D * .55 + .4)
    rrect(d, (520, 640, 1400, 760), 60, fill=mix(DARK, YELLOW, e))
    big(d, (W / 2, 700), 'o mesmo número do celular', 54, DARK, e, YELLOW)
    source(d, 'Banco Central, taxa média para aquisição de veículos por pessoa física (ago/2026)')
    brand(d)
    return im


def s14(t, D):  # 75 mil vira 125 mil
    im, d = canvas(CREAM)
    title(d, 'Quanto o carro custa de verdade', CREAM, ease(t, 0, .4))
    x0, w = 160, 1600
    a = ease(t, D * .08, D * .08 + .7)
    text(d, (x0, 320), 'preço do carro', font(40, 'Bold'), MUTED_L, a=a, bg=CREAM)
    hbar(d, x0, 375, w * 75 / 125, 110, INK, a, CREAM)
    text(d, (x0 + 30, 430), 'R$ 75 mil', font(54, 'DBlack'), WHITE, anchor='lm', a=a, bg=INK)
    b = ease(t, D * .3, D * .3 + 1.0)
    text(d, (x0, 560), 'o que o Diego paga (entrada + 60 parcelas)', font(40, 'Bold'), MUTED_L, a=ease(t, D * .3, D * .3 + .3), bg=CREAM)
    hbar(d, x0, 615, w * 75 / 125, 110, INK, ease(t, D * .3, D * .3 + .5), CREAM)
    if b > 0:
        rrect(d, (x0 + w * 75 / 125 - 14, 615, x0 + w * 75 / 125 + w * 50 / 125 * b, 725), 14, fill=RED)
    text(d, (x0 + 30, 670), 'R$ 75 mil', font(54, 'DBlack'), WHITE, anchor='lm', a=b, bg=INK)
    text(d, (x0 + w * 75 / 125 + 30, 670), '+ R$ 50 mil de juros', font(54, 'DBlack'), WHITE, anchor='lm', a=ease(t, D * .45, D * .45 + .4), bg=RED)
    e = ease(t, D * .65, D * .65 + .4)
    text(d, (x0, 830), 'total: R$ 125 mil', font(70, 'DBlack'), RED, a=e, bg=CREAM)
    text(d, (x0 + 760, 845), '≈ 10 meses de salário só de juros', font(44, 'ExtraBold'), INK, a=e, bg=CREAM)
    source(d, 'Tabela Price a 26,4% a.a.; cálculo do canal', CREAM)
    brand(d, CREAM)
    return im


def s15(t, D):  # custo mensal real
    im, d = canvas(DARK)
    title(d, 'O carro do Diego, todo mês', DARK, ease(t, 0, .4))
    rows = [('parcela', 2000, RED), ('seguro, IPVA, combustível, manutenção', 800, YELLOW)]
    y = 330
    for i, (s, v, col) in enumerate(rows):
        c = ease(t, D * (.1 + i * .25), D * (.1 + i * .25) + .5)
        card(d, (140, y, 1780, y + 150), DARK, c, fill=DARK2, outline=False)
        text(d, (190, y + 75), s, font(48, 'ExtraBold'), CREAM, anchor='lm', a=c, bg=DARK2)
        text(d, (1730, y + 75), ('+ ' if i else '') + brl(v), font(64, 'DBlack'), col, anchor='rm', a=c, bg=DARK2)
        y += 180
    e = ease(t, D * .65, D * .65 + .4)
    d.line((140, y + 10, 1780, y + 10), fill=mix(DARK, MUTED, e), width=4)
    text(d, (190, y + 100), 'na prática', font(52, 'Bold'), MUTED, anchor='lm', a=e, bg=DARK)
    text(d, (1730, y + 100), '≈ ' + brl(count(t, D * .65, D * .65 + 1, 2000, 2800)), font(96, 'DBlack'), CREAM, anchor='rm', a=e, bg=DARK)
    source(d, 'estimativa do canal para custos de um carro popular')
    brand(d)
    return im


def s16(t, D):  # simulador: parcela grande, total pequeno
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    rrect(d, (660, 90, 1260, 1000), 50, fill=mix(CREAM, INK, a))
    rrect(d, (690, 140, 1230, 960), 30, fill=mix(CREAM, WHITE, a))
    text(d, (960, 220), 'Simulação', font(40, 'Bold'), MUTED_L, anchor='mm', a=a, bg=WHITE)
    text(d, (960, 300), '60 × de', font(44, 'Bold'), INK, anchor='mm', a=a, bg=WHITE)
    text(d, (960, 420), 'R$ 2.000', font(110, 'DBlack'), GREEN_D, anchor='mm', a=ease(t, .2, .6), bg=WHITE)
    rrect(d, (760, 540, 1160, 640), 50, fill=mix(WHITE, GREEN_D, ease(t, .3, .7)))
    text(d, (960, 590), 'CONTRATAR', font(40, 'DBlack'), WHITE, anchor='mm', a=ease(t, .3, .7), bg=GREEN_D)
    e = ease(t, D * .55, D * .55 + .3)
    text(d, (960, 880), 'valor total financiado: R$ 125.000', font(20, 'Medium'), MUTED_L, anchor='mm', a=e, bg=WHITE)
    z = ease(t, D * .65, D * .65 + .6)
    if z > 0:
        rrect(d, (100, 760, 640, 1000), 30, fill=mix(CREAM, WHITE, z), outline=mix(CREAM, RED, z), width=6)
        text(d, (370, 830), 'letra miúda:', font(36, 'Bold'), MUTED_L, anchor='mm', a=z, bg=WHITE)
        text(d, (370, 920), 'R$ 125 mil', font(80, 'DBlack'), RED, anchor='mm', a=z, bg=WHITE)
        d.line((640, 880, 800, 880), fill=mix(CREAM, RED, z), width=6)
    brand(d, CREAM)
    return im


def s17(t, D):  # guardando 2 mil -> 32 meses
    im, d = canvas(DARK)
    title(d, 'E se a parcela fosse pra você?', DARK, ease(t, 0, .4), sub='R$ 2.000 por mês rendendo 0,9% ao mês')
    p = ease(t, D * .15, D * .75)
    m = 32 * p
    v = 2000 * ((1.009 ** m - 1) / .009) if m > 0 else 0
    x0, y0, w = 160, 470, 1600
    rrect(d, (x0, y0, x0 + w, y0 + 110), 55, fill=DARK2)
    if p > 0:
        rrect(d, (x0, y0, x0 + max(110, w * min(v / 75000, 1)), y0 + 110), 55, fill=GREEN)
    text(d, (x0, y0 + 180), f'mês {m:.0f}', font(56, 'DBlack'), CREAM, a=ease(t, D * .15, D * .15 + .3), bg=DARK)
    text(d, (x0 + w, y0 + 180), brl(v), font(56, 'DBlack'), GREEN, anchor='ra', a=ease(t, D * .15, D * .15 + .3), bg=DARK)
    text(d, (x0 + w, y0 - 70), 'carro zero: R$ 75 mil', font(40, 'Bold'), MUTED, anchor='ra', a=ease(t, D * .1, D * .1 + .3), bg=DARK)
    e = ease(t, D * .8, D * .8 + .4)
    big(d, (W / 2, 900), 'em ~32 meses: o mesmo carro, à vista', 60, YELLOW, e, DARK, w='ExtraBold')
    source(d, 'cálculo do canal')
    brand(d)
    return im


# ---------------------------------------------------------------- 18–23  você

def s18(t, D):  # ônibus + Tesouro
    im, d = canvas(BLK)
    bgphoto(im, 'onibus.jpg', t, D, top=.2, bottom=.9, start=.25)
    d = ImageDraw.Draw(im)
    kicker(d, 'E VOCÊ?', t, .2)
    c = ease(t, D * .15, D * .15 + .4)
    chip(d, (140, 190), 'ônibus e aplicativo: ~R$ 500 por mês', font(40, 'ExtraBold'), INK, WHITE, c, BLK, pad=(28, 14))
    lower(d, ['Salário caiu:', ('R$ 1.300 direto pro Tesouro Selic', GREEN)], t, D, starts=[D * .45, D * .55], size=64,
          sub='antes de gastar com qualquer outra coisa')
    photo_credit(d, 'Foto: Jonathan Borba / Unsplash', BLK)
    brand(d, BLK)
    return im


def s19(t, D):  # orçamento começa pelo que guarda
    im, d = canvas(CREAM)
    title(d, 'O seu mês, na ordem', CREAM, ease(t, 0, .4), sub='não é vida de monge')
    rows = [('1º guardar', 1300, GREEN_D), ('aluguel', 1100, INK), ('mercado e contas', 1100, INK),
            ('ônibus e app', 500, INK), ('lazer, comida, viagens', 1200, YELLOW)]
    for i, (s, v, col) in enumerate(rows):
        c = ease(t, D * (.08 + i * .12), D * (.08 + i * .12) + .45)
        y = 300 + i * 120
        text(d, (160, y + 45), s, font(44, 'ExtraBold'), INK, anchor='lm', a=c, bg=CREAM)
        hbar(d, 700, y, 900 * v / 1300, 90, col, c, CREAM)
        text(d, (720, y + 45), brl(v), font(40, 'DBlack'), WHITE if col != YELLOW else INK, anchor='lm', a=c, bg=col)
    brand(d, CREAM)
    return im


def s20(t, D):  # parcela pro banco x parcela pra você
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    diego(d, 380, 300, 90, a, DARK)
    voce(d, 380, 700, 90, ease(t, D * .45, D * .45 + .4), DARK)
    p1 = ease(t, D * .15, D * .15 + .6)
    arrow(d, (560, 380), (1180, 380), RED, width=16, head=44, prog=p1)
    big(d, (1460, 380), 'BANCO', 90, RED, ease(t, D * .3, D * .3 + .3), DARK)
    p2 = ease(t, D * .55, D * .55 + .6)
    arrow(d, (560, 780), (1180, 780), GREEN, width=16, head=44, prog=p2)
    big(d, (1460, 780), 'VOCÊ', 90, GREEN, ease(t, D * .7, D * .7 + .3), DARK)
    text(d, (870, 330), 'parcela', font(40, 'Bold'), MUTED, anchor='mm', a=p1, bg=DARK)
    text(d, (870, 730), 'parcela', font(40, 'Bold'), MUTED, anchor='mm', a=p2, bg=DARK)
    brand(d)
    return im


def s21(t, D):  # 26% x 11%
    im, d = canvas(DARK)
    title(d, 'O coração da história', DARK, ease(t, 0, .4))
    bx = [(560, 'Diego paga ao banco', 26, RED, .1), (1360, 'Seu dinheiro rende', 11, GREEN, .35)]
    for x, lab, v, col, f in bx:
        c = ease(t, D * f, D * f + .8)
        h = 520 * v / 26 * c
        rrect(d, (x - 150, 900 - h, x + 150, 900), 20, fill=col)
        text(d, (x, 900 - h - 60), f'{v * c:.0f}% ao ano', font(64, 'DBlack'), col, anchor='mm', a=ease(t, D * f, D * f + .3), bg=DARK)
        text(d, (x, 960), lab, font(42, 'ExtraBold'), CREAM, anchor='mm', a=ease(t, D * f, D * f + .3), bg=DARK)
    source(d, 'BC (veículos, 26,4% a.a.); Tesouro Selic com Selic a 13,75%, após IR (estimativa)')
    brand(d)
    return im


def s22(t, D):  # Tesouro Selic explicado
    im, d = canvas(CREAM)
    title(d, 'Tesouro Selic, em 10 segundos', CREAM, ease(t, 0, .4))
    rows = [('título do governo', 'acompanha a taxa básica de juros'), ('Selic hoje', '13,75% ao ano'),
            ('começa com pouco', 'pelo app do banco ou da corretora'), ('tira quando precisar', 'liquidez diária')]
    for i, (h, s) in enumerate(rows):
        c = ease(t, D * (.08 + i * .16), D * (.08 + i * .16) + .45)
        x = 140 + (i % 2) * 840
        y = 280 + (i // 2) * 330
        card(d, (x, y, x + 800, y + 280), CREAM, c)
        text(d, (x + 50, y + 90), h, font(54, 'DBlack'), GREEN_D, anchor='lm', a=c, bg=WHITE)
        text(d, (x + 50, y + 180), s, font(40, 'SemiBold'), INK, anchor='lm', a=c, bg=WHITE)
    source(d, 'Copom (9/12/2026); Tesouro Direto', CREAM)
    brand(d, CREAM)
    return im


def s23(t, D):  # placar ano 1
    im, d = canvas(CREAM)
    title(d, 'Fim do ano 1: parece que ele está ganhando', CREAM, ease(t, 0, .4))
    for k, (who, col, items) in enumerate([('DIEGO', RED, ['carro novo', 'celular novo']),
                                            ('VOCÊ', NAVY, ['ônibus', 'celular velho'])]):
        c = ease(t, D * (.1 + k * .3), D * (.1 + k * .3) + .45)
        x = 160 + k * 820
        (diego if k == 0 else voce)(d, x + 130, 420, 85, c)
        tag(d, x + 130, 650, who, col, c, CREAM, anchor='m')
        for i, s in enumerate(items):
            text(d, (x + 300, 380 + i * 90), ('✓ ' if k == 0 else '· ') + s, font(48, 'ExtraBold'), INK, a=c, bg=CREAM)
    brand(d, CREAM)
    return im


# ---------------------------------------------------------------- 24–32  ano 2

def s24(t, D):  # ano 2 + parcelas
    im, d = canvas(BLK)
    bgphoto(im, 'sala_tv.jpg', t, D, top=.35, bottom=.9, start=.2)
    d = ImageDraw.Draw(im)
    a = ease(t, 0, .5)
    big(d, (W / 2, 300), 'ANO 2', 150, YELLOW, a, BLK)
    for i, s in enumerate(['TV 65" · 18x', 'sofá · 10x', 'viagem · 10x no cartão']):
        c = ease(t, D * (.2 + i * .15), D * (.2 + i * .15) + .4)
        chip(d, (W / 2, 470 + i * 120), s, font(50, 'DBlack'), INK, WHITE, c, BLK, anchor='m', pad=(36, 16))
    big(d, (W / 2, 900), 'cada uma, sozinha, cabe', 60, WHITE, ease(t, D * .75, D * .75 + .4), BLK, w='ExtraBold')
    photo_credit(d, 'Foto: Lukas Bato / Unsplash', BLK)
    brand(d, BLK)
    return im


def s25(t, D):  # justificativas
    im, d = canvas(CREAM)
    title(d, 'Toda compra tem uma boa justificativa', CREAM, ease(t, 0, .4))
    rows = [('TV', 'a antiga queimou'), ('Sofá', 'a casa merece'), ('Viagem', 'ninguém é de ferro')]
    for i, (h, s) in enumerate(rows):
        c = ease(t, D * (.1 + i * .17), D * (.1 + i * .17) + .4)
        y = 300 + i * 150
        text(d, (160, y + 50), h, font(60, 'DBlack'), INK, anchor='lm', a=c, bg=CREAM)
        text(d, (560, y + 50), f'"{s}"', font(52, 'SemiBold'), MUTED_L, anchor='lm', a=c, bg=CREAM)
    e = ease(t, D * .72, D * .72 + .4)
    text(d, (160, 820), 'Tudo verdade.', font(64, 'DBlack'), INK, a=e, bg=CREAM)
    text(d, (700, 820), 'E tudo parcela.', font(64, 'DBlack'), RED, a=ease(t, D * .82, D * .82 + .4), bg=CREAM)
    brand(d, CREAM)
    return im


def s26(t, D):  # 57% da renda
    im, d = canvas(DARK)
    title(d, 'As parcelas do Diego, todo mês', DARK, ease(t, 0, .4))
    parts = [('carro', 2000), ('TV', 230), ('sofá', 380), ('viagem', 350)]
    x, y0, sc = 160, 360, 1600 / 5200
    rrect(d, (160, y0, 160 + 1600, y0 + 140), 24, fill=DARK2)
    acc = 0
    for i, (s, v) in enumerate(parts):
        c = ease(t, D * (.08 + i * .12), D * (.08 + i * .12) + .4)
        if c > 0:
            x0 = 160 + acc * sc
            rrect(d, (x0, y0, x0 + v * sc * c - 4, y0 + 140), 18, fill=[RED, (214, 98, 90), (232, 130, 110), (240, 160, 130)][i])
            if v > 300:
                text(d, (x0 + 24, y0 + 70), s, font(36, 'DBlack'), WHITE, anchor='lm', a=c, bg=RED)
        acc += v
    text(d, (160, y0 + 190), 'salário: R$ 5.200', font(40, 'Bold'), MUTED, a=ease(t, .2, .5), bg=DARK)
    e = ease(t, D * .55, D * .55 + .4)
    big(d, (W / 2, 760), f'{count(t, D * .55, D * .55 + 1, 0, 57):.0f}% da renda', 150, RED, e, DARK)
    text(d, (W / 2, 900), 'antes de aluguel, mercado e luz', font(48, 'ExtraBold'), CREAM, anchor='mm', a=ease(t, D * .7, D * .7 + .4), bg=DARK)
    brand(d)
    return im


def s27(t, D):  # mês não fecha, vai pro cartão
    im, d = canvas(CREAM)
    title(d, 'O mês não fecha', CREAM, ease(t, 0, .4))
    months = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun']
    vals = [700, 500, 650, 400, 700, 550]
    for i, (m, v) in enumerate(zip(months, vals)):
        c = ease(t, D * (.08 + i * .08), D * (.08 + i * .08) + .4)
        x = 220 + i * 250
        h = 380 * v / 700 * c
        rrect(d, (x, 380, x + 150, 380 + h), 16, fill=RED)
        text(d, (x + 75, 340), m, font(40, 'Bold'), MUTED_L, anchor='mm', a=c, bg=CREAM)
        text(d, (x + 75, 400 + h + 30), f'-{v}', font(40, 'DBlack'), RED, anchor='mm', a=c, bg=CREAM)
    e = ease(t, D * .62, D * .62 + .4)
    rrect(d, (360, 880, 1560, 990), 55, fill=mix(CREAM, INK, e))
    big(d, (W / 2, 935), 'quem cobre a diferença: a hora extra', 48, YELLOW, e, INK, w='ExtraBold')
    brand(d, CREAM)
    return im


def s28(t, D):  # por fora x por dentro
    im, d = canvas(DARK)
    for k, (h, items, col) in enumerate([('POR FORA', ['carro', 'TV nova', 'foto de viagem'], GREEN),
                                          ('POR DENTRO', ['o mês depende de', 'a empresa continuar', 'pagando hora extra'], RED)]):
        c = ease(t, D * (.05 + k * .4), D * (.05 + k * .4) + .45)
        x = 140 + k * 840
        card(d, (x, 220, x + 800, 880), DARK, c, fill=DARK2, outline=False)
        text(d, (x + 60, 310), h, font(64, 'DBlack'), col, a=c, bg=DARK2)
        for i, s in enumerate(items):
            text(d, (x + 60, 450 + i * 110), s, font(54, 'ExtraBold'), CREAM, a=c, bg=DARK2)
    brand(d)
    return im


def s29(t, D):  # Peic
    im, d = canvas(CREAM)
    title(d, 'O Diego não é exceção', CREAM, ease(t, 0, .4))
    c = ease(t, D * .1, D * .1 + .5)
    big(d, (560, 470), f'{count(t, D * .1, D * .1 + 1, 0, 81.8):.1f}%'.replace('.', ','), 170, RED, c, CREAM)
    text(d, (560, 610), 'das famílias endividadas', font(44, 'ExtraBold'), INK, anchor='mm', a=c, bg=CREAM)
    text(d, (560, 665), '(novembro de 2026)', font(34, 'Medium'), MUTED_L, anchor='mm', a=c, bg=CREAM)
    e = ease(t, D * .5, D * .5 + .4)
    for i in range(10):
        x = 1150 + (i % 5) * 120
        y = 380 + (i // 5) * 170
        col = RED if i < 2 else LINE
        rrect(d, (x, y, x + 90, y + 120), 16, fill=mix(CREAM, col, e))
    text(d, (1390, 760), 'quase 2 em cada 10', font(48, 'DBlack'), RED, anchor='mm', a=e, bg=CREAM)
    text(d, (1390, 815), 'comprometem mais da metade', font(36, 'Bold'), INK, anchor='mm', a=e, bg=CREAM)
    text(d, (1390, 860), 'da renda com dívidas', font(36, 'Bold'), INK, anchor='mm', a=e, bg=CREAM)
    source(d, 'Peic/CNC (nov/2026 e out/2026)', CREAM)
    brand(d, CREAM)
    return im


def s30(t, D):  # imprevisto vira buraco
    im, d = canvas(DARK)
    big(d, (W / 2, 380), 'Ter dívida não é o problema.', 72, CREAM, ease(t, 0, .4), DARK)
    big(d, (W / 2, 540), 'Com metade da renda presa,', 72, CREAM, ease(t, D * .35, D * .35 + .4), DARK)
    big(d, (W / 2, 660), 'qualquer imprevisto vira um buraco.', 72, RED, ease(t, D * .5, D * .5 + .4), DARK)
    brand(d)
    return im


def s31(t, D):  # pão-duro, conta 30 mil
    im, d = canvas(CREAM)
    voce(d, 400, 420, 110, ease(t, 0, .4))
    c = ease(t, D * .15, D * .15 + .4)
    chip(d, (400, 760), '"o pão-duro do setor"', font(44, 'ExtraBold'), WHITE, MUTED_L, c, CREAM, anchor='m')
    e = ease(t, D * .45, D * .45 + .4)
    card(d, (820, 260, 1780, 760), CREAM, e)
    text(d, (1300, 360), 'Tesouro Selic', font(44, 'Bold'), MUTED_L, anchor='mm', a=e, bg=WHITE)
    m = count(t, D * .45, D * .95, 12, 24)
    v = 1300 * ((1.009 ** m - 1) / .009)
    text(d, (1300, 520), brl(v), font(120, 'DBlack'), GREEN_D, anchor='mm', a=e, bg=WHITE)
    text(d, (1300, 660), f'mês {m:.0f}', font(40, 'Bold'), INK, anchor='mm', a=e, bg=WHITE)
    brand(d, CREAM)
    return im


def s32(t, D):  # dentista
    im, d = canvas(CREAM)
    title(d, 'O imprevisto chega pra você primeiro', CREAM, ease(t, 0, .4))
    c = ease(t, D * .12, D * .12 + .4)
    card(d, (560, 280, 1360, 720), CREAM, c)
    text(d, (960, 370), 'tratamento no dentista', font(44, 'Bold'), MUTED_L, anchor='mm', a=c, bg=WHITE)
    text(d, (960, 500), 'R$ 2.500', font(130, 'DBlack'), INK, anchor='mm', a=c, bg=WHITE)
    e = ease(t, D * .45, D * .45 + .4)
    rrect(d, (760, 590, 1160, 680), 45, fill=mix(WHITE, GREEN_D, e))
    text(d, (960, 635), 'pago no Pix', font(42, 'DBlack'), WHITE, anchor='mm', a=e, bg=GREEN_D)
    big(d, (W / 2, 850), 'a vida segue. ninguém fica sabendo.', 54, INK, ease(t, D * .7, D * .7 + .4), CREAM, w='ExtraBold')
    brand(d, CREAM)
    return im


# ---------------------------------------------------------------- 33–42  ano 3

def s33(t, D):  # corte de hora extra
    im, d = canvas(DARK)
    big(d, (W / 2, 190), 'ANO 3', 130, YELLOW, ease(t, 0, .5), DARK)
    big(d, (W / 2, 340), 'a empresa corta as horas extras: -R$ 700', 56, CREAM, ease(t, D * .15, D * .15 + .4), DARK, w='ExtraBold')
    for k, (who, col, s) in enumerate([('VOCÊ', NAVY, 'guarda um pouco menos'), ('DIEGO', RED, 'o mês para de fechar')]):
        c = ease(t, D * (.35 + k * .25), D * (.35 + k * .25) + .4)
        x = 160 + k * 820
        card(d, (x, 470, x + 780, 860), DARK, c, fill=DARK2, outline=False)
        (voce if k == 0 else diego)(d, x + 150, 590, 70, c, DARK2)
        tag(d, x + 150, 770, who, col, c, DARK2, anchor='m')
        text(d, (x + 270, 665), s, font(40, 'ExtraBold'), GREEN if k == 0 else RED, anchor='lm', a=c, bg=DARK2)
    brand(d)
    return im


def s34(t, D):  # fatura 3 mil, paga o mínimo
    im, d = canvas(CREAM)
    c = ease(t, 0, .4)
    card(d, (560, 160, 1360, 900), CREAM, c)
    text(d, (960, 250), 'Fatura do cartão', font(44, 'Bold'), MUTED_L, anchor='mm', a=c, bg=WHITE)
    text(d, (960, 390), 'R$ 3.000', font(140, 'DBlack'), INK, anchor='mm', a=c, bg=WHITE)
    e = ease(t, D * .5, D * .5 + .4)
    rrect(d, (660, 560, 1260, 680), 60, fill=mix(WHITE, RED, e))
    text(d, (960, 620), 'pagou: o mínimo', font(52, 'DBlack'), WHITE, anchor='mm', a=e, bg=RED)
    brand(d, CREAM)
    return im


def s35(t, D):  # cozinha, botão do mínimo
    im, d = canvas(BLK)
    bgphoto(im, 'cozinha.jpg', t, D, top=.35, bottom=.75, start=0)
    d = ImageDraw.Draw(im)
    kicker(d, 'QUINTA-FEIRA À NOITE', t, .2)
    c = ease(t, D * .25, D * .25 + .5)
    x0 = 1240
    rrect(d, (x0, 150, x0 + 520, 950), 50, fill=mix(BLK, (20, 20, 22), c))
    rrect(d, (x0 + 25, 190, x0 + 495, 910), 30, fill=mix(BLK, WHITE, c))
    text(d, (x0 + 260, 280), 'Fatura', font(40, 'Bold'), MUTED_L, anchor='mm', a=c, bg=WHITE)
    text(d, (x0 + 260, 370), 'R$ 3.000,00', font(60, 'DBlack'), INK, anchor='mm', a=c, bg=WHITE)
    e = ease(t, D * .5, D * .5 + .4)
    pulse = 1 + .04 * math.sin(t * 6) * e
    bw, bh = 400 * pulse, 130 * pulse
    rrect(d, (x0 + 260 - bw / 2, 620 - bh / 2, x0 + 260 + bw / 2, 620 + bh / 2), 30, fill=mix(WHITE, RED, e))
    text(d, (x0 + 260, 600), 'PAGAR VALOR', font(38, 'DBlack'), WHITE, anchor='mm', a=e, bg=RED)
    text(d, (x0 + 260, 645), 'MÍNIMO', font(38, 'DBlack'), WHITE, anchor='mm', a=e, bg=RED)
    text(d, (x0 + 260, 780), 'pagar total', font(30, 'Medium'), MUTED_L, anchor='mm', a=c, bg=WHITE)
    lower(d, ['O botão mais fácil do mês.', ('E o mais caro.', RED)], t, D, starts=[D * .6, D * .78], size=58)
    photo_credit(d, 'Foto: Vitaly Gariev / Unsplash', BLK)
    return im


def s36(t, D):  # rotativo 446%
    im, d = canvas(DARK)
    big(d, (W / 2, 260), 'rotativo do cartão', 60, MUTED, ease(t, 0, .4), DARK, w='Bold')
    big(d, (W / 2, 460), f'{count(t, .2, 1.4, 0, 446):.0f}% ao ano', 190, RED, ease(t, .2, .5), DARK)
    e = ease(t, D * .6, D * .6 + .4)
    rrect(d, (640, 640, 1280, 750), 55, fill=mix(DARK, DARK2, e))
    big(d, (W / 2, 695), '≈ 15% ao mês', 60, CREAM, e, DARK2)
    source(d, 'Banco Central, outubro de 2026')
    brand(d)
    return im


def s37(t, D):  # teto 100%
    im, d = canvas(CREAM)
    title(d, 'O limite de 2024', CREAM, ease(t, 0, .4), sub='juros e encargos não passam do valor original da dívida')
    x0 = 160
    c = ease(t, D * .15, D * .15 + .5)
    hbar(d, x0, 420, 750, 140, INK, c, CREAM)
    text(d, (x0 + 40, 490), 'R$ 3.000 que ele não pagou', font(44, 'DBlack'), WHITE, anchor='lm', a=c, bg=INK)
    e = ease(t, D * .45, D * .45 + .9)
    if e > 0:
        rrect(d, (x0 + 736, 420, x0 + 736 + 750 * e, 560), 14, fill=RED)
        text(d, (x0 + 790, 490), '+ até R$ 3.000', font(44, 'DBlack'), WHITE, anchor='lm', a=ease(t, D * .55, D * .55 + .3), bg=RED)
    f = ease(t, D * .7, D * .7 + .4)
    text(d, (x0, 700), 'pode virar', font(52, 'Bold'), MUTED_L, a=f, bg=CREAM)
    text(d, (x0 + 300, 680), 'R$ 6.000', font(110, 'DBlack'), RED, a=f, bg=CREAM)
    source(d, 'Lei 14.690/2023 e Resolução CMN 5.112', CREAM)
    brand(d, CREAM)
    return im


def s38(t, D):  # parcela a fatura: mais um bloco
    im, d = canvas(DARK)
    title(d, 'Mais uma parcela, em cima das outras', DARK, ease(t, 0, .4))
    blocks = [('carro', RED), ('TV', (214, 98, 90)), ('sofá', (232, 130, 110)), ('viagem', (240, 160, 130)), ('FATURA PARCELADA', YELLOW)]
    for i, (s, col) in enumerate(blocks):
        st = .05 + i * .08 if i < 4 else .45
        c = ease(t, D * st, D * st + .4)
        y = 880 - i * 120 - 60 * (1 - c)
        if c > 0:
            rrect(d, (660, y, 1260, y + 105), 18, fill=mix(DARK, col, c))
            text(d, (960, y + 52), s, font(44, 'DBlack'), DARK if col == YELLOW else WHITE, anchor='mm', a=c, bg=col)
    brand(d)
    return im


def s39(t, D):  # parcelamento da fatura
    im, d = canvas(CREAM)
    title(d, 'Parcelar a fatura', CREAM, ease(t, 0, .4))
    rows = [(check, GREEN_D, 'juros menores que o rotativo'), (cross, RED, 'mas continua sendo juros'),
            (cross, RED, 'ocupa o limite do cartão')]
    for i, (fn, col, s) in enumerate(rows):
        c = ease(t, D * (.1 + i * .15), D * (.1 + i * .15) + .4)
        y = 330 + i * 150
        if c > 0:
            fn(d, (220, y), 40, mix(CREAM, col, c), width=12)
        text(d, (300, y), s, font(56, 'ExtraBold'), INK, anchor='lm', a=c, bg=CREAM)
    e = ease(t, D * .72, D * .72 + .4)
    rrect(d, (160, 800, 1760, 920), 60, fill=mix(CREAM, INK, e))
    big(d, (W / 2, 860), 'e aí o Diego faz, pela primeira vez, a conta do carro', 46, YELLOW, e, INK, w='ExtraBold')
    brand(d, CREAM)
    return im


def s40(t, D):  # 77 mil pagos, 38 mil devidos
    im, d = canvas(DARK)
    title(d, 'Depois de 36 parcelas', DARK, ease(t, 0, .4))
    for k, (lab, v, col, f) in enumerate([('já pagou (entrada + 36 parcelas)', 77, CREAM, .1), ('ainda deve ao banco', 38, RED, .45)]):
        c = ease(t, D * f, D * f + .4)
        y = 330 + k * 290
        card(d, (160, y, 1760, y + 240), DARK, c, fill=DARK2, outline=False)
        text(d, (220, y + 120), lab, font(50, 'ExtraBold'), MUTED, anchor='lm', a=c, bg=DARK2)
        text(d, (1700, y + 120), f'R$ {count(t, D * f, D * f + .9, 0, v):.0f} mil', font(110, 'DBlack'), col, anchor='rm', a=c, bg=DARK2)
    source(d, 'cálculo do canal: saldo devedor pela Tabela Price')
    brand(d)
    return im


def s41(t, D):  # dívida x valor do carro
    im, d = canvas(CREAM)
    title(d, 'A dívida cai devagar. O carro cai rápido.', CREAM, ease(t, 0, .4))
    x0, y0, w, h = 220, 900, 1450, 560
    a = ease(t, .1, .4)
    d.line((x0, y0, x0 + w, y0), fill=mix(CREAM, LINE, a), width=4)
    d.line((x0, y0, x0, y0 - h), fill=mix(CREAM, LINE, a), width=4)
    for m in (0, 12, 24, 36, 48, 60):
        text(d, (x0 + w * m / 60, y0 + 40), f'{m}', font(32, 'Bold'), MUTED_L, anchor='mm', a=a, bg=CREAM)
    text(d, (x0 + w + 30, y0 + 80), 'meses', font(30, 'Medium'), MUTED_L, anchor='lm', a=a, bg=CREAM)
    i = (1.264) ** (1 / 12) - 1
    pmt = 70000 * i / (1 - (1 + i) ** -60)
    debt = lambda m: pmt * (1 - (1 + i) ** -(60 - m)) / i if m < 60 else 0
    val = lambda m: 75000 * (1 - .12 * min(m, 12) / 12) * (.93 ** max(0, (m - 12) / 12))
    p = ease(t, D * .15, D * .75)
    for fn, col, lab in [(debt, RED, 'dívida'), (val, GREEN_D, 'valor do carro')]:
        pts = [(x0 + w * m / 60, y0 - h * fn(m) / 80000) for m in range(0, int(60 * p) + 1)]
        if len(pts) > 1:
            d.line(pts, fill=col, width=10, joint='curve')
            text(d, (pts[-1][0] - 10, pts[-1][1] - 24), lab, font(38, 'DBlack'), col, anchor='rb', a=1, bg=CREAM)
    e = ease(t, D * .8, D * .8 + .4)
    if e > 0:
        xm = x0 + w * 36 / 60
        d.line((xm, y0, xm, y0 - h), fill=mix(CREAM, INK, e), width=3)
        text(d, (xm, y0 - h - 20), 'mês 36', font(34, 'DBlack'), INK, anchor='mm', a=e, bg=CREAM)
    source(d, 'cálculo do canal; desvalorização estimada de hatch popular (NaPista/Fipe)', CREAM)
    brand(d, CREAM)
    return im


def s42(t, D):  # Fipe 56 mil
    im, d = canvas(DARK)
    car(d, 260, 820, 620, (236, 238, 240), kind='hatch')
    c = ease(t, D * .1, D * .1 + .4)
    text(d, (1500, 300), 'com 3 anos de uso', font(48, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK)
    text(d, (1500, 450), 'R$ 56 mil', font(150, 'DBlack'), CREAM, anchor='mm', a=c, bg=DARK)
    text(d, (1500, 570), 'na tabela Fipe', font(48, 'ExtraBold'), CREAM, anchor='mm', a=c, bg=DARK)
    e = ease(t, D * .5, D * .5 + .4)
    rrect(d, (1150, 680, 1850, 790), 55, fill=mix(DARK, RED, e))
    text(d, (1500, 735), '≈ -25% em 3 anos', font(52, 'DBlack'), WHITE, anchor='mm', a=e, bg=RED)
    source(d, 'NaPista: hatch popular perde 22% a 28% em 3 anos (Tabela Fipe)')
    brand(d)
    return im


# ---------------------------------------------------------------- 43–51  a venda

def s43(t, D):  # oferta na porta
    im, d = canvas(BLK)
    bgphoto(im, 'porta.jpg', t, D, zoom=1.1, z=.05, top=.1, bottom=.85, start=.4)
    d = ImageDraw.Draw(im)
    c = ease(t, D * .35, D * .35 + .45)
    card(d, (1180, 160, 1780, 560), BLK, c)
    text(d, (1480, 240), 'à vista', font(44, 'Bold'), MUTED_L, anchor='mm', a=c, bg=WHITE)
    text(d, (1480, 360), 'R$ 48 mil', font(110, 'DBlack'), GREEN_D, anchor='mm', a=c, bg=WHITE)
    text(d, (1480, 470), 'R$ 8 mil abaixo da Fipe', font(40, 'ExtraBold'), INK, anchor='mm', a=c, bg=WHITE)
    lower(d, ['Ele precisa do dinheiro rápido.'], t, D, starts=[D * .1], size=60)
    return im


def s44(t, D):  # vergonha
    im, d = canvas(BLK)
    bgphoto(im, 'porta.jpg', t, D, zoom=1.35, z=.08, top=.15, bottom=.85, start=.45)
    d = ImageDraw.Draw(im)
    lower(d, ['Ele não chega contente.', ('Chega com vergonha.', YELLOW), 'E podia ser você.'], t, D,
          starts=[D * .05, D * .3, D * .7], size=60)
    return im


def s45(t, D):  # sua conta: 55 mil
    im, d = canvas(CREAM)
    title(d, 'Você tem o dinheiro', CREAM, ease(t, 0, .4), sub='R$ 1.300 por mês, 36 meses, ~0,9% ao mês')
    x0, y0, w, h = 200, 900, 1180, 520
    p = ease(t, D * .1, D * .7)
    n = int(36 * p)
    for m in range(n + 1):
        v = 1300 * ((1.009 ** m - 1) / .009)
        ap = 1300 * m
        x = x0 + w * m / 36
        d.rectangle((x, y0 - h * v / 60000, x + w / 36 - 6, y0), fill=GREEN)
        d.rectangle((x, y0 - h * ap / 60000, x + w / 36 - 6, y0), fill=GREEN_D)
    e = ease(t, D * .55, D * .55 + .4)
    text(d, (1450, 400), 'aplicado', font(40, 'Bold'), MUTED_L, a=e, bg=CREAM)
    text(d, (1450, 450), 'R$ 46.800', font(60, 'DBlack'), GREEN_D, a=e, bg=CREAM)
    f = ease(t, D * .72, D * .72 + .4)
    text(d, (1450, 580), 'na conta', font(40, 'Bold'), MUTED_L, a=f, bg=CREAM)
    text(d, (1450, 630), '≈ R$ 55 mil', font(66, 'DBlack'), GREEN, a=f, bg=CREAM)
    source(d, 'cálculo do canal; rendimento líquido aproximado do Tesouro Selic', CREAM)
    brand(d, CREAM)
    return im


def s46(t, D):  # fluxo do dinheiro
    im, d = canvas(DARK)
    nodes = [(260, 'VOCÊ', NAVY), (800, 'DIEGO', RED), (1340, 'BANCO', MUTED_L), (1700, 'CARTÃO', MUTED_L)]
    for i, (x, s, col) in enumerate(nodes):
        c = ease(t, D * (.05 + i * .2), D * (.05 + i * .2) + .4)
        rrect(d, (x - 150, 440, x + 150, 560), 30, fill=mix(DARK, col, c))
        big(d, (x, 500), s, 44, WHITE, c, col)
    flows = [(410, 650, 'R$ 48 mil', .15), (950, 1190, 'R$ 38 mil', .38), (950, 1550, 'sobram R$ 10 mil', .6)]
    for k, (xa, xb, s, f) in enumerate(flows):
        p = ease(t, D * f, D * f + .5)
        y = 380 if k < 2 else 680
        if k == 2:
            arrow(d, (800, 560), (800, 680), YELLOW, width=10, head=28, prog=p)
            arrow(d, (800, 680), (1700, 680), YELLOW, width=10, head=28, prog=ease(t, D * f + .3, D * f + .8))
            arrow(d, (1700, 680), (1700, 570), YELLOW, width=10, head=28, prog=ease(t, D * f + .7, D * f + 1))
            text(d, (1250, 730), s, font(42, 'DBlack'), YELLOW, anchor='mm', a=p, bg=DARK)
        else:
            arrow(d, (xa, y), (xb, y), GREEN if k == 0 else CREAM, width=10, head=28, prog=p)
            text(d, ((xa + xb) / 2, y - 45), s, font(42, 'DBlack'), GREEN if k == 0 else CREAM, anchor='mm', a=p, bg=DARK)
    brand(d)
    return im


def s47(t, D):  # lado a lado (Diego)
    return side(t, D, show_v=False)


def s48(t, D):
    return side(t, D, show_v=True)


def side(t, D, show_v):
    im, d = canvas(CREAM)
    title(d, 'Três anos, lado a lado', CREAM, 1 if show_v else ease(t, 0, .4))
    rows = ['colocou', 'gastou com transporte', 'saiu com']
    dv = ['R$ 77 mil no carro', '(estava no carro)', 'quase nada, sem carro']
    vv = ['R$ 46.800 aplicados', 'R$ 18 mil', 'o carro + R$ 7 mil']
    for i, r in enumerate(rows):
        text(d, (160, 400 + i * 160), r, font(40, 'Bold'), MUTED_L, anchor='lm', a=1 if show_v else ease(t, .1, .4), bg=CREAM)
    for k, (who, col, vals, show) in enumerate([('DIEGO', RED, dv, True), ('VOCÊ', NAVY, vv, show_v)]):
        if not show:
            continue
        x = 700 + k * 560
        base = 0 if (k == 0 and show_v) else .05
        c = 1 if (k == 0 and show_v) else ease(t, D * base, D * base + .4)
        tag(d, x, 270, who, col, c, CREAM)
        for i, s in enumerate(vals):
            ci = 1 if (k == 0 and show_v) else ease(t, D * (.15 + i * .22), D * (.15 + i * .22) + .4)
            colr = (RED if i == 2 else INK) if k == 0 else (GREEN_D if i == 2 else INK)
            text(d, (x, 400 + i * 160), s, font(46, 'DBlack'), colr, anchor='lm', a=ci, bg=CREAM)
    brand(d, CREAM)
    return im


def s49(t, D):  # carona na chuva
    im, d = canvas(BLK)
    bgphoto(im, 'rua_noite.jpg', t, D, top=.25, bottom=.88, start=.3)
    d = ImageDraw.Draw(im)
    kicker(d, 'UMA SEMANA DEPOIS', t, .2)
    # chuva
    import random
    rnd = random.Random(int(t * 30))
    for _ in range(140):
        x, y = rnd.randint(0, W), rnd.randint(0, H)
        d.line((x, y, x - 8, y + 34), fill=(150, 165, 180), width=2)
    lower(d, ['O Diego no ponto de ônibus.', ('Você para o carro. O mesmo carro.', YELLOW), 'E oferece carona.'], t, D,
          starts=[D * .1, D * .35, D * .7], size=58)
    photo_credit(d, 'Foto: Shawn / Unsplash', BLK)
    return im


def s50(t, D):  # próximos 5 anos
    im, d = canvas(DARK)
    title(d, 'E daqui pra frente?', DARK, ease(t, 0, .4), sub='você guardando só R$ 1.000 por mês')
    c = ease(t, D * .15, D * .15 + .9)
    v = 7000 + (91000 - 7000) * c
    rrect(d, (260, 900 - 520 * c, 760, 900), 24, fill=GREEN)
    text(d, (510, 900 - 520 * c - 60), brl(round(v, -3)), font(64, 'DBlack'), GREEN, anchor='mm', a=ease(t, D * .15, D * .15 + .3), bg=DARK)
    text(d, (510, 960), 'você, em 5 anos', font(42, 'ExtraBold'), CREAM, anchor='mm', a=ease(t, D * .15, D * .15 + .3), bg=DARK)
    e = ease(t, D * .6, D * .6 + .4)
    rrect(d, (1160, 890, 1660, 900), 4, fill=mix(DARK, RED, e))
    text(d, (1410, 820), 'R$ 0', font(64, 'DBlack'), RED, anchor='mm', a=e, bg=DARK)
    text(d, (1410, 960), 'Diego recomeça do zero', font(42, 'ExtraBold'), CREAM, anchor='mm', a=e, bg=DARK)
    source(d, 'cálculo do canal, 0,9% ao mês')
    brand(d)
    return im


def s51(t, D):  # não é castigo
    im, d = canvas(CREAM)
    big(d, (W / 2, 360), 'Não é castigo.', 90, INK, ease(t, 0, .4), CREAM)
    big(d, (W / 2, 500), 'O Diego tem tempo.', 90, GREEN_D, ease(t, D * .2, D * .2 + .4), CREAM)
    e = ease(t, D * .6, D * .6 + .4)
    big(d, (W / 2, 700), 'ele só pagou 3 anos e dezenas de', 52, MUTED_L, e, CREAM, w='ExtraBold')
    big(d, (W / 2, 770), 'milhares de reais pra aprender', 52, MUTED_L, e, CREAM, w='ExtraBold')
    brand(d, CREAM)
    return im


# ---------------------------------------------------------------- 52–55  a lição

def s52(t, D):  # mesmo salário...
    im, d = canvas(DARK)
    for i, s in enumerate(['Mesmo salário.', 'Mesma rua.', 'Mesmos três anos.']):
        big(d, (W / 2, 260 + i * 130), s, 84, CREAM, ease(t, D * (.02 + i * .14), D * (.02 + i * .14) + .35), DARK)
    big(d, (W / 2, 800), 'A diferença foi uma pergunta.', 84, YELLOW, ease(t, D * .6, D * .6 + .4), DARK)
    brand(d)
    return im


def s53(t, D):  # as duas perguntas
    im, d = canvas(CREAM)
    for k, (who, col, q, f) in enumerate([('DIEGO', RED, '"Cabe no mês?"', .05), ('VOCÊ', NAVY, '"Quanto custa no total?"', .6)]):
        c = ease(t, D * f, D * f + .4)
        x = 160 + k * 820
        card(d, (x, 260, x + 780, 820), CREAM, c)
        (diego if k == 0 else voce)(d, x + 390, 380, 80, c, WHITE)
        tag(d, x + 390, 600, who, col, c, WHITE, anchor='m')
        text(d, (x + 390, 730), q, font(54, 'DBlack'), RED if k == 0 else GREEN_D, anchor='mm', a=c, bg=WHITE)
    e = ease(t, D * .3, D * .3 + .4)
    text(d, (570, 920), 'quase tudo cabe, dividindo por tempo suficiente', font(36, 'SemiBold'), MUTED_L, anchor='mm', a=e, bg=CREAM)
    brand(d, CREAM)
    return im


def s54(t, D):  # uma parcela razoável de cada vez
    im, d = canvas(DARK)
    title(d, 'Uma parcela razoável de cada vez', DARK, ease(t, 0, .4))
    n = int(36 * ease(t, D * .1, D * .7))
    for i in range(n):
        x = 160 + (i % 12) * 133
        y = 300 + (i // 12) * 150
        rrect(d, (x, y, x + 118, y + 130), 16, fill=[RED, (214, 98, 90), (232, 130, 110)][i % 3])
    e = ease(t, D * .75, D * .75 + .4)
    big(d, (W / 2, 880), 'não foi uma compra. foi a soma.', 64, YELLOW, e, DARK)
    brand(d)
    return im


def s55(t, D):  # a saída: entrada maior, prazo menor
    im, d = canvas(CREAM)
    title(d, 'Tinha saída, mesmo querendo o carro', CREAM, ease(t, 0, .4))
    cols = [('o que ele fez', ['entrada R$ 5 mil', '60 × R$ 2.000', 'total R$ 125 mil'], RED, .08),
            ('se tivesse esperado', ['entrada R$ 25 mil', '36 × R$ 1.950', 'total ≈ R$ 95 mil'], GREEN_D, .35)]
    for k, (h, rows, col, f) in enumerate(cols):
        c = ease(t, D * f, D * f + .4)
        x = 160 + k * 820
        card(d, (x, 260, x + 780, 760), CREAM, c)
        text(d, (x + 60, 340), h, font(44, 'DBlack'), col, anchor='lm', a=c, bg=WHITE)
        for i, s in enumerate(rows):
            text(d, (x + 60, 460 + i * 95), s, font(50, 'DBlack' if i == 2 else 'ExtraBold'), col if i == 2 else INK, anchor='lm', a=c, bg=WHITE)
    e = ease(t, D * .7, D * .7 + .4)
    rrect(d, (560, 830, 1360, 950), 60, fill=mix(CREAM, GREEN_D, e))
    big(d, (W / 2, 890), 'R$ 30 mil a menos', 60, WHITE, e, GREEN_D)
    source(d, 'cálculo do canal a 26,4% a.a.', CREAM)
    brand(d, CREAM)
    return im


# ---------------------------------------------------------------- 56–62  opinião e regras

def s56(t, D):
    im, d = canvas(DARK)
    text(d, (140, 140), 'A opinião do canal', font(48, 'Bold'), MUTED, a=ease(t, 0, .4), bg=DARK)
    text(d, (140, 230), 'Parcelar não é o problema.', font(80, 'DBlack'), CREAM, a=ease(t, .2, .6), bg=DARK)
    c = ease(t, D * .25, D * .25 + .4)
    text(d, (140, 380), 'preço à vista = parcelado? dividir sem juros pode ser a melhor escolha', font(40, 'SemiBold'), MUTED, a=c, bg=DARK)
    e = ease(t, D * .6, D * .6 + .4)
    card(d, (140, 520, 1780, 840), DARK, e, fill=DARK2, outline=False)
    text(d, (W / 2, 620), 'O problema é decidir', font(66, 'DBlack'), CREAM, anchor='mm', a=e, bg=DARK2)
    text(d, (W / 2, 730), 'pela parcela, e não pelo total.', font(66, 'DBlack'), YELLOW, anchor='mm', a=e, bg=DARK2)
    brand(d)
    return im


def rule(n, head, body, extra=None):
    def s(t, D):
        im, d = canvas(CREAM)
        text(d, (140, 110), 'As 3 regras da geladeira', font(44, 'Bold'), MUTED_L, a=ease(t, 0, .3), bg=CREAM)
        c = ease(t, .1, .5)
        ang = (-2, 1.5, -1)[n - 1]
        note = Image.new('RGBA', (1300, 620), (0, 0, 0, 0))
        nd = ImageDraw.Draw(note)
        nd.rounded_rectangle((0, 0, 1299, 619), 24, fill=(255, 236, 150, int(255 * c)))
        nd.text((70, 90), f'{n}.', font=font(90, 'DBlack'), fill=(*RED, int(255 * c)))
        nd.text((200, 100), head, font=font(62, 'DBlack'), fill=(*INK, int(255 * c)))
        y = 260
        for ln in wrap(body, font(46, 'SemiBold'), 1050):
            nd.text((200, y), ln, font=font(46, 'SemiBold'), fill=(*INK, int(255 * c)))
            y += 66
        note = note.rotate(ang, expand=True, resample=Image.BICUBIC)
        im.paste(note, (int(W / 2 - note.width / 2), 250 + int(30 * (1 - c))), note)
        d = ImageDraw.Draw(im)
        rrect(d, (W / 2 - 40, 225, W / 2 + 40, 285), 20, fill=mix(CREAM, RED, c))
        if extra:
            extra(d, t, D)
        brand(d, CREAM)
        return im
    return s


s57 = rule(1, 'Pergunte o preço à vista', 'Se tiver desconto no Pix, o "sem juros" não é sem juros.')
s58 = rule(2, 'Some as parcelas', 'Antes de aceitar uma nova. Se a soma passar de 30% do que você recebe, a compra espera.')


def s59(t, D):  # exemplo 30%
    im, d = canvas(DARK)
    title(d, 'A regra dos 30% no caso do Diego', DARK, ease(t, 0, .4))
    x0, w, sc = 160, 1600, 1600 / 3000
    c = ease(t, D * .1, D * .1 + .5)
    lim = 1560
    rrect(d, (x0, 420, x0 + w, 560), 24, fill=DARK2)
    hbar(d, x0, 420, 2000 * sc, 140, RED, ease(t, D * .3, D * .3 + .6), DARK)
    text(d, (x0 + 30, 490), 'parcela do carro: R$ 2.000', font(44, 'DBlack'), WHITE, anchor='lm', a=ease(t, D * .35, D * .35 + .3), bg=RED)
    xl = x0 + lim * sc
    d.line((xl, 360, xl, 620), fill=mix(DARK, YELLOW, c), width=8)
    text(d, (xl, 320), '30% de R$ 5.200 = R$ 1.560', font(44, 'DBlack'), YELLOW, anchor='mm', a=c, bg=DARK)
    e = ease(t, D * .65, D * .65 + .4)
    big(d, (W / 2, 780), 'só o carro já passava do limite', 64, CREAM, e, DARK, w='ExtraBold')
    big(d, (W / 2, 870), 'antes da TV, do sofá e da viagem', 48, MUTED, e, DARK, w='Bold')
    brand(d)
    return im


s60 = rule(3, 'Reserva antes do carnê', 'Uns 3 meses de gastos guardados. Assim, quando corta a hora extra, você não paga o mínimo da fatura.')


def s61(t, D):  # trocar dívida cara pela barata
    im, d = canvas(CREAM)
    title(d, 'Se hoje você é o Diego', CREAM, ease(t, 0, .4), sub='sem vergonha nenhuma: troque a dívida mais cara pela mais barata')
    rows = [('rotativo do cartão', 446, RED), ('financiamento de carro', 26.4, (214, 130, 60))]
    for i, (s, v, col) in enumerate(rows):
        c = ease(t, D * (.15 + i * .2), D * (.15 + i * .2) + .5)
        y = 380 + i * 190
        text(d, (160, y + 60), s, font(46, 'ExtraBold'), INK, anchor='lm', a=c, bg=CREAM)
        hbar(d, 800, y, 900 * min(v / 446, 1) + 60, 120, col, c, CREAM)
        text(d, (820 if v > 100 else 900 * v / 446 + 880, y + 60), f'{v:.0f}% a.a.'.replace('26% ', '26,4% ') if v < 100 else '446% a.a.', font(44, 'DBlack'),
             WHITE if v > 100 else INK, anchor='lm', a=c, bg=col if v > 100 else CREAM)
    e = ease(t, D * .65, D * .65 + .4)
    rrect(d, (160, 820, 1760, 940), 60, fill=mix(CREAM, RED, e))
    big(d, (W / 2, 880), 'o rotativo é sempre o primeiro a ser atacado', 50, WHITE, e, RED, w='ExtraBold')
    source(d, 'Banco Central', CREAM)
    brand(d, CREAM)
    return im


def s62(t, D):  # CTA
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    text(d, (560, 360), 'Você conhece um Diego?', font(60, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    text(d, (560, 460), 'Ou já foi o Diego?', font(60, 'DBlack'), YELLOW, anchor='mm', a=ease(t, D * .15, D * .15 + .4), bg=DARK)
    text(d, (560, 560), 'conta nos comentários', font(40, 'Medium'), MUTED, anchor='mm', a=ease(t, D * .2, D * .2 + .4), bg=DARK)
    draw_ring(d, (1440, 330), 70, bg=DARK)
    text(d, (1440, 470), 'Brasil em Parcelas', font(64, 'DBlack'), CREAM, anchor='mm', a=ease(t, D * .4, D * .4 + .4), bg=DARK)
    c = ease(t, D * .5, D * .5 + .4)
    rrect(d, (1240, 540, 1640, 630), 45, fill=mix(DARK, RED, c))
    text(d, (1440, 585), 'INSCREVA-SE', font(44, 'DBlack'), CREAM, anchor='mm', a=c, bg=RED)
    text(d, (1440, 700), 'toda semana, uma conta dessas', font(38, 'Medium'), MUTED, anchor='mm', a=c, bg=DARK)
    return im


SCENES = [s00, s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20,
          s21, s22, s23, s24, s25, s26, s27, s28, s29, s30, s31, s32, s33, s34, s35, s36, s37, s38, s39, s40, s41,
          s42, s43, s44, s45, s46, s47, s48, s49, s50, s51, s52, s53, s54, s55, s56, s57, s58, s59, s60, s61, s62]
