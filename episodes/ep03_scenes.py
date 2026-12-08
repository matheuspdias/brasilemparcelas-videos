"""Ep03 — Janeiro, o mês mais caro do ano. Uma cena por fala (índice = fala em episodes/ep03/falas.json)."""
import os
from engine.base import *
from episodes.ep02_scenes import chip, up

IMG = 'media/ep03/img/'
PICK = {'material': 'material_0', 'cartao': 'cartao_0', 'carro': 'carro_0', 'casas': 'casas_0',
        'presentes': 'presentes_0'}
WHITE = (255, 253, 247)


def ph(key):
    f = IMG + PICK.get(key, key) + '.jpg'
    return f if os.path.exists(f) else None


def pic(im, d, key, box, t, D, a=1.0, bg=DARK, radius=28):
    f = ph(key)
    if not f:
        return False
    photo(im, f, box, radius=radius, zoom=1.0 + .05 * t / max(D, .1), a=a, bg=bg)
    photo_credit(d, credit_line('ep03', [PICK[key] + '.jpg']), bg)
    return True


def brl(v, dec=0):
    s = f'{v:,.{dec}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return 'R$ ' + s


def title(d, s, bg, a=1.0, sub=None, col=None):
    text(d, (140, 110), s, font(60, 'DBlack'), col or (CREAM if bg == DARK else INK), a=a, bg=bg)
    if sub:
        text(d, (140, 185), sub, font(36, 'Medium'), MUTED if bg == DARK else MUTED_L, a=a, bg=bg)


def card(d, box, bg, c, fill=None, outline=True):
    rrect(d, (box[0], box[1] + 20 * (1 - c), box[2], box[3] + 20 * (1 - c)), 32, fill=mix(bg, fill or WHITE, c),
          outline=mix(bg, LINE, c) if outline and bg == CREAM else None, width=3)


def bill(d, x, y, w, h, lab, sub, col, c, bg):
    """Boleto estilizado."""
    rrect(d, (x, y, x + w, y + h), 22, fill=mix(bg, WHITE, c))
    rrect(d, (x, y, x + w, y + 60), 22, fill=mix(bg, col, c))
    d.rectangle((x, y + 38, x + w, y + 60), fill=mix(bg, col, c))
    text(d, (x + w / 2, y + 32), lab, font(36, 'DBlack'), CREAM, anchor='mm', a=c, bg=col)
    text(d, (x + w / 2, y + 110), sub, font(30, 'Bold'), INK, anchor='mm', a=c, bg=WHITE)
    for k in range(10):
        xx = x + 30 + k * (w - 60) / 10
        d.rectangle((xx, y + h - 70, xx + (6 if k % 3 else 12), y + h - 30), fill=mix(WHITE, INK, c))


def money(d, cx, cy, w, c, bg, label='13º'):
    for k in range(4):
        yy = cy - k * 22
        rrect(d, (cx - w / 2, yy - 60, cx + w / 2, yy + 60), 14, fill=mix(bg, (70, 160, 110) if k % 2 else GREEN, c))
    text(d, (cx, cy - 66), label, font(70, 'DBlack'), DARK, anchor='mm', a=c, bg=GREEN)


# ---------------- 1. gancho ----------------

def s00(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .5)
    rrect(d, (140, 200, 600, 720), 36, fill=mix(DARK, CREAM, a))
    rrect(d, (140, 200, 600, 310), 36, fill=mix(DARK, RED, a))
    d.rectangle((140, 280, 600, 310), fill=mix(DARK, RED, a))
    text(d, (370, 255), 'DEZEMBRO', font(48, 'DBlack'), CREAM, anchor='mm', a=a, bg=RED)
    text(d, (370, 500), '18', font(220, 'DBlack'), INK, anchor='mm', a=a, bg=CREAM)
    text(d, (370, 660), 'cai o 13º', font(44, 'Bold'), GREEN_D, anchor='mm', a=a, bg=CREAM)
    items = [('IPVA', 'janeiro', RED), ('IPTU', 'fevereiro', (196, 140, 10)), ('ESCOLA', 'matrícula', (60, 110, 200)),
             ('FATURA', 'do Natal', (150, 70, 170))]
    for i, (lab, sub, col) in enumerate(items):
        t0 = D * .22 + i * D * .12
        c = ease(t, t0, t0 + .45)
        x = 740 + i * 290 + 120 * (1 - c)
        bill(d, x, 330 + (i % 2) * 40, 250, 330, lab, sub, col, c, DARK)
    e = ease(t, D * .75, D * .75 + .4)
    text(d, (1300, 860), 'todos vencendo entre janeiro e fevereiro', font(42, 'Bold'), YELLOW, anchor='mm', a=e, bg=DARK)
    brand(d)
    return im


def s01(t, D):
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    fade = 1 - .7 * ease(t, D * .2, D * .4)
    money(d, 420, 520, 380, a * fade, CREAM)
    text(d, (420, 760), 'parece muito...', font(44, 'Bold'), MUTED_L, anchor='mm', a=a * fade, bg=CREAM)
    text(d, (420, 830), '...e some em janeiro', font(44, 'Bold'), RED, anchor='mm', a=ease(t, D * .3, D * .3 + .4), bg=CREAM)
    steps = ['O que vence', 'Quanto custa', 'Compensa pagar à vista?', 'A ordem certa do 13º']
    for i, s in enumerate(steps):
        t0 = D * .5 + i * D * .1
        c = ease(t, t0, t0 + .35)
        y = 280 + i * 150
        d.ellipse((860, y, 940, y + 80), fill=mix(CREAM, DARK, c))
        text(d, (900, y + 40), str(i + 1), font(42, 'DBlack'), CREAM, anchor='mm', a=c, bg=DARK)
        text(d, (980, y + 40), s, font(52, 'ExtraBold'), INK, anchor='lm', a=c, bg=CREAM)
    return im


