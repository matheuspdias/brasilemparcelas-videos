"""Ep08 — Vale a pena comprar carro em 2027? Zero, usado ou esperar. Uma cena por fala."""
import json
from engine.base import *
from episodes.ep02_scenes import chip
from episodes.ep03_scenes import card, title, brl, WHITE
from episodes.ep06_scenes import shade, count, person, tag, kicker, lower, big, hbar, BLK
from episodes.ep07_scenes import at, pill

I8, I1, I6 = 'media/ep08/img/', 'media/ep01/img/', 'media/ep06/img/'
FALAS = json.load(open('episodes/ep08/falas.json'))
NAVY, TEAL, GOLD = (38, 58, 104), (24, 128, 120), (214, 150, 30)
CONTA = 'cálculo do canal; juros: Banco Central (out/2026); desvalorização: Guia do Auto, pela Fipe'
SIM = 'simulação da Auto Avaliar, set/2026'


_W = {}


def F(i, s, lead=.15):
    """Fração da cena em que o trecho s começa a ser falado na fala i (tempos reais das palavras)."""
    if i not in _W:
        w = json.load(open(f'media/ep08/audio/{i:03d}.words.json'))
        dur = next(float(r.split('\t')[3]) for r in open('episodes/ep08/tts.tsv') if r.split('\t')[0] == str(i))
        _W[i] = w, dur + .35
    w, D = _W[i]
    k = FALAS[i].index(s)
    n = len(FALAS[i][:k].split())
    if k and FALAS[i][k - 1] != ' ':
        n -= 1
    return max(0, (w[n][1] - lead) / D)


def bg(im, path, t, D, zoom=1.0, z=.07, top=.1, bottom=.9, start=.4):
    photo(im, path, (0, 0, W, H), radius=0, zoom=zoom + z * t / max(D, .1))
    shade(im, top, bottom, start)


def sandra(d, cx, cy, s, a=1.0, b=CREAM):
    if a > 0:  # cabelo crespo volumoso
        d.ellipse((cx - s * .78, cy - s * .95, cx + s * .78, cy + s * .5), fill=mix(b, (30, 20, 16), a))
    person(d, cx, cy, s, RED, (122, 78, 54), a, b)


def rogerio(d, cx, cy, s, a=1.0, b=CREAM):
    person(d, cx, cy, s, NAVY, (206, 158, 124), a, b, beard=True, hair=(150, 150, 150))


def camila(d, cx, cy, s, a=1.0, b=CREAM):
    if a > 0:
        d.rounded_rectangle((cx - s * .6, cy - s * .55, cx + s * .6, cy + s * .95), int(s * .5), fill=mix(b, (52, 34, 26), a))
    person(d, cx, cy, s, GOLD, (196, 140, 104), a, b, hair=(52, 34, 26))


TRIO = [(sandra, 'SANDRA', RED), (rogerio, 'ROGÉRIO', NAVY), (camila, 'CAMILA', GOLD)]


def duo(im, d, t, D, rows, a1=1, a2=1):
    """Compass x Taos lado a lado, com linhas (rotulo, esq, dir, a, corE, corD)."""
    for k, (p, n, a) in enumerate([(I1 + 'compass_0.jpg', 'Compass zero', a1), (I1 + 'taos_1.jpg', 'Taos usado', a2)]):
        x = 140 + k * 840
        photo(im, p, (x, 110, x + 800, 520), zoom=1.03 + .04 * t / D, a=a, bg=DARK)
        if a > 0:
            chip(d, (x + 24, 440), n, font(38, 'DBlack'), DARK if k == 0 else WHITE, YELLOW if k == 0 else RED, a, DARK, pad=(24, 12))
    for j, (lab, l, r, al, ar, cl, cr) in enumerate(rows):
        y = 590 + j * 125
        for k, (v, a, c) in enumerate([(l, al, cl), (r, ar, cr)]):
            x = 140 + k * 840
            text(d, (x + 10, y + 12), lab, font(36, 'Bold'), MUTED, anchor='lm', a=a, bg=DARK)
            text(d, (x + 790, y + 12), v, font(70, 'DBlack'), c, anchor='rm', a=a, bg=DARK)


CRED = 'Fotos: Alexander Migl (CC BY-SA 4.0), Wikimedia Commons'


# ---------------------------------------------------------------- abertura
def s00(t, D):
    im, d = canvas(DARK)
    a, b = ease(t, 0, .25), at(t, D, F(0, 'Um Taos'))
    duo(im, d, t, D, [('preço', 'R$ 147 mil', 'R$ 159 mil', at(t, D, F(0, 'por 147')), at(t, D, F(0, 'por 159')), GREEN, RED)], a, b)
    big(d, (W / 2, 780), 'o usado saiu mais caro que o novo', 84, YELLOW, at(t, D, F(0, 'teve carro usado')), DARK)
    big(d, (W / 2, 900), 'e em 2027?', 60, CREAM, at(t, D, F(0, 'E isso muda')), DARK, w='ExtraBold')
    photo_credit(d, CRED)
    source(d, SIM)
    return im


def s01(t, D):
    im, d = canvas(CREAM)
    title(d, 'Vale a pena comprar?', CREAM, ease(t, 0, .3))
    for k, (h, v, sub, col, f) in enumerate([('precisa do carro agora', 'SIM', 'mas compare o usado com o zero em promoção', GREEN_D, F(1, 'Se você precisa')),
                                              ('dá pra esperar um ano', '+ R$ 20 mil', 'vantagem de quem espera, no nosso exemplo', GOLD, F(1, 'Mas, se dá'))]):
        c = at(t, D, f)
        y = 250 + k * 340
        card(d, (140, y, 1780, y + 300), CREAM, c)
        text(d, (210, y + 100), h, font(58, 'DBlack'), INK, anchor='lm', a=c, bg=WHITE)
        text(d, (210, y + 200), sub, font(38, 'SemiBold'), MUTED_L, anchor='lm', a=c, bg=WHITE)
        text(d, (1710, y + 110), v, font(120, 'DBlack'), col, anchor='rm', a=at(t, D, f + (.12 if k == 0 else F(1, 'uns 20') - f)), bg=WHITE)
    brand(d, CREAM)
    return im


def s02(t, D):
    im, d = canvas(BLK)
    bg(im, I8 + 'cena.jpg', t, D, top=.05, bottom=.95, start=.45)
    d = ImageDraw.Draw(im)
    lower(d, ['Quase todo mundo espera pelo motivo errado', ('No final: 3 perguntas que decidem', YELLOW)], t, D,
          starts=[D * .03, D * F(2, 'No final')], size=74, y=800)
    brand(d, BLK)
    return im


# ---------------------------------------------------------------- zero x usado
def s03(t, D):
    im, d = canvas(BLK)
    bg(im, I6 + 'concessionaria.jpg', t, D, top=.1, bottom=.92)
    d = ImageDraw.Draw(im)
    lower(d, ['Como um carro novo sai', ('mais barato que um usado?', YELLOW)], t, D, starts=[D * .05, D * F(3, 'sai mais')], size=92, y=740,
          sub='simulação da Auto Avaliar, com vendas entre lojistas')
    brand(d, BLK)
    return im


def s04(t, D):
    im, d = canvas(DARK)
    photo(im, I1 + 'compass_0.jpg', (140, 160, 1000, 760), zoom=1.03 + .05 * t / D, a=ease(t, 0, .3))
    text(d, (140, 830), 'Compass Sport zero', font(56, 'DBlack'), CREAM, anchor='lm', a=ease(t, 0, .3), bg=DARK)
    c = at(t, D, F(4, 'preço de tabela'))
    text(d, (1080, 220), 'preço de tabela', font(42, 'Bold'), MUTED, anchor='lm', a=c, bg=DARK)
    text(d, (1080, 310), 'R$ 174 mil', font(100, 'DBlack'), CREAM, anchor='lm', a=c, bg=DARK)
    p = at(t, D, F(4, 'Com desconto'))
    if p > 0:
        d.line((1080, 315, 1080 + 510 * p, 305), fill=RED, width=12)
    c = at(t, D, F(4, 'saía por'))
    text(d, (1080, 460), 'com desconto', font(42, 'Bold'), MUTED, anchor='lm', a=c, bg=DARK)
    text(d, (1080, 560), 'R$ 147 mil', font(130, 'DBlack'), GREEN, anchor='lm', a=c, bg=DARK)
    c = at(t, D, F(4, 'São 27'))
    if c > 0:
        chip(d, (1080, 690), '− R$ 27 mil', font(64, 'DBlack'), DARK, YELLOW, c, DARK, pad=(34, 18))
    photo_credit(d, CRED)
    source(d, SIM)
    brand(d)
    return im


def s05(t, D):
    im, d = canvas(DARK)
    c = at(t, D, F(5, 'a pessoa dá'))
    e = at(t, D, F(5, 'financia'))
    duo(im, d, t, D, [('preço', 'R$ 147 mil', 'R$ 159 mil', 1, at(t, D, F(5, 'por 159')), GREEN, RED),
                      ('carro na troca', '− R$ 88 mil', '− R$ 88 mil', c, c, CREAM, CREAM)], 1, ease(t, 0, .3))
    big(d, (W / 2, 880), 'o resto é financiado', 60, YELLOW, e, DARK, w='ExtraBold')
    photo_credit(d, CRED)
    source(d, SIM)
    return im


def s06(t, D):
    im, d = canvas(DARK)
    u = F(6, 'No usado')
    duo(im, d, t, D, [('falta', 'R$ 59 mil', 'R$ 71 mil', at(t, D, .02), at(t, D, u), CREAM, CREAM),
                      ('juros', 'zero', '1,6% ao mês', at(t, D, F(6, 'em 30')), at(t, D, F(6, 'com juros')), GREEN, RED),
                      ('parcela (30x)', 'R$ 1.967', 'R$ 2.998', at(t, D, F(6, '1.967')), at(t, D, F(6, 'Dá quase')), GREEN, RED)])
    photo_credit(d, CRED)
    source(d, SIM + '; parcelas calculadas pelo canal')
    return im


def s07(t, D):
    im, d = canvas(CREAM)
    title(d, 'O total no fim', CREAM, ease(t, 0, .3))
    for i, (s, v, lab, col, f) in enumerate([('Compass zero', 147, 'R$ 147 mil', GREEN_D, F(7, 'o zero')), ('Taos usado', 178, 'R$ 178 mil', RED, F(7, 'O usado'))]):
        c = at(t, D, f, .7)
        y = 270 + i * 190
        text(d, (140, y + 70), s, font(48, 'DBlack'), INK, anchor='lm', a=c, bg=CREAM)
        hbar(d, 520, y, 1260 * v / 178, 140, col, c, CREAM)
        text(d, (560, y + 70), lab, font(66, 'DBlack'), WHITE, anchor='lm', a=c, bg=col)
    big(d, (W / 2, 780), '+ R$ 31 mil', 190, RED, at(t, D, F(7, 'São 31')), CREAM)
    big(d, (W / 2, 910), 'pra levar o carro que já teve dono', 50, INK, at(t, D, F(7, 'pra levar')), CREAM, w='ExtraBold')
    source(d, SIM, CREAM)
    brand(d, CREAM)
    return im


def s08(t, D):
    im, d = canvas(DARK)
    for i, (s, f, col) in enumerate([('são modelos diferentes', .03, MUTED), ('nem todo carro tem essa promoção', F(8, 'nem todo'), MUTED)]):
        big(d, (W / 2, 220 + i * 100), s, 56, col, at(t, D, f), DARK, w='Bold')
    c = at(t, D, F(8, 'quem compara'))
    card(d, (260, 480, 1660, 820), DARK, c, fill=RED, outline=False)
    text(d, (W / 2, 590), 'olhar só o preço da etiqueta', font(76, 'DBlack'), WHITE, anchor='mm', a=c, bg=RED)
    text(d, (W / 2, 710), 'é errar a conta', font(76, 'DBlack'), YELLOW, anchor='mm', a=at(t, D, F(8, 'erra a')), bg=RED)
    brand(d)
    return im