# ---------------- 2. o 13º ----------------

def s02(t, D):
    im, d = canvas(DARK)
    title(d, '13º salário de 2026', DARK, ease(t, 0, .4))
    for i, (lab, dt, f0) in enumerate([('1ª parcela', '30/11', .05), ('2ª parcela', '20/12', .3)]):
        c = ease(t, D * f0, D * f0 + .45)
        x0 = 200 + i * 800
        card(d, (x0, 300, x0 + 680, 760), DARK, c, fill=DARK2, outline=False)
        text(d, (x0 + 340, 380), lab, font(50, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK2)
        text(d, (x0 + 340, 540), 'até ' + dt, font(110, 'DBlack'), CREAM, anchor='mm', a=c, bg=DARK2)
    st = ease(t, D * .55, D * .55 + .4)
    if st > 0:
        d.line((1100, 545, 1100 + 480 * st, 545), fill=RED, width=14)
        text(d, (1340, 660), 'dia 20 é domingo', font(40, 'Bold'), RED, anchor='mm', a=st, bg=DARK2)
    e = ease(t, D * .7, D * .7 + .4)
    rrect(d, (1000, 800, 1680, 940), 40, fill=mix(DARK, YELLOW, e))
    text(d, (1340, 870), 'até sexta, 18/12', font(64, 'DBlack'), DARK, anchor='mm', a=e, bg=YELLOW)
    source(d, 'CLT, via InvestNews e Times Brasil')
    return im


def s03(t, D):
    im, d = canvas(CREAM)
    title(d, 'Por que a 2ª parcela vem menor?', CREAM, ease(t, 0, .4))
    base = 860
    c1 = ease(t, .2, .9)
    rrect(d, (380, base - 480 * c1, 760, base), 24, fill=GREEN_D)
    text(d, (570, base + 50), '1ª parcela', font(42, 'Bold'), INK, anchor='mm', a=c1, bg=CREAM)
    text(d, (570, base - 480 * c1 - 50), 'metade cheia', font(38, 'Bold'), GREEN_D, anchor='mm', a=c1, bg=CREAM)
    c2 = ease(t, D * .25, D * .25 + .7)
    rrect(d, (1060, base - 480 * c2, 1440, base), 24, fill=GREEN_D)
    cut = ease(t, D * .55, D * .55 + .6)
    if cut > 0:
        hh = 160 * cut
        top = base - 480 * c2
        d.rectangle((1060, top, 1440, top + hh * .55), fill=RED)
        d.rectangle((1060, top + hh * .55, 1440, top + hh), fill=(196, 140, 10))
        text(d, (1250, top + hh * .27), 'INSS', font(36, 'DBlack'), CREAM, anchor='mm', a=cut, bg=RED)
        text(d, (1250, top + hh * .77), 'IR', font(36, 'DBlack'), CREAM, anchor='mm', a=cut, bg=(196, 140, 10))
    text(d, (1250, base + 50), '2ª parcela', font(42, 'Bold'), INK, anchor='mm', a=c2, bg=CREAM)
    text(d, (W / 2, 980), 'não é erro: os descontos ficam na 2ª', font(44, 'ExtraBold'), RED, anchor='mm',
         a=ease(t, D * .7, D * .7 + .4), bg=CREAM)
    return im


def s04(t, D):
    im, d = canvas(DARK)
    title(d, 'Imposto de Renda no 13º', DARK, ease(t, 0, .4), sub='nova regra, valendo em 2026')
    x0, x1, y = 160, 1760, 560
    def X(v):
        return x0 + (x1 - x0) * v / 9000
    p = ease(t, .3, 1.2)
    d.line((x0, y, x0 + (x1 - x0) * p, y), fill=(80, 110, 95), width=10)
    a = ease(t, D * .15, D * .15 + .5)
    rrect(d, (x0, y - 100, X(5000), y - 20), 20, fill=mix(DARK, GREEN, a))
    text(d, ((x0 + X(5000)) / 2, y - 60), 'IR zero', font(48, 'DBlack'), DARK, anchor='mm', a=a, bg=GREEN)
    b = ease(t, D * .4, D * .4 + .5)
    rrect(d, (X(5000), y - 100, X(7350), y - 20), 20, fill=mix(DARK, YELLOW, b))
    text(d, ((X(5000) + X(7350)) / 2, y - 60), 'IR menor', font(44, 'DBlack'), DARK, anchor='mm', a=b, bg=YELLOW)
    for v, f0 in [(5000, .15), (7350, .4)]:
        c = ease(t, D * f0, D * f0 + .4)
        d.line((X(v), y - 110, X(v), y + 30), fill=mix(DARK, CREAM, c), width=6)
        text(d, (X(v), y + 80), brl(v), font(44, 'ExtraBold'), CREAM, anchor='mm', a=c, bg=DARK)
    e = ease(t, D * .7, D * .7 + .4)
    text(d, (W / 2, 850), 'pra muita gente, o 13º vem mais gordo que em 2025', font(50, 'ExtraBold'), GREEN, anchor='mm',
         a=e, bg=DARK)
    source(d, 'Nova tabela do IR, via InvestNews')
    return im


def s05(t, D):
    im, d = canvas(CREAM)
    text(d, (W / 2, 200), 'O 13º de 2026, segundo o Dieese', font(50, 'SemiBold'), MUTED_L, anchor='mm', a=ease(t, 0, .4), bg=CREAM)
    for i, (big, lab, col, f0) in enumerate([('R$ 399 bi', 'na economia', GREEN_D, .25), ('99,7 mi', 'de pessoas', INK, .55)]):
        c = ease(t, D * f0, D * f0 + .5)
        cx = 520 + i * 880
        text(d, (cx, 500), big, font(170, 'DBlack'), col, anchor='mm', a=c, bg=CREAM)
        text(d, (cx, 640), lab, font(50, 'Bold'), MUTED_L, anchor='mm', a=c, bg=CREAM)
    source(d, 'Dieese, via BP Money', bg=CREAM)
    return im


def s06(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    text(d, (W / 2, 440), 'Plano antes do', font(110, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    text(d, (W / 2, 580), 'dinheiro cair', font(110, 'DBlack'), YELLOW, anchor='mm', a=ease(t, .3, .7), bg=DARK)
    brand(d)
    return im


# ---------------- 3. IPVA ----------------

def s07(t, D):
    im, d = canvas(CREAM)
    title(d, 'IPVA 2027 em São Paulo', CREAM, ease(t, 0, .4), sub='cada estado tem o seu calendário')
    days = [11, 12, 13, 14, 15, 18, 19, 20, 21, 22]
    for i, dd in enumerate(days):
        t0 = .4 + i * D * .055
        c = ease(t, t0, t0 + .3)
        x, y = 160 + (i % 5) * 330, 330 + (i // 5) * 300
        card(d, (x, y, x + 290, y + 250), CREAM, c)
        text(d, (x + 145, y + 60), f'placa final {(i + 1) % 10}', font(32, 'Bold'), MUTED_L, anchor='mm', a=c, bg=WHITE)
        text(d, (x + 145, y + 160), f'{dd}/1', font(96, 'DBlack'), RED if i in (0, 9) else INK, anchor='mm', a=c, bg=WHITE)
    source(d, 'Decreto 70.960/2026 (SP), via InvestNews e Portal do Trânsito', bg=CREAM)
    return im


def s08(t, D):
    im, d = canvas(DARK)
    title(d, 'As três opções', DARK, ease(t, 0, .4))
    opts = [('À vista em janeiro', '−3%', 'com desconto', GREEN, .05), ('À vista em fevereiro', '0%', 'sem desconto', MUTED, .35),
            ('Parcelado', 'até 5x', 'sem desconto', YELLOW, .65)]
    for i, (lab, big, sub, col, f0) in enumerate(opts):
        c = ease(t, D * f0, D * f0 + .45)
        x0 = 140 + i * 560
        card(d, (x0, 280, x0 + 520, 840), DARK, c, fill=DARK2, outline=False)
        text(d, (x0 + 260, 370), lab, font(40, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK2)
        text(d, (x0 + 260, 560), big, font(150, 'DBlack'), col, anchor='mm', a=c, bg=DARK2)
        text(d, (x0 + 260, 740), sub, font(40, 'SemiBold'), MUTED, anchor='mm', a=c, bg=DARK2)
    source(d, 'Sefaz-SP, via InvestNews')
    return im


def s09(t, D):
    im, d = canvas(CREAM)
    a = ease(t, 0, .5)
    car(d, 160, 300, 640, mix(CREAM, DARK, a), kind='hatch')
    text(d, (480, 640), 'carro de ' + brl(60000), font(50, 'ExtraBold'), INK, anchor='mm', a=a, bg=CREAM)
    rows = [('IPVA (4%)', brl(2400), INK, .2), ('À vista com desconto', brl(2328), GREEN_D, .45),
            ('Economia', brl(72), GREEN_D, .7)]
    for i, (lab, v, col, f0) in enumerate(rows):
        c = ease(t, D * f0, D * f0 + .4)
        y = 300 + i * 190
        text(d, (980, y), lab, font(44, 'Bold'), MUTED_L, anchor='lm', a=c, bg=CREAM)
        text(d, (980, y + 80), v, font(96 if i == 2 else 80, 'DBlack'), col, anchor='lm', a=c, bg=CREAM)
    source(d, 'Exemplo com alíquota de 4% (carros em SP)', bg=CREAM)
    return im


def s10(t, D):
    im, d = canvas(DARK)
    title(d, 'O IPVA acompanha o valor do carro', DARK, ease(t, 0, .4))
    p = ease(t, D * .1, D * .1 + 1.4)
    v = 60000 - 5000 * p
    text(d, (560, 470), 'valor do carro', font(44, 'Bold'), MUTED, anchor='mm', a=ease(t, .2, .6), bg=DARK)
    text(d, (560, 570), brl(v), font(110, 'DBlack'), CREAM, anchor='mm', a=ease(t, .2, .6), bg=DARK)
    up(d, (560, 720), GREEN, 120, ease(t, D * .1, D * .1 + .4), DARK, down=True)
    text(d, (1360, 470), 'IPVA', font(44, 'Bold'), MUTED, anchor='mm', a=ease(t, D * .2, D * .2 + .4), bg=DARK)
    text(d, (1360, 570), brl(v * .04), font(110, 'DBlack'), GREEN, anchor='mm', a=ease(t, D * .2, D * .2 + .4), bg=DARK)
    up(d, (1360, 720), GREEN, 120, ease(t, D * .25, D * .25 + .4), DARK, down=True)
    e = ease(t, D * .65, D * .65 + .4)
    rrect(d, (380, 860, 1540, 960), 40, fill=mix(DARK, YELLOW, e))
    text(d, (W / 2, 910), 'confira a tabela do seu estado no fim de dezembro', font(40, 'ExtraBold'), DARK, anchor='mm', a=e, bg=YELLOW)
    source(d, 'Valores ilustrativos')
    return im


def s11(t, D):
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    text(d, (W / 2, 440), 'Parcelar e deixar', font(100, 'DBlack'), INK, anchor='mm', a=a, bg=CREAM)
    text(d, (W / 2, 570), 'o dinheiro rendendo?', font(100, 'DBlack'), GREEN_D, anchor='mm', a=ease(t, .25, .65), bg=CREAM)
    return im


def s12(t, D):
    im, d = canvas(DARK)
    title(d, 'IPVA de R$ 2.400: o que rende mais?', DARK, ease(t, 0, .4))
    base = 860
    for i, (lab, v, col, f0) in enumerate([('Parcelar e deixar\nno CDB', 40, MUTED, .3), ('Pagar à vista\ncom desconto', 72, GREEN, .6)]):
        c = ease(t, D * f0, D * f0 + .7)
        x0 = 440 + i * 640
        h = 480 * v / 72 * c
        rrect(d, (x0, base - h, x0 + 400, base), 24, fill=col)
        text(d, (x0 + 200, base - h - 70), brl(v * c), font(90, 'DBlack'), col, anchor='mm', a=ease(t, D * f0, D * f0 + .3), bg=DARK)
        for k, ln in enumerate(lab.split('\n')):
            text(d, (x0 + 200, base + 45 + k * 48), ln, font(38, 'Bold'), CREAM, anchor='mm', a=ease(t, D * f0, D * f0 + .3), bg=DARK)
    e = ease(t, D * .85, D * .85 + .3)
    text(d, (W / 2, 985), 'o desconto ganha', font(48, 'DBlack'), GREEN, anchor='mm', a=e, bg=DARK)
    source(d, 'Cálculo do canal: CDB 100% do CDI, IR de 22,5%, 5 parcelas de R$ 480')
    return im


def s13(t, D):
    im, d = canvas(CREAM)
    title(d, 'Quanto vale o desconto de 3%', CREAM, ease(t, 0, .4), sub='trocado por cinco parcelas')
    rows = [('Desconto à vista', 1.55, GREEN_D, '≈ 1,5% ao mês', .2), ('CDB, já com IR', .83, MUTED_L, '≈ 0,8% ao mês', .5)]
    for i, (lab, v, col, s, f0) in enumerate(rows):
        c = ease(t, D * f0, D * f0 + .6)
        y = 360 + i * 250
        text(d, (140, y), lab, font(46, 'Bold'), INK, a=ease(t, D * f0, D * f0 + .3), bg=CREAM)
        wbar = 1000 * v / 1.55 * c
        rrect(d, (140, y + 70, 140 + max(wbar, 2), y + 170), 22, fill=col)
        text(d, (140 + wbar + 30, y + 120), s, font(56, 'DBlack'), col, anchor='lm', a=c, bg=CREAM)
    source(d, 'Cálculo do canal com Selic de 13,75%', bg=CREAM)
    return im


def s14(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    d.polygon([(260, 210), (160, 390), (360, 390)], fill=mix(DARK, YELLOW, a))
    text(d, (260, 330), '!', font(110, 'DBlack'), DARK, anchor='mm', a=a, bg=YELLOW)
    text(d, (430, 300), 'Só vale se não zerar a reserva', font(70, 'DBlack'), CREAM, anchor='lm', a=a, bg=DARK)
    c = ease(t, D * .45, D * .45 + .5)
    steps = [('Janeiro', 'paga à vista', GREEN), ('Março', 'cheque especial', RED)]
    for i, (m, s, col) in enumerate(steps):
        x0 = 300 + i * 760
        b = c if i == 0 else ease(t, D * .6, D * .6 + .5)
        card(d, (x0, 520, x0 + 560, 820), DARK, b, fill=DARK2, outline=False)
        text(d, (x0 + 280, 600), m, font(52, 'DBlack'), CREAM, anchor='mm', a=b, bg=DARK2)
        text(d, (x0 + 280, 720), s, font(48, 'ExtraBold'), col, anchor='mm', a=b, bg=DARK2)
    arrow(d, (880, 670), (1040, 670), RED, width=12, head=36, prog=ease(t, D * .55, D * .55 + .4))
    e = ease(t, D * .8, D * .8 + .4)
    text(d, (W / 2, 930), 'aí o desconto vira prejuízo', font(56, 'DBlack'), RED, anchor='mm', a=e, bg=DARK)
    return im


# ---------------- 5. IPTU, escola, fatura ----------------

def s15(t, D):
    im, d = canvas(CREAM)
    title(d, 'IPTU: confira a sua cidade', CREAM, ease(t, 0, .4))
    got = ph('casas') and False
    cards = [('São Paulo', '3%', 'à vista ou até 10x\na partir de fevereiro', INK, .05),
             ('Campo Grande', '20%', 'à vista até 11/1/2027', GREEN_D, .55)]
    for i, (city, pct, sub, col, f0) in enumerate(cards):
        c = ease(t, D * f0, D * f0 + .45)
        x0 = 160 + i * 820
        card(d, (x0, 260, x0 + 780, 860), CREAM, c)
        text(d, (x0 + 390, 340), city, font(54, 'ExtraBold'), INK, anchor='mm', a=c, bg=WHITE)
        text(d, (x0 + 390, 540), pct, font(220, 'DBlack'), col, anchor='mm', a=c, bg=WHITE)
        text(d, (x0 + 390, 680), 'de desconto', font(40, 'Bold'), MUTED_L, anchor='mm', a=c, bg=WHITE)
        for k, ln in enumerate(sub.split('\n')):
            text(d, (x0 + 390, 760 + k * 46), ln, font(36, 'Medium'), MUTED_L, anchor='mm', a=c, bg=WHITE)
    e = ease(t, D * .85, D * .85 + .3)
    text(d, (W / 2, 950), 'se der, paga à vista', font(52, 'DBlack'), GREEN_D, anchor='mm', a=e, bg=CREAM)
    source(d, 'Prefeitura de São Paulo; Correio do Estado', bg=CREAM)
    return im


def s16(t, D):
    im, d = canvas(DARK)
    title(d, 'Escola em 2027', DARK, ease(t, 0, .4))
    c = ease(t, D * .05, D * .05 + .5)
    card(d, (140, 260, 900, 860), DARK, c, fill=DARK2, outline=False)
    text(d, (520, 340), 'Mensalidades', font(50, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK2)
    text(d, (520, 540), '+9%', font(200, 'DBlack'), RED, anchor='mm', a=c, bg=DARK2)
    text(d, (520, 700), 'em média, bem acima', font(40, 'SemiBold'), MUTED, anchor='mm', a=c, bg=DARK2)
    text(d, (520, 750), 'da inflação', font(40, 'SemiBold'), MUTED, anchor='mm', a=c, bg=DARK2)
    b = ease(t, D * .45, D * .45 + .5)
    card(d, (1020, 260, 1780, 860), DARK, b, fill=DARK2, outline=False)
    text(d, (1400, 340), 'Material escolar', font(50, 'Bold'), CREAM, anchor='mm', a=b, bg=DARK2)
    for k, (lab, v, col) in enumerate([('loja A', 'R$ 1,30', GREEN), ('loja B', 'R$ 4,90', RED)]):
        x = 1100 + k * 330
        rrect(d, (x, 420, x + 280, 600), 24, fill=mix(DARK2, CREAM, b))
        text(d, (x + 140, 465), lab, font(32, 'Bold'), MUTED_L, anchor='mm', a=b, bg=CREAM)
        text(d, (x + 140, 545), v, font(58, 'DBlack'), col, anchor='mm', a=b, bg=CREAM)
    text(d, (1400, 700), 'mesmo item: até', font(40, 'SemiBold'), MUTED, anchor='mm', a=b, bg=DARK2)
    text(d, (1400, 780), '~280% de diferença', font(56, 'DBlack'), YELLOW, anchor='mm', a=b, bg=DARK2)
    source(d, 'Grupo Rabbit, via Diário do Nordeste; Procon-SP, via Metrópoles; preços de exemplo: InfoMoney')
    return im


def s17(t, D):
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    rrect(d, (560, 120, 1360, 960), 30, fill=mix(CREAM, WHITE, a))
    text(d, (W / 2, 200), 'LISTA DE MATERIAL', font(48, 'DBlack'), INK, anchor='mm', a=a, bg=WHITE)
    items = [('2 cadernos', False), ('lápis de cor', False), ('papel higiênico', True), ('copo descartável', True),
             ('produto de limpeza', True), ('tesoura sem ponta', False)]
    for i, (s, bad) in enumerate(items):
        y = 310 + i * 100
        c = ease(t, .2 + i * .12, .5 + i * .12)
        text(d, (660, y), '•  ' + s, font(46, 'Bold'), INK if not bad else RED, anchor='lm', a=c, bg=WHITE)
        if bad:
            st = ease(t, D * .35 + i * .2, D * .35 + i * .2 + .4)
            if st > 0:
                w = d.textlength('•  ' + s, font=font(46, 'Bold'))
                d.line((650, y + 4, 650 + (w + 20) * st, y + 4), fill=RED, width=8)
    e = ease(t, D * .6, D * .6 + .4)
    chip(d, (W / 2, 900), 'uso coletivo não pode ser exigido · Lei 12.886/2013', font(34, 'ExtraBold'), CREAM, DARK, e,
         WHITE, anchor='m', pad=(30, 14))
    return im


def s18(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .5)
    x0, y0, x1, y1 = 260, 160, 1000, 940
    rrect(d, (x0, y0, x1, y1), 30, fill=mix(DARK, WHITE, a))
    text(d, ((x0 + x1) / 2, 230), 'FATURA DO CARTÃO', font(44, 'DBlack'), INK, anchor='mm', a=a, bg=WHITE)
    text(d, ((x0 + x1) / 2, 290), 'vencimento: janeiro', font(36, 'Bold'), RED, anchor='mm', a=a, bg=WHITE)
    items = [('Presente da mãe', 180), ('Tênis do filho', 349), ('Ceia de Natal', 420), ('Amigo secreto', 90), ('Roupa nova', 260)]
    tot = 0
    for i, (s, v) in enumerate(items):
        c = ease(t, .4 + i * D * .1, .7 + i * D * .1)
        y = 380 + i * 80
        tot += v * (c > .5)
        text(d, (x0 + 50, y), s, font(36, 'SemiBold'), INK, anchor='lm', a=c, bg=WHITE)
        text(d, (x1 - 50, y), brl(v), font(36, 'Bold'), INK, anchor='rm', a=c, bg=WHITE)
    d.line((x0 + 50, 800, x1 - 50, 800), fill=LINE, width=3)
    text(d, (x0 + 50, 860), 'Total', font(44, 'DBlack'), INK, anchor='lm', a=a, bg=WHITE)
    text(d, (x1 - 50, 860), brl(tot), font(52, 'DBlack'), RED, anchor='rm', a=a, bg=WHITE)
    e = ease(t, D * .6, D * .6 + .4)
    text(d, (1420, 470), 'chega junto', font(64, 'DBlack'), CREAM, anchor='mm', a=e, bg=DARK)
    text(d, (1420, 560), 'com IPVA, IPTU', font(48, 'Bold'), MUTED, anchor='mm', a=e, bg=DARK)
    text(d, (1420, 630), 'e escola', font(48, 'Bold'), MUTED, anchor='mm', a=e, bg=DARK)
    source(d, 'Compras de exemplo')
    return im


def s19(t, D):
    im, d = canvas(CREAM)
    title(d, 'Não dá pra pagar a fatura inteira?', CREAM, ease(t, 0, .4))
    opts = [('Rotativo', 'o mais caro de todos', RED, .3), ('Parcelar a fatura', 'bem mais barato', GREEN_D, .55)]
    for i, (lab, sub, col, f0) in enumerate(opts):
        c = ease(t, D * f0, D * f0 + .45)
        x0 = 200 + i * 800
        card(d, (x0, 300, x0 + 720, 760), CREAM, c)
        text(d, (x0 + 360, 430), lab, font(64, 'DBlack'), col, anchor='mm', a=c, bg=WHITE)
        text(d, (x0 + 360, 540), sub, font(44, 'Bold'), INK, anchor='mm', a=c, bg=WHITE)
        if i == 0:
            cross(d, (x0 + 360, 660), 40 * c, RED, width=12) if c > 0 else None
        else:
            if c > 0:
                check(d, (x0 + 360, 660), 40 * c, GREEN_D, width=12)
    e = ease(t, D * .8, D * .8 + .3)
    text(d, (W / 2, 880), 'não é bom, mas é menos pior', font(50, 'ExtraBold'), MUTED_L, anchor='mm', a=e, bg=CREAM)
    return im


# ---------------- 6. armadilha ----------------

def s20(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    text(d, (W / 2, 250), 'Rotativo do cartão', font(70, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    c = ease(t, D * .45, D * .45 + .4)
    v = 446 * ease(t, D * .45, D * .45 + 1.3)
    text(d, (W / 2, 520), f'{v:.0f}%', font(280, 'DBlack'), RED, anchor='mm', a=c, bg=DARK)
    text(d, (W / 2, 720), 'ao ano · média de outubro', font(52, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK)
    source(d, 'Banco Central, via SBT News')
    return im


def s21(t, D):
    im, d = canvas(CREAM)
    title(d, 'R$ 1.000 no rotativo', CREAM, ease(t, 0, .4), sub='a uns 15% ao mês')
    vals = [1000, 1152, 1327, 1529]
    base = 840
    for i, v in enumerate(vals):
        t0 = .3 + i * D * .12
        c = ease(t, t0, t0 + .45)
        x0 = 200 + i * 300
        h = 520 * v / 1529 * c
        rrect(d, (x0, base - h, x0 + 220, base), 20, fill=RED if i else MUTED_L)
        text(d, (x0 + 110, base - h - 45), brl(v), font(40, 'DBlack'), INK, anchor='mm', a=c, bg=CREAM)
        text(d, (x0 + 110, base + 45), ['hoje', '1 mês', '2 meses', '3 meses'][i], font(36, 'Bold'), MUTED_L, anchor='mm', a=c, bg=CREAM)
    e = ease(t, D * .65, D * .65 + .4)
    card(d, (1420, 360, 1780, 760), CREAM, e, fill=DARK, outline=False)
    text(d, (1600, 470), '65,9%', font(90, 'DBlack'), RED, anchor='mm', a=e, bg=DARK)
    text(d, (1600, 570), 'do rotativo', font(36, 'Bold'), CREAM, anchor='mm', a=e, bg=DARK)
    text(d, (1600, 620), 'está atrasado', font(36, 'Bold'), CREAM, anchor='mm', a=e, bg=DARK)
    source(d, 'Banco Central (out/2026), via SBT News; juros compostos de 15,2% ao mês', bg=CREAM)
    return im


def s22(t, D):
    im, d = canvas(DARK)
    title(d, 'Existe um teto desde 2024', DARK, ease(t, 0, .4), sub='juros e encargos ≤ 100% da dívida original')
    base = 860
    c = ease(t, .4, 1.0)
    rrect(d, (520, base - 280 * c, 840, base), 24, fill=MUTED)
    text(d, (680, base + 50), 'dívida', font(42, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK)
    text(d, (680, base - 280 * c - 50), brl(1000), font(56, 'DBlack'), CREAM, anchor='mm', a=c, bg=DARK)
    e = ease(t, D * .45, D * .45 + .8)
    rrect(d, (1080, base - 560 * e, 1400, base), 24, fill=RED)
    d.line((1080, base - 280, 1400, base - 280), fill=DARK, width=4)
    text(d, (1240, base + 50), 'até', font(42, 'Bold'), CREAM, anchor='mm', a=e, bg=DARK)
    text(d, (1240, base - 560 * e - 50), brl(2000 * e if e < 1 else 2000), font(56, 'DBlack'), RED, anchor='mm', a=e, bg=DARK)
    source(d, 'Lei 14.690/2023')
    return im


def s23(t, D):
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    text(d, (W / 2, 300), 'A regra', font(56, 'Bold'), MUTED_L, anchor='mm', a=a, bg=CREAM)
    c = ease(t, .3, .8)
    rrect(d, (220, 380, 1700, 760), 50, fill=mix(CREAM, DARK, c))
    text(d, (W / 2, 500), '13º não vai pro presente', font(84, 'DBlack'), CREAM, anchor='mm', a=c, bg=DARK)
    text(d, (W / 2, 640), 'antes da fatura de janeiro', font(84, 'DBlack'), YELLOW, anchor='mm', a=c, bg=DARK)
    return im


# ---------------- 7. a ordem ----------------

STEPS = [('Dívida cara', RED), ('Impostos de janeiro', (196, 140, 10)), ('Escola', (60, 110, 200)), ('Reserva', GREEN_D)]


def stairs(t, D, lit, head):
    im, d = canvas(DARK)
    text(d, (140, 110), head, font(60, 'DBlack'), CREAM, a=ease(t, 0, .4), bg=DARK)
    for i, (s, col) in enumerate(STEPS):
        x0 = 200 + i * 400
        y0 = 740 - i * 130
        on = i < lit or (i == lit and True)
        c = ease(t, .2 + i * .15, .5 + i * .15)
        hl = ease(t, .3, .8) if i == lit else (1 if i < lit else 0)
        fill = mix(DARK2, col, hl) if on else DARK2
        rrect(d, (x0, y0, x0 + 380, 960), 22, fill=mix(DARK, fill, c))
        text(d, (x0 + 190, y0 + 60), f'{i + 1}', font(60, 'DBlack'), CREAM, anchor='mm', a=c, bg=fill)
        text(d, (x0 + 190, y0 + 130), s, font(36 if len(s) > 12 else 42, 'ExtraBold'), CREAM, anchor='mm', a=c, bg=fill)
    return im, d


def s24(t, D):
    im, d = stairs(t, D, -1, 'Como dividir o 13º?')
    return im


def s25(t, D):
    im, d = stairs(t, D, 0, '1º degrau: quitar dívida cara')
    text(d, (1780, 230), 'rotativo · cheque especial', font(40, 'Bold'), MUTED, anchor='rm', a=ease(t, D * .3, D * .3 + .4), bg=DARK)
    return im


def s26(t, D):
    im, d = stairs(t, D, 1, '2º degrau: separar os impostos')
    text(d, (1780, 230), 'IPVA · IPTU', font(40, 'Bold'), MUTED, anchor='rm', a=ease(t, D * .3, D * .3 + .4), bg=DARK)
    return im


def s27(t, D):
    im, d = stairs(t, D, 2, '3º degrau: escola')
    text(d, (1780, 230), 'matrícula · material · uniforme', font(40, 'Bold'), MUTED, anchor='rm', a=ease(t, D * .3, D * .3 + .4), bg=DARK)
    return im


def s28(t, D):
    im, d = stairs(t, D, 3, '4º degrau: reserva')
    text(d, (1780, 230), 'ou um plano seu', font(40, 'Bold'), MUTED, anchor='rm', a=ease(t, D * .3, D * .3 + .4), bg=DARK)
    return im


def s29(t, D):
    im, d = canvas(CREAM)
    title(d, 'Na prática: 13º líquido de R$ 3.000', CREAM, ease(t, 0, .4))
    parts = [('Rotativo', 600, RED, .12), ('IPTU à vista', 900, (196, 140, 10), .3), ('Escola', 800, (60, 110, 200), .48),
             ('Reserva', 700, GREEN_D, .66)]
    x = 140
    full = 1640
    for lab, v, col, f0 in parts:
        c = ease(t, D * f0, D * f0 + .4)
        w = full * v / 3000
        rrect(d, (x + 4, 360, x + w - 4, 560), 20, fill=mix(CREAM, col, c))
        text(d, (x + w / 2, 430), brl(v), font(50, 'DBlack'), CREAM, anchor='mm', a=c, bg=col)
        text(d, (x + w / 2, 500), lab, font(34, 'Bold'), CREAM, anchor='mm', a=c, bg=col)
        x += w
    e = ease(t, D * .85, D * .85 + .3)
    text(d, (W / 2, 720), 'janeiro começa sem dívida e sem susto', font(58, 'DBlack'), GREEN_D, anchor='mm', a=e, bg=CREAM)
    source(d, 'Exemplo ilustrativo', bg=CREAM)
    return im


def s30(t, D):
    im, d = canvas(DARK)
    title(d, 'E se o 13º não der pra tudo?', DARK, ease(t, 0, .4))
    rows = [('Seguir a mesma ordem', True, .15), ('Parcelar o que não couber, sem juros', True, .35),
            ('Parcelar no cartão com juros pra pagar à vista', False, .65)]
    for i, (s, ok, f0) in enumerate(rows):
        c = ease(t, D * f0, D * f0 + .4)
        y = 340 + i * 190
        card(d, (140, y, 1780, y + 150), DARK, c, fill=DARK2, outline=False)
        if c > .3:
            (check if ok else cross)(d, (230, y + 75), 36, GREEN if ok else RED, width=11)
        text(d, (310, y + 75), s, font(50, 'ExtraBold'), CREAM if ok else RED, anchor='lm', a=c, bg=DARK2)
    return im


# ---------------- 8. resumo, opinião, CTA ----------------

def s31(t, D):
    im, d = canvas(CREAM)
    text(d, (W / 2, 110), 'Resumindo', font(70, 'DBlack'), INK, anchor='mm', a=ease(t, 0, .4), bg=CREAM)
    cards = [('13º até 18/12', 'IR zero até R$ 5 mil', GREEN_D), ('Janeiro', 'IPVA, IPTU, escola, fatura', RED),
             ('À vista com desconto', 'ganha do CDB, sem zerar a reserva', (196, 140, 10)),
             ('A ordem', 'dívida → impostos → escola → reserva', DARK)]
    for i, (h, s, col) in enumerate(cards):
        t0 = D * (.08 + i * .2)
        c = ease(t, t0, t0 + .45)
        x0, y0 = 140 + (i % 2) * 830, 220 + (i // 2) * 380
        card(d, (x0, y0, x0 + 790, y0 + 340), CREAM, c)
        rrect(d, (x0, y0 + 20 * (1 - c), x0 + 22, y0 + 340 + 20 * (1 - c)), 10, fill=mix(CREAM, col, c))
        text(d, (x0 + 60, y0 + 110), h, font(54, 'DBlack'), col, anchor='lm', a=c, bg=WHITE)
        text(d, (x0 + 60, y0 + 220), s, font(36, 'SemiBold'), INK, anchor='lm', a=c, bg=WHITE)
    return im


def s32(t, D):
    im, d = canvas(DARK)
    text(d, (140, 120), 'A opinião do canal', font(44, 'Bold'), MUTED, a=ease(t, 0, .4), bg=DARK)
    text(d, (140, 200), 'O 13º não é pequeno. Ele chega sem destino.', font(62, 'DBlack'), CREAM, a=ease(t, .2, .6), bg=DARK)
    cols = [('Decide em dezembro', 'paga à vista, com desconto', GREEN, .25), ('Decide em janeiro', 'paga juros o ano inteiro', RED, .45)]
    for i, (h, s, col, f0) in enumerate(cols):
        c = ease(t, D * f0, D * f0 + .45)
        x0 = 140 + i * 840
        card(d, (x0, 340, x0 + 800, 640), DARK, c, fill=DARK2, outline=False)
        text(d, (x0 + 400, 440), h, font(56, 'DBlack'), col, anchor='mm', a=c, bg=DARK2)
        text(d, (x0 + 400, 540), s, font(42, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK2)
    e = ease(t, D * .72, D * .72 + .5)
    rrect(d, (140, 720, 1780, 960), 40, fill=mix(DARK, YELLOW, e))
    text(d, (W / 2, 790), 'Ainda essa semana:', font(44, 'Bold'), DARK, anchor='mm', a=e, bg=YELLOW)
    text(d, (W / 2, 880), 'anota o que vence até fevereiro e separa o dinheiro', font(48, 'DBlack'), DARK, anchor='mm', a=e, bg=YELLOW)
    return im


def s33(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .5)
    text(d, (560, 200), 'Vídeo anterior', font(44, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK)
    th = 'build/ep02/thumb.jpg'
    if os.path.exists(th):
        photo(im, th, (160, 260, 960, 710), radius=26, a=a, bg=DARK)
    text(d, (560, 780), 'O imposto que muda em janeiro', font(44, 'ExtraBold'), CREAM, anchor='mm', a=a, bg=DARK)
    draw_ring(d, (1440, 300), 70, bg=DARK)
    text(d, (1440, 440), 'Brasil em Parcelas', font(64, 'DBlack'), CREAM, anchor='mm', a=ease(t, .3, .7), bg=DARK)
    c = ease(t, .5, .9)
    rrect(d, (1240, 510, 1640, 600), 45, fill=mix(DARK, RED, c))
    text(d, (1440, 555), 'INSCREVA-SE', font(44, 'DBlack'), CREAM, anchor='mm', a=c, bg=RED)
    b = ease(t, D * .55, D * .55 + .5)
    text(d, (1440, 730), 'Qual conta de janeiro', font(48, 'ExtraBold'), YELLOW, anchor='mm', a=b, bg=DARK)
    text(d, (1440, 795), 'mais pesa pra você?', font(48, 'ExtraBold'), YELLOW, anchor='mm', a=b, bg=DARK)
    text(d, (1440, 870), 'responde nos comentários', font(36, 'Medium'), MUTED, anchor='mm', a=b, bg=DARK)
    return im


SCENES = [s00, s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20,
          s21, s22, s23, s24, s25, s26, s27, s28, s29, s30, s31, s32, s33]