# ---------------------------------------------------------------- por que caiu
def s09(t, D):
    im, d = canvas(BLK)
    bg(im, I1 + 'dolphin_mini_0.jpg', t, D, top=.15, bottom=.94, start=.3)
    d = ImageDraw.Draw(im)
    lower(d, [('Marcas chinesas brigando por preço', YELLOW), 'e as outras tendo que dar desconto'], t, D,
          starts=[D * F(9, 'as marcas'), D * F(9, 'as outras')], size=78, y=800)
    photo_credit(d, credit_line('ep01', ['dolphin_mini_0.jpg']), DARK)
    brand(d, BLK)
    return im


def s10(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 200), 'desconto médio no carro novo, outubro de 2026', 54, MUTED, ease(t, 0, .3), DARK, w='Bold')
    v = count(t, D * F(10, 'chegou') - .2, D * F(10, 'chegou') + .9, 0, 8.8)
    big(d, (W / 2, 480), number(v) + '%', 330, YELLOW, at(t, D, F(10, 'desconto')), DARK)
    pill(d, 740, 'o maior em 12 meses', at(t, D, F(10, 'Foi o maior')), DARK, col=GREEN, size=56)
    source(d, 'estudo PVZ, MegaDealer')
    brand(d)
    return im


def s11(t, D):
    im, d = canvas(DARK)
    photo(im, I1 + 'corolla_1.jpg', (1040, 200, 1780, 760), zoom=1.03 + .04 * t / D, a=at(t, D, F(11, 'O Corolla')))
    title(d, 'O zero cai, o usado cai junto', DARK, ease(t, 0, .3), sub='1º semestre de 2026, negócios entre lojistas')
    c = at(t, D, F(11, 'os seminovos'))
    text(d, (140, 350), 'seminovos de até 3 anos', font(46, 'Bold'), MUTED, anchor='lm', a=c, bg=DARK)
    text(d, (140, 480), '− 9,3%', font(190, 'DBlack'), RED, anchor='lm', a=at(t, D, F(11, 'perderam')), bg=DARK)
    c = at(t, D, F(11, 'O Corolla'))
    text(d, (140, 660), 'Corolla 2025', font(46, 'Bold'), MUTED, anchor='lm', a=c, bg=DARK)
    text(d, (140, 790), '− 21%', font(190, 'DBlack'), RED, anchor='lm', a=c, bg=DARK)
    if c > .5:
        photo_credit(d, credit_line('ep01', ['corolla_1.jpg']))
    source(d, 'Auto Avaliar')
    return im


def s12(t, D):
    im, d = canvas(CREAM)
    title(d, 'A mesma queda, duas medidas', CREAM, ease(t, 0, .3))
    for i, (s, v, lab, col, f) in enumerate([('tabela Fipe', 2.4, '− 2,4%', GREEN_D, F(12, '2,4%')), ('negócio de verdade', 9.3, '− 9,3%', RED, .04)]):
        c = at(t, D, f, .6)
        y = 480 - i * 200 if i else 480
        text(d, (140, y + 65), s, font(48, 'DBlack'), INK, anchor='lm', a=c, bg=CREAM)
        hbar(d, 680, y, 1080 * v / 9.3, 130, col, c, CREAM)
        x = 720 if i else 680 + 1080 * v / 9.3 + 30
        text(d, (x, y + 65), lab, font(68, 'DBlack'), WHITE if i else INK, anchor='lm', a=c, bg=col if i else CREAM)
    pill(d, 740, 'guarda essa diferença', at(t, D, F(12, 'Guarda')), CREAM, col=INK, fg=YELLOW, size=64)
    source(d, 'Auto Avaliar, 1º semestre de 2026', CREAM)
    brand(d, CREAM)
    return im


def s13(t, D):
    im, d = canvas(DARK)
    photo(im, I8 + 'mobi_0.jpg', (140, 130, 1000, 800), zoom=1.03 + .05 * t / D, a=ease(t, 0, .3))
    c = at(t, D, F(13, 'o Mobi e'))
    text(d, (1080, 200), 'Mobi e Kwid', font(76, 'DBlack'), CREAM, anchor='lm', a=c, bg=DARK)
    text(d, (1080, 290), 'em dezembro', font(42, 'Bold'), MUTED, anchor='lm', a=c, bg=DARK)
    text(d, (1080, 420), 'R$ 69.990', font(140, 'DBlack'), GREEN, anchor='lm', a=at(t, D, F(13, 'por 69')), bg=DARK)
    c = at(t, D, F(13, 'O preço de tabela'))
    text(d, (1080, 590), 'Mobi na tabela', font(42, 'Bold'), MUTED, anchor='lm', a=c, bg=DARK)
    text(d, (1080, 680), 'R$ 86.490', font(90, 'DBlack'), CREAM, anchor='lm', a=c, bg=DARK)
    photo_credit(d, credit_line('ep08', ['mobi_0.jpg']).replace(' (talk) 21:59, 19 February 2017 (UTC)', ''))
    source(d, 'levantamento do UOL, via Diário Penedense, 11/12/2026')
    brand(d)
    return im


def s14(t, D):
    im, d = canvas(CREAM)
    title(d, 'A letra miúda', CREAM, ease(t, 0, .3))
    for k, (h, L) in enumerate([('Mobi', [('à vista', F(14, 'à vista')), ('só na cor preta', F(14, 'só na')), ('lote de 50 carros', F(14, 'num lote'))]),
                                ('Kwid', [('494 carros', F(14, '494')), ('até 31 de dezembro', F(14, 'até o fim'))])]):
        c = at(t, D, L[0][1] - .03)
        x = 140 + k * 840
        card(d, (x, 230, x + 800, 700), CREAM, c)
        text(d, (x + 60, 310), h, font(70, 'DBlack'), INK, anchor='lm', a=c, bg=WHITE)
        for i, (s, f) in enumerate(L):
            a = at(t, D, f)
            if a > 0:
                d.ellipse((x + 62, 412 + i * 95, x + 86, 436 + i * 95), fill=mix(WHITE, RED, a))
            text(d, (x + 115, 424 + i * 95), s, font(52, 'ExtraBold'), INK, anchor='lm', a=a, bg=WHITE)
    pill(d, 780, 'ligue antes e confirme se ainda vale', at(t, D, F(14, 'Antes de')), CREAM, size=54)
    source(d, 'condições divulgadas em dezembro de 2026', CREAM)
    brand(d, CREAM)
    return im


# ---------------------------------------------------------------- as três pessoas
def s15(t, D):
    im, d = canvas(CREAM)
    big(d, (W / 2, 170), 'Três pessoas, a mesma conta', 76, INK, ease(t, 0, .4), CREAM)
    for k, (fn, n, col) in enumerate(TRIO):
        c = at(t, D, F(15, 'Três') + k * .06)
        x = 400 + k * 560
        fn(d, x, 400, 110, c)
        tag(d, x, 680, n, col, c, CREAM, size=40, anchor='m')
    big(d, (W / 2 - 400, 860), 'R$ 40 mil guardados', 64, GREEN_D, at(t, D, F(15, '40 mil')), CREAM)
    big(d, (W / 2 + 400, 860), 'carro de R$ 70 mil', 64, INK, at(t, D, F(15, 'quer um')), CREAM)
    brand(d, CREAM)
    return im


def s16(t, D):
    im, d = canvas(CREAM)
    title(d, 'Cada uma escolhe um caminho', CREAM, ease(t, 0, .3))
    for k, ((fn, n, col), s, key) in enumerate(zip(TRIO, ['compra um ZERO', 'compra USADO de 1 ano', 'ESPERA 12 meses'], ['A Sandra', 'O Rogério', 'E a Camila'])):
        c = at(t, D, F(16, key))
        x = 140 + k * 560
        card(d, (x, 250, x + 520, 850), CREAM, c)
        fn(d, x + 260, 370, 90, c, WHITE)
        if c > 0:
            tag(d, x + 260, 600, n, col, c, WHITE, size=38, anchor='m')
        text(d, (x + 260, 740), s, font(40, 'DBlack'), INK, anchor='mm', a=c, bg=WHITE)
    brand(d, CREAM)
    return im


def s17(t, D):
    im, d = canvas(CREAM)
    sandra(d, 220, 170, 60, ease(t, 0, .3)); rogerio(d, 370, 170, 60, ease(t, 0, .3))
    text(d, (490, 200), 'Sandra e Rogério', font(66, 'DBlack'), INK, anchor='lm', a=ease(t, 0, .3), bg=CREAM)
    for i, (s, v, f) in enumerate([('entrada', 'R$ 40 mil', F(17, 'os 40')), ('financiado em 48x', 'R$ 30 mil', F(17, 'financiam')), ('juros', '1,97% ao mês', F(17, 'de 1,97'))]):
        c = at(t, D, f)
        y = 370 + i * 105
        text(d, (300, y), s, font(50, 'ExtraBold'), MUTED_L, anchor='lm', a=c, bg=CREAM)
        text(d, (1620, y), v, font(62, 'DBlack'), INK, anchor='rm', a=c, bg=CREAM)
    c = at(t, D, F(17, 'a parcela'))
    card(d, (300, 690, 1620, 900), CREAM, c, fill=INK, outline=False)
    text(d, (360, 795), 'parcela', font(56, 'ExtraBold'), CREAM, anchor='lm', a=c, bg=INK)
    text(d, (1560, 795), 'R$ 972', font(130, 'DBlack'), YELLOW, anchor='rm', a=c, bg=INK)
    source(d, 'taxa média para pessoa física, Banco Central, outubro de 2026; sem IOF e seguros', CREAM)
    brand(d, CREAM)
    return im


def s18(t, D):
    im, d = canvas(CREAM)
    title(d, 'Em quatro anos', CREAM, ease(t, 0, .3))
    c = at(t, D, F(18, '46.660'), .7)
    w = 1640
    a = w * 30000 / 46660
    hbar(d, 140, 330, a, 180, GREEN_D, at(t, D, .1, .6), CREAM)
    text(d, (180, 420), 'dívida: R$ 30 mil', font(58, 'DBlack'), WHITE, anchor='lm', a=at(t, D, .12), bg=GREEN_D)
    hbar(d, 148 + a, 330, w - a - 8, 180, RED, at(t, D, F(18, 'São mais'), .6), CREAM)
    text(d, (148 + a + (w - a) / 2, 420), 'juros', font(58, 'DBlack'), WHITE, anchor='mm', a=at(t, D, F(18, 'só de juros')), bg=RED)
    text(d, (140, 600), 'total pago: R$ 46.660', font(64, 'DBlack'), INK, anchor='lm', a=c, bg=CREAM)
    big(d, (W / 2, 800), 'R$ 16.660 só de juros', 130, RED, at(t, D, F(18, 'São mais')), CREAM)
    source(d, CONTA, CREAM)
    brand(d, CREAM)
    return im


def s19(t, D):
    im, d = canvas(CREAM)
    camila(d, 240, 190, 75, ease(t, 0, .3))
    text(d, (380, 200), 'Camila', font(72, 'DBlack'), INK, anchor='lm', a=ease(t, 0, .3), bg=CREAM)
    c = at(t, D, F(19, 'os 40'))
    card(d, (140, 370, 1780, 580), CREAM, c)
    text(d, (200, 475), 'no Tesouro Selic', font(56, 'ExtraBold'), INK, anchor='lm', a=c, bg=WHITE)
    text(d, (1720, 475), 'R$ 40 mil', font(100, 'DBlack'), GREEN_D, anchor='rm', a=c, bg=WHITE)
    c = at(t, D, F(19, 'todo mês'))
    card(d, (140, 620, 1780, 830), CREAM, c)
    text(d, (200, 725), 'guarda todo mês', font(56, 'ExtraBold'), INK, anchor='lm', a=c, bg=WHITE)
    text(d, (1720, 725), '+ R$ 972', font(100, 'DBlack'), GREEN_D, anchor='rm', a=at(t, D, F(19, '972')), bg=WHITE)
    source(d, 'Selic de 13,75% ao ano, dezembro de 2026', CREAM)
    brand(d, CREAM)
    return im


def s20(t, D):
    im, d = canvas(DARK)
    n = min(12, int(1 + 12 * clamp(t / 1.3)))
    for i in range(12):
        x = 160 + i * 134
        on = i < n
        rrect(d, (x, 420, x + 122, 540), 14, fill=GREEN if on else DARK2)
        text(d, (x + 61, 480), ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'][i], font(36, 'DBlack'), DARK if on else MUTED, anchor='mm')
    big(d, (W / 2, 280), 'Um ano depois', 120, YELLOW, ease(t, 0, .3), DARK)
    brand(d)
    return im


def conta(who, name, col, rows, res, src=CONTA):
    """Personagem + linhas de conta + resultado."""
    def s(t, D):
        im, d = canvas(CREAM)
        who(d, 240, 190, 75, ease(t, 0, .25))
        text(d, (380, 200), name, font(72, 'DBlack'), INK, anchor='lm', a=ease(t, 0, .25), bg=CREAM)
        for i, (lab, v, f, c0) in enumerate(rows):
            c = 1 if f is None else at(t, D, f)
            y = 400 + i * 120
            text(d, (200, y), lab, font(54, 'ExtraBold'), MUTED_L, anchor='lm', a=c, bg=CREAM)
            text(d, (1720, y), v, font(76, 'DBlack'), c0, anchor='rm', a=c, bg=CREAM)
        if res:
            lab, v, f = res
            c = at(t, D, f)
            card(d, (140, 690, 1780, 900), CREAM, c, fill=INK, outline=False)
            text(d, (200, 795), lab, font(56, 'ExtraBold'), CREAM, anchor='lm', a=c, bg=INK)
            text(d, (1720, 795), v, font(130, 'DBlack'), YELLOW, anchor='rm', a=c, bg=INK)
        source(d, src, CREAM)
        brand(d, CREAM)
        return im
    return s


def s21(t, D):
    im, d = canvas(CREAM)
    sandra(d, 240, 190, 75, ease(t, 0, .25))
    text(d, (380, 200), 'Sandra: o zero depois de um ano', font(66, 'DBlack'), INK, anchor='lm', a=ease(t, 0, .25), bg=CREAM)
    car(d, 160, 760, 760, RED, kind='suv')
    c = at(t, D, F(21, 'perde'))
    text(d, (1080, 400), 'pagou', font(44, 'Bold'), MUTED_L, anchor='lm', a=ease(t, .1, .5), bg=CREAM)
    text(d, (1720, 400), 'R$ 70 mil', font(76, 'DBlack'), INK, anchor='rm', a=ease(t, .1, .5), bg=CREAM)
    text(d, (1080, 520), '1º ano', font(44, 'Bold'), MUTED_L, anchor='lm', a=c, bg=CREAM)
    text(d, (1720, 520), '− 13%', font(100, 'DBlack'), RED, anchor='rm', a=c, bg=CREAM)
    c = at(t, D, F(21, 'O da Sandra'))
    text(d, (1080, 680), 'vale agora', font(44, 'Bold'), MUTED_L, anchor='lm', a=c, bg=CREAM)
    text(d, (1720, 770), 'R$ 60.900', font(120, 'DBlack'), INK, anchor='rm', a=c, bg=CREAM)
    source(d, 'perda típica na Fipe de outubro de 2026, Guia do Auto', CREAM)
    brand(d, CREAM)
    return im


s22 = conta(sandra, 'Sandra (zero)', RED, [('o carro vale', 'R$ 60.900', None, INK), ('ainda deve', '− R$ 24.900', F(22, 'ainda deve'), RED)],
            ('se vender e quitar', 'R$ 36 mil', F(22, 'Se vendesse')))
s23 = conta(rogerio, 'Rogério (usado de 1 ano)', NAVY, [('o carro vale', 'R$ 64.400', F(23, 'O carro dele'), INK), ('ainda deve', '− R$ 24.900', F(23, 'Tirando'), RED)],
            ('se vender e quitar', 'R$ 39.500', F(23, 'sobram')), src=CONTA + '; 2º ano: − 8%')
s24 = conta(camila, 'Camila (esperou)', GOLD, [('40 mil com rendimento', 'R$ 44.500', .12, INK), ('12 meses guardando R$ 972', '+ R$ 12.200', .24, INK)],
            ('na conta, já sem o IR', 'R$ 56.700', F(24, 'mais de 56')), src='cálculo do canal; Tesouro Selic a 13,75% ao ano, com imposto de renda descontado')


def s25(t, D):
    im, d = canvas(DARK)
    title(d, 'O mesmo carro, um ano depois', DARK, ease(t, 0, .3))
    car(d, 160, 620, 640, RED, kind='suv')
    text(d, (480, 725), 'custa R$ 60.900', font(64, 'DBlack'), CREAM, anchor='mm', a=at(t, D, F(25, 'custa')), bg=DARK)
    c = at(t, D, F(25, 'Faltam'))
    camila(d, 1050, 310, 65, c, DARK)
    text(d, (1170, 300), 'faltam uns', font(44, 'Bold'), MUTED, anchor='lm', a=c, bg=DARK)
    text(d, (1170, 390), 'R$ 4 mil', font(120, 'DBlack'), GREEN, anchor='lm', a=c, bg=DARK)
    c = at(t, D, F(25, 'E a Sandra ainda'))
    sandra(d, 1050, 610, 65, c, DARK)
    text(d, (1170, 600), 'faltam', font(44, 'Bold'), MUTED, anchor='lm', a=c, bg=DARK)
    text(d, (1170, 690), '36 parcelas', font(110, 'DBlack'), RED, anchor='lm', a=c, bg=DARK)
    pill(d, 860, 'Camila compra à vista', at(t, D, F(25, 'à vista')), DARK, col=GREEN, size=50)
    brand(d)
    return im


def s26(t, D):
    im, d = canvas(CREAM)
    title(d, 'O que cada um tem depois de um ano', CREAM, ease(t, 0, .3))
    for i, ((fn, n, col), v, lab) in enumerate(zip(TRIO, [36.0, 39.5, 56.7], ['R$ 36 mil', 'R$ 39.500', 'R$ 56.700'])):
        c = ease(t, .15 + i * .3, .8 + i * .3)
        y = 240 + i * 145
        text(d, (140, y + 55), n, font(44, 'DBlack'), INK, anchor='lm', a=c, bg=CREAM)
        hbar(d, 430, y, 1350 * v / 56.7, 110, col, c, CREAM)
        text(d, (465, y + 55), lab, font(56, 'DBlack'), WHITE, anchor='lm', a=c, bg=col)
    big(d, (W / 2, 760), '+ R$ 20 mil pra quem esperou', 96, GREEN_D, at(t, D, F(26, 'passa de')), CREAM)
    big(d, (W / 2, 890), 'sem contar seguro, IPVA e manutenção', 50, INK, at(t, D, F(26, 'E eu nem')), CREAM, w='ExtraBold')
    source(d, CONTA, CREAM)
    brand(d, CREAM)
    return im


def s27(t, D):
    im, d = canvas(DARK)
    title(d, 'O outro lado', DARK, ease(t, 0, .3))
    c = at(t, D, F(27, 'A Sandra'))
    car(d, 200, 620, 680, RED, kind='suv')
    text(d, (540, 745), '12 meses de carro', font(56, 'DBlack'), GREEN, anchor='mm', a=c, bg=DARK)
    c = at(t, D, F(27, 'A Camila'))
    camila(d, 1400, 400, 110, c, DARK)
    text(d, (1400, 745), 'sem carro', font(56, 'DBlack'), RED, anchor='mm', a=c, bg=DARK)
    brand(d)
    return im


def s28(t, D):
    im, d = canvas(CREAM)
    big(d, (W / 2, 200), 'R$ 20 mil ÷ 12 meses', 80, INK, ease(t, 0, .3), CREAM)
    big(d, (W / 2, 410), 'R$ 1.700 por mês', 170, GREEN_D, at(t, D, F(28, 'dá uns')), CREAM)
    c = at(t, D, F(28, 'Se ficar'))
    card(d, (200, 580, 1720, 870), CREAM, c, fill=INK, outline=False)
    text(d, (W / 2, 665), 'ficar sem carro custa mais que isso?', font(60, 'DBlack'), CREAM, anchor='mm', a=c, bg=INK)
    text(d, (W / 2, 780), 'aí esperar não compensa', font(66, 'DBlack'), YELLOW, anchor='mm', a=at(t, D, F(28, 'a vantagem')), bg=INK)
    source(d, CONTA, CREAM)
    brand(d, CREAM)
    return im


# ---------------------------------------------------------------- motivos errados
def s29(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 330), 'Os dois motivos errados', 110, CREAM, ease(t, 0, .3), DARK)
    big(d, (W / 2, 580), '1. o imposto novo', 130, YELLOW, at(t, D, F(29, 'O primeiro')), DARK)
    brand(d)
    return im


def s30(t, D):
    im, d = canvas(BLK)
    bg(im, 'media/ep02/img/congresso_0.jpg', t, D, top=.45, bottom=.92, start=.1)
    d = ImageDraw.Draw(im)
    a = ease(t, 0, .3)
    text(d, (140, 200), 'previsto para 1º de março de 2027', font(50, 'Bold'), WHITE, anchor='lm', a=a, bg=BLK)
    text(d, (140, 330), 'IPI', font(150, 'DBlack'), WHITE, anchor='lm', a=at(t, D, F(30, 'no lugar')), bg=BLK)
    p = at(t, D, F(30, 'no lugar'))
    if p > 0:
        d.line((130, 335, 130 + 270 * p, 325), fill=RED, width=14)
        arrow(d, (440, 330), (560, 330), YELLOW, width=14, head=40, prog=p)
    text(d, (610, 330), 'Imposto Seletivo', font(130, 'DBlack'), YELLOW, anchor='lm', a=at(t, D, F(30, 'Imposto Seletivo')), bg=BLK)
    lower(d, ['"Compra agora, porque vai subir"', ('Calma.', YELLOW)], t, D, starts=[D * F(30, 'compra agora'), D * F(30, 'calma')], size=84, y=740)
    photo_credit(d, credit_line('ep02', ['congresso_0.jpg']), DARK)
    return im


def s31(t, D):
    im, d = canvas(CREAM)
    title(d, 'Carro flex de potência média', CREAM, ease(t, 0, .3))
    for k, (h, v, f, col) in enumerate([('IPI hoje', '6,3%', F(31, 'de 6,3'), INK), ('Imposto Seletivo', '7,6%', F(31, '7,6'), RED)]):
        c = at(t, D, f)
        x = 140 + k * 840
        card(d, (x, 230, x + 800, 520), CREAM, c)
        text(d, (x + 400, 300), h, font(46, 'Bold'), MUTED_L, anchor='mm', a=c, bg=WHITE)
        text(d, (x + 400, 420), v, font(140, 'DBlack'), col, anchor='mm', a=c, bg=WHITE)
    text(d, (W / 2, 610), 'alíquota maior, cobrada sobre um valor menor', font(52, 'ExtraBold'), INK, anchor='mm', a=at(t, D, F(31, 'Só que')), bg=CREAM)
    pill(d, 740, 'em reais, na média: igual', at(t, D, F(31, 'Em reais')), CREAM, col=GREEN_D, fg=WHITE, size=72)
    source(d, 'O Tempo; flex de 98 a 116 cv', CREAM)
    brand(d, CREAM)
    return im


def s32(t, D):
    im, d = canvas(BLK)
    bg(im, 'media/ep02/img/congresso_2.jpg', t, D, top=.15, bottom=.94, start=.3)
    d = ImageDraw.Draw(im)
    lower(d, ['Pode variar de um modelo pra outro', ('mas não é motivo pra antecipar a compra', YELLOW)], t, D,
          starts=[D * .03, D * F(32, 'não há')], size=74, y=770, sub='Senado Verifica, serviço de checagem do Senado')
    photo_credit(d, credit_line('ep02', ['congresso_2.jpg']), DARK)
    brand(d, BLK)
    return im


def s33(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 190), '2. esperar os juros caírem', 96, YELLOW, ease(t, 0, .3), DARK)
    for k, (h, v, f, col) in enumerate([('Selic hoje', '13,75%', F(33, 'A Selic'), CREAM), ('mercado espera, fim de 2027', '12,75%', F(33, 'o mercado'), GREEN)]):
        c = at(t, D, f)
        x = 160 + k * 820
        card(d, (x, 340, x + 780, 760), DARK, c, fill=DARK2, outline=False)
        text(d, (x + 390, 440), h, font(46, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK2)
        text(d, (x + 390, 600), v, font(170, 'DBlack'), col, anchor='mm', a=c, bg=DARK2)
    source(d, 'Copom de 9/12/2026 e Boletim Focus de 21/12/2026')
    brand(d)
    return im


def s34(t, D):
    im, d = canvas(CREAM)
    title(d, 'A parcela da Sandra com 1 ponto a menos', CREAM, ease(t, 0, .3))
    big(d, (560, 380), 'R$ 972', 130, INK, ease(t, .1, .5), CREAM)
    p = at(t, D, F(34, 'a parcela'))
    if p > 0:
        arrow(d, (860, 380), (1060, 380), GREEN_D, width=16, head=46, prog=p)
    big(d, (1370, 380), 'R$ 959', 130, GREEN_D, p, CREAM)
    big(d, (W / 2, 660), '− R$ 13 por mês', 170, RED, at(t, D, F(34, 'uns 13')), CREAM)
    big(d, (W / 2, 840), 'não vale um ano de espera', 60, INK, at(t, D, F(34, 'Não vale')), CREAM, w='ExtraBold')
    source(d, 'cálculo do canal: R$ 30 mil em 48x', CREAM)
    brand(d, CREAM)
    return im


def s35(t, D):
    im, d = canvas(DARK)
    title(d, 'O que muda a parcela é a entrada', DARK, ease(t, 0, .3))
    for i, (e, v, lab, col, f) in enumerate([('entrada de R$ 40 mil', 972, 'R$ 972', RED, .12), ('entrada de R$ 55 mil', 486, 'R$ 486', GREEN, F(35, 'Com 55'))]):
        c = at(t, D, f, .7)
        y = 270 + i * 230
        text(d, (140, y), e, font(48, 'ExtraBold'), CREAM, anchor='lm', a=c, bg=DARK)
        hbar(d, 140, y + 40, 1640 * v / 972, 130, col, c, DARK)
        text(d, (180, y + 105), lab, font(76, 'DBlack'), WHITE if i == 0 else DARK, anchor='lm', a=c, bg=col)
    big(d, (W / 2, 850), 'METADE', 150, YELLOW, at(t, D, F(35, 'Metade'), .25), DARK)
    source(d, 'cálculo do canal: carro de R$ 70 mil, 48x, 1,97% ao mês')
    brand(d)
    return im


# ---------------------------------------------------------------- troca
def s36(t, D):
    im, d = canvas(CREAM)
    title(d, 'A armadilha da troca', CREAM, ease(t, 0, .3))
    for k, (h, v, f, col, cc, kind) in enumerate([('desconto no novo', '− R$ 10 mil', F(36, 'a loja te'), GREEN_D, RED, 'suv'),
                                                  ('seu usado, abaixo da Fipe', '− R$ 10 mil', F(36, 'E ela'), RED, (130, 136, 142), 'hatch')]):
        c = at(t, D, f)
        x = 140 + k * 840
        card(d, (x, 250, x + 800, 860), CREAM, c)
        if c > .3:
            car(d, x + 150, 570, 500, mix(WHITE, cc, c), kind=kind)
        text(d, (x + 400, 670), h, font(46, 'Bold'), MUTED_L, anchor='mm', a=c, bg=WHITE)
        text(d, (x + 400, 770), v, font(100, 'DBlack'), col, anchor='mm', a=c, bg=WHITE)
    brand(d, CREAM)
    return im


def s37(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 180), 'Negocie separado', 110, YELLOW, at(t, D, F(37, 'negocia')), DARK)
    for i, (s, f) in enumerate([('feche o preço do carro novo', F(37, 'Primeiro')), ('só depois fale do seu usado', F(37, 'Só depois')), ('leve proposta de outros 2 lugares', F(37, 'com proposta'))]):
        c = at(t, D, f)
        y = 330 + i * 180
        card(d, (140, y, 1780, y + 150), DARK, c, fill=DARK2, outline=False)
        if c > 0:
            d.ellipse((185, y + 30, 275, y + 120), fill=mix(DARK2, YELLOW, c))
        text(d, (230, y + 75), str(i + 1), font(54, 'DBlack'), DARK, anchor='mm', a=c, bg=YELLOW)
        text(d, (330, y + 75), s, font(60, 'ExtraBold'), CREAM, anchor='lm', a=c, bg=DARK2)
    brand(d)
    return im


def s38(t, D):
    im, d = canvas(CREAM)
    big(d, (W / 2, 190), 'Oferta de taxa zero?', 100, INK, ease(t, 0, .3), CREAM)
    c = at(t, D, F(38, 'quanto custa'))
    card(d, (200, 330, 1720, 570), CREAM, c, fill=INK, outline=False)
    text(d, (W / 2, 450), '"Quanto custa esse carro à vista?"', font(78, 'DBlack'), YELLOW, anchor='mm', a=c, bg=INK)
    c = at(t, D, F(38, 'Se à vista'))
    text(d, (W / 2, 690), 'mais barato à vista?', font(62, 'ExtraBold'), INK, anchor='mm', a=c, bg=CREAM)
    big(d, (W / 2, 820), 'o juro está dentro do preço', 92, RED, at(t, D, F(38, 'o juro')), CREAM)
    brand(d, CREAM)
    return im


# ---------------------------------------------------------------- três perguntas
def perg(n, q, extra, fq, fe, col=GREEN):
    def s(t, D):
        im, d = canvas(DARK)
        text(d, (140, 130), 'As três perguntas', font(48, 'Bold'), MUTED, a=ease(t, 0, .3), bg=DARK)
        a = at(t, D, fq)
        if a > 0:
            d.ellipse((140, 290, 380, 530), fill=mix(DARK, YELLOW, a))
        text(d, (260, 408), str(n), font(170, 'DBlack'), DARK, anchor='mm', a=a, bg=YELLOW)
        for i, l in enumerate(q):
            text(d, (450, 350 + i * 110), l, font(82, 'DBlack'), CREAM, anchor='lm', a=a, bg=DARK)
        c = at(t, D, fe)
        card(d, (140, 680, 1780, 880), DARK, c, fill=col, outline=False)
        text(d, (W / 2, 780), extra, font(66, 'DBlack'), DARK if col != RED else WHITE, anchor='mm', a=c, bg=col)
        brand(d)
        return im
    return s


s39 = perg(1, ['Quanto me custa, por mês,', 'ficar um ano sem o carro?'], 'abaixo de R$ 1.700, esperar ganha', F(39, 'Um: '), F(39, 'No nosso'))
s40 = perg(2, ['Qual é o total final,', 'com juros, de cada um?'], 'compare o total, não a parcela', .02, F(40, 'Compara'), YELLOW)
s41 = perg(3, ['Depois da entrada,', 'sobra uma reserva?'], 'sem reserva, o conserto vai pro cartão', .02, F(41, 'Se os 40'), RED)


# ---------------------------------------------------------------- opinião
def s42(t, D):
    im, d = canvas(BLK)
    bg(im, I8 + 'cena.jpg', t, D, zoom=1.1, top=.2, bottom=.95, start=.35)
    d = ImageDraw.Draw(im)
    kicker(d, 'A OPINIÃO DO CANAL', t, .1)
    lower(d, [('Se eu pudesse esperar, esperaria', YELLOW), 'quem compra zero paga a maior parte da queda'], t, D,
          starts=[D * F(42, 'Se eu'), D * F(42, 'quem compra')], size=74, y=800)
    brand(d, BLK)
    return im


def s43(t, D):
    im, d = canvas(CREAM)
    title(d, 'Se eu precisasse do carro', CREAM, ease(t, 0, .3))
    for i, (s, f) in enumerate([('usado de 1 a 3 anos', F(43, 'compraria')), ('a maior entrada possível', F(43, 'com a maior'))]):
        c = at(t, D, f)
        y = 320 + i * 130
        if c > 0:
            check(d, (200, y), 40, mix(CREAM, GREEN_D, c), width=13)
        text(d, (290, y), s, font(72, 'DBlack'), INK, anchor='lm', a=c, bg=CREAM)
    c = at(t, D, F(43, 'Zero, só'))
    card(d, (140, 600, 1780, 870), CREAM, c, fill=INK, outline=False)
    text(d, (W / 2, 680), 'zero, só com as duas coisas juntas:', font(48, 'Bold'), MUTED, anchor='mm', a=c, bg=INK)
    text(d, (W / 2, 785), 'desconto grande + taxa zero', font(82, 'DBlack'), YELLOW, anchor='mm', a=at(t, D, F(43, 'desconto grande')), bg=INK)
    brand(d, CREAM)
    return im


def s44(t, D):
    im, d = canvas(DARK)
    for k, (fn, n, col) in enumerate(TRIO):
        c = ease(t, .2 + k * .3, .6 + k * .3)
        x = 230 + k * 300
        fn(d, x, 330, 80, c, DARK)
        tag(d, x, 530, n, col, c, DARK, anchor='m')
    text(d, (530, 720), 'Qual deles é você?', font(66, 'DBlack'), YELLOW, anchor='mm', a=ease(t, .1, .5), bg=DARK)
    text(d, (530, 810), 'conta nos comentários', font(42, 'Medium'), MUTED, anchor='mm', a=at(t, D, F(44, 'Me conta')), bg=DARK)
    # espaço à direita para o vídeo na tela final
    a = at(t, D, F(44, 'E se está'))
    if a > 0:
        rrect(d, (1080, 210, 1800, 615), 26, fill=mix(DARK, DARK2, a), outline=mix(DARK, YELLOW, a), width=6)
    text(d, (1440, 380), 'Carro de R$ 75 mil', font(56, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK2)
    text(d, (1440, 460), 'saiu por R$ 125 mil', font(56, 'DBlack'), YELLOW, anchor='mm', a=a, bg=DARK2)
    text(d, (1440, 670), 'assista em seguida', font(42, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK)
    c = at(t, D, F(44, 'Se inscreve'))
    if c > 0:
        rrect(d, (1240, 760, 1640, 850), 45, fill=mix(DARK, RED, c))
    text(d, (1440, 805), 'INSCREVA-SE', font(44, 'DBlack'), CREAM, anchor='mm', a=c, bg=RED)
    return im


SCENES = [globals()[f's{i:02d}'] for i in range(45)]
