"""Ep05 — Salário mínimo de 2027: o que muda além do salário. Uma cena por fala."""
import os
from engine.base import *
from episodes.ep02_scenes import chip, up
from episodes.ep03_scenes import card, title, brl, WHITE


def brl2(v):
    return brl(v, 2)


# ---------------- 1. gancho ----------------

def s00(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    text(d, (W / 2, 220), 'Salário mínimo em 2027', font(56, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK)
    text(d, (560, 470), brl(1621), font(140, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    arrow(d, (900, 470), (1060, 470), GREEN, width=18, head=50, prog=ease(t, D * .15, D * .15 + .5))
    c = ease(t, D * .2, D * .2 + .5)
    v = 1621 + 122 * ease(t, D * .2, D * .2 + 1.2)
    text(d, (1420, 470), brl(v), font(140, 'DBlack'), GREEN, anchor='mm', a=c, bg=DARK)
    e = ease(t, D * .4, D * .4 + .4)
    rrect(d, (760, 620, 1160, 730), 55, fill=mix(DARK, YELLOW, e))
    text(d, (W / 2, 675), '+ R$ 122', font(64, 'DBlack'), DARK, anchor='mm', a=e, bg=YELLOW)
    f = ease(t, D * .7, D * .7 + .4)
    text(d, (W / 2, 880), 'mas muda muito mais do que o salário', font(52, 'ExtraBold'), CREAM, anchor='mm', a=f, bg=DARK)
    source(d, 'INPC do IBGE (11/12); valor ainda depende de decreto')
    brand(d)
    return im


def s01(t, D):
    im, d = canvas(CREAM)
    title(d, 'O que muda junto', CREAM, ease(t, 0, .4))
    items = [('Aposentadoria', GREEN_D), ('BPC', GREEN_D), ('Seguro-desemprego', GREEN_D), ('Abono do PIS', GREEN_D),
             ('Guia do MEI', RED), ('INSS do autônomo', RED)]
    for i, (s, col) in enumerate(items):
        c = ease(t, .2 + i * D * .07, .5 + i * D * .07)
        x0, y0 = 160 + (i % 3) * 540, 280 + (i // 3) * 260
        card(d, (x0, y0, x0 + 500, y0 + 210), CREAM, c)
        up(d, (x0 + 80, y0 + 105), col, 70, c, WHITE)
        text(d, (x0 + 150, y0 + 105), s, font(44 if len(s) < 14 else 33, 'ExtraBold'), INK, anchor='lm', a=c, bg=WHITE)
    e = ease(t, D * .75, D * .75 + .4)
    text(d, (W / 2, 900), 'e quanto esse salário compra de verdade', font(48, 'ExtraBold'), MUTED_L, anchor='mm', a=e, bg=CREAM)
    return im


# ---------------- 2. o número ----------------

def s02(t, D):
    im, d = canvas(DARK)
    title(d, 'A regra do reajuste (desde 2023)', DARK, ease(t, 0, .4))
    parts = [('Inflação', 'INPC de 12 meses até novembro', .15), ('+', '', .3), ('Ganho real', 'crescimento do PIB de 2 anos antes', .4)]
    for i, (h, s, f0) in enumerate(parts):
        c = ease(t, D * f0, D * f0 + .45)
        if h == '+':
            text(d, (W / 2, 560), '+', font(160, 'DBlack'), YELLOW, anchor='mm', a=c, bg=DARK)
            continue
        x0 = 140 if i == 0 else 1060
        card(d, (x0, 380, x0 + 720, 740), DARK, c, fill=DARK2, outline=False)
        text(d, (x0 + 360, 500), h, font(80, 'DBlack'), GREEN, anchor='mm', a=c, bg=DARK2)
        text(d, (x0 + 360, 620), s, font(36, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK2)
    return im


def s03(t, D):
    im, d = canvas(CREAM)
    title(d, 'A conta de 2027', CREAM, ease(t, 0, .4))
    rows = [(brl(1621), 'salário mínimo de 2026', INK, .05), ('× 1,0489', 'INPC: 4,89% em 12 meses', INK, .25),
            ('× 1,025', 'ganho real: 2,5% (o teto)', INK, .5), ('= ' + brl(1743), 'salário mínimo de 2027', GREEN_D, .75)]
    for i, (v, s, col, f0) in enumerate(rows):
        c = ease(t, D * f0, D * f0 + .4)
        y = 290 + i * 160
        text(d, (900, y + 60), v, font(96 if i == 3 else 80, 'DBlack'), col, anchor='rm', a=c, bg=CREAM)
        text(d, (960, y + 60), s, font(44, 'Bold'), MUTED_L, anchor='lm', a=c, bg=CREAM)
    d.line((380, 755, 1700, 755), fill=mix(CREAM, LINE, ease(t, D * .7, D * .7 + .3)), width=4)
    source(d, 'IBGE (INPC, 11/12/2026); cálculo do canal', bg=CREAM)
    return im


def s04(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    text(d, (W / 2, 330), 'Ainda falta o decreto', font(90, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    c = ease(t, D * .25, D * .25 + .5)
    rrect(d, (460, 450, 1460, 580), 60, fill=mix(DARK, YELLOW, c))
    text(d, (W / 2, 515), 'previsto: 2ª quinzena de dezembro', font(52, 'DBlack'), DARK, anchor='mm', a=c, bg=YELLOW)
    e = ease(t, D * .6, D * .6 + .4)
    text(d, (W / 2, 720), 'pode mudar centavos no arredondamento', font(48, 'Bold'), MUTED, anchor='mm', a=e, bg=DARK)
    return im


def s05(t, D):
    im, d = canvas(CREAM)
    title(d, 'Quando chega no bolso', CREAM, ease(t, 0, .4))
    for i, (m, s, col, f0) in enumerate([('1º de janeiro', 'novo valor passa a valer', INK, .1), ('fevereiro', 'mensalista recebe o\nsalário de janeiro já com o aumento', GREEN_D, .5)]):
        c = ease(t, D * f0, D * f0 + .45)
        x0 = 200 + i * 820
        card(d, (x0, 300, x0 + 700, 760), CREAM, c)
        text(d, (x0 + 350, 450), m, font(84, 'DBlack'), col, anchor='mm', a=c, bg=WHITE)
        for k, ln in enumerate(s.split('\n')):
            text(d, (x0 + 350, 590 + k * 54), ln, font(35, 'Bold'), MUTED_L, anchor='mm', a=c, bg=WHITE)
    arrow(d, (920, 530), (1000, 530), GREEN_D, width=14, head=40, prog=ease(t, D * .4, D * .4 + .4))
    return im


# ---------------- 3. INSS e BPC ----------------

def s06(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    text(d, (W / 2, 420), 'O que muda junto', font(60, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK)
    text(d, (W / 2, 560), 'INSS', font(200, 'DBlack'), GREEN, anchor='mm', a=ease(t, .3, .7), bg=DARK)
    return im


def s07(t, D):
    im, d = canvas(CREAM)
    title(d, 'Benefícios no valor do piso', CREAM, ease(t, 0, .4), sub='a Constituição não deixa ficar abaixo do mínimo')
    rows = ['Aposentadoria', 'Pensão por morte', 'Auxílios do INSS']
    for i, s in enumerate(rows):
        c = ease(t, .3 + i * D * .12, .6 + i * D * .12)
        y = 300 + i * 190
        card(d, (160, y, 1760, y + 160), CREAM, c)
        text(d, (230, y + 80), s, font(56, 'ExtraBold'), INK, anchor='lm', a=c, bg=WHITE)
        text(d, (1260, y + 80), brl(1621), font(48, 'Bold'), MUTED_L, anchor='rm', a=c, bg=WHITE)
        arrow(d, (1300, y + 80), (1400, y + 80), GREEN_D, width=10, head=30, prog=c)
        text(d, (1700, y + 80), brl(1743), font(56, 'DBlack'), GREEN_D, anchor='rm', a=c, bg=WHITE)
    return im


def s08(t, D):
    im, d = canvas(DARK)
    title(d, 'BPC', DARK, ease(t, 0, .4), sub='idosos a partir de 65 anos e pessoas com deficiência de baixa renda')
    for i, (h, v, s, f0) in enumerate([('Benefício', brl(1743), 'por mês', .1), ('Limite de renda', '≈ R$ 435', '¼ do mínimo por pessoa da família', .55)]):
        c = ease(t, D * f0, D * f0 + .45)
        x0 = 160 + i * 820
        card(d, (x0, 300, x0 + 780, 800), DARK, c, fill=DARK2, outline=False)
        text(d, (x0 + 390, 400), h, font(48, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK2)
        text(d, (x0 + 390, 560), v, font(110, 'DBlack'), GREEN, anchor='mm', a=c, bg=DARK2)
        text(d, (x0 + 390, 700), s, font(36, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK2)
    return im


def s09(t, D):
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    d.polygon([(260, 200), (160, 380), (360, 380)], fill=mix(CREAM, YELLOW, a))
    text(d, (260, 320), '!', font(110, 'DBlack'), DARK, anchor='mm', a=a, bg=YELLOW)
    text(d, (430, 290), 'Ganha mais que o mínimo no INSS?', font(64, 'DBlack'), INK, anchor='lm', a=a, bg=CREAM)
    c = ease(t, D * .2, D * .2 + .45)
    card(d, (160, 460, 900, 820), CREAM, c)
    text(d, (530, 560), 'não ganha', font(60, 'DBlack'), RED, anchor='mm', a=c, bg=WHITE)
    text(d, (530, 680), '7,5%', font(130, 'DBlack'), RED, anchor='mm', a=c, bg=WHITE)
    e = ease(t, D * .5, D * .5 + .45)
    card(d, (1020, 460, 1760, 820), CREAM, e)
    text(d, (1390, 560), 'corrige só pela', font(44, 'Bold'), INK, anchor='mm', a=e, bg=WHITE)
    text(d, (1390, 630), 'inflação do ano', font(56, 'DBlack'), INK, anchor='mm', a=e, bg=WHITE)
    text(d, (1390, 740), 'sai em 12 de janeiro', font(44, 'ExtraBold'), GREEN_D, anchor='mm', a=e, bg=WHITE)
    source(d, 'IstoÉ Dinheiro; Legisweb', bg=CREAM)
    return im


# ---------------- 4. seguro e abono ----------------

def s10(t, D):
    im, d = canvas(DARK)
    title(d, 'Seguro-desemprego', DARK, ease(t, 0, .4))
    c = ease(t, D * .15, D * .15 + .5)
    card(d, (160, 300, 900, 780), DARK, c, fill=DARK2, outline=False)
    text(d, (530, 400), 'parcela mínima', font(48, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK2)
    text(d, (530, 560), brl(1743), font(110, 'DBlack'), GREEN, anchor='mm', a=c, bg=DARK2)
    text(d, (530, 690), 'nenhuma parcela abaixo do mínimo', font(32, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK2)
    e = ease(t, D * .55, D * .55 + .45)
    card(d, (1020, 300, 1760, 780), DARK, e, fill=DARK2, outline=False)
    text(d, (1390, 450), 'faixas e teto', font(56, 'DBlack'), CREAM, anchor='mm', a=e, bg=DARK2)
    text(d, (1390, 560), 'corrigidos pela', font(44, 'Bold'), MUTED, anchor='mm', a=e, bg=DARK2)
    text(d, (1390, 630), 'inflação até dezembro', font(44, 'Bold'), MUTED, anchor='mm', a=e, bg=DARK2)
    source(d, 'BP Money; Legisweb')
    return im


def s11(t, D):
    im, d = canvas(CREAM)
    title(d, 'Abono do PIS/Pasep pago em 2027', CREAM, ease(t, 0, .4))
    c = ease(t, .3, 1.0)
    text(d, (W / 2, 470), 'valor máximo', font(56, 'Bold'), MUTED_L, anchor='mm', a=c, bg=CREAM)
    text(d, (W / 2, 620), brl(1743), font(200, 'DBlack'), GREEN_D, anchor='mm', a=c, bg=CREAM)
    text(d, (W / 2, 780), 'pra quem trabalhou os 12 meses do ano-base', font(44, 'Bold'), INK, anchor='mm', a=ease(t, D * .5, D * .5 + .4), bg=CREAM)
    return im


# ---------------- 5. quem paga mais ----------------

def s12(t, D):
    im, d = canvas(DARK)
    title(d, 'Guia mensal do MEI (DAS)', DARK, ease(t, 0, .4))
    parts = [('5% do salário mínimo', 'INSS', GREEN, .15), ('+ R$ 1', 'ICMS (comércio)', YELLOW, .45), ('+ R$ 5', 'ISS (serviços)', YELLOW, .65)]
    for i, (h, s, col, f0) in enumerate(parts):
        c = ease(t, D * f0, D * f0 + .4)
        x0 = 140 + i * 560
        card(d, (x0, 340, x0 + 520, 700), DARK, c, fill=DARK2, outline=False)
        text(d, (x0 + 260, 480), h, font(52 if i else 44, 'DBlack'), col, anchor='mm', a=c, bg=DARK2)
        text(d, (x0 + 260, 590), s, font(40, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK2)
    source(d, 'Receita Federal (Simples Nacional)')
    return im


def s13(t, D):
    im, d = canvas(CREAM)
    title(d, 'DAS do MEI em 2027', CREAM, ease(t, 0, .4), sub='com mínimo de R$ 1.743')
    c = ease(t, .3, .8)
    text(d, (160, 330), 'parte do INSS:', font(46, 'Bold'), MUTED_L, anchor='lm', a=c, bg=CREAM)
    text(d, (560, 330), brl2(81.05), font(56, 'Bold'), MUTED_L, anchor='lm', a=c, bg=CREAM)
    arrow(d, (840, 330), (940, 330), GREEN_D, width=10, head=30, prog=c)
    text(d, (980, 330), brl2(87.15), font(64, 'DBlack'), INK, anchor='lm', a=c, bg=CREAM)
    rows = [('Comércio', 88.15, .35), ('Serviço', 92.15, .5), ('Comércio e serviço', 93.15, .65)]
    for i, (s, v, f0) in enumerate(rows):
        b = ease(t, D * f0, D * f0 + .4)
        x0 = 160 + i * 540
        card(d, (x0, 450, x0 + 500, 760), CREAM, b)
        text(d, (x0 + 250, 530), s, font(40, 'ExtraBold'), INK, anchor='mm', a=b, bg=WHITE)
        text(d, (x0 + 250, 650), brl2(v), font(72, 'DBlack'), GREEN_D, anchor='mm', a=b, bg=WHITE)
    e = ease(t, D * .82, D * .82 + .3)
    text(d, (W / 2, 880), '≈ R$ 6 a mais por mês', font(56, 'DBlack'), RED, anchor='mm', a=e, bg=CREAM)
    source(d, 'Cálculo do canal sobre R$ 1.743', bg=CREAM)
    return im


def s14(t, D):
    im, d = canvas(DARK)
    title(d, 'INSS de quem paga por conta própria', DARK, ease(t, 0, .4), sub='plano simplificado: 11% do salário mínimo')
    c = ease(t, .3, 1.0)
    text(d, (560, 540), brl2(178.31), font(100, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK)
    text(d, (560, 640), '2026', font(44, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK)
    arrow(d, (860, 540), (1020, 540), GREEN, width=16, head=46, prog=ease(t, D * .3, D * .3 + .4))
    e = ease(t, D * .4, D * .4 + .5)
    text(d, (1400, 540), brl2(191.73), font(110, 'DBlack'), GREEN, anchor='mm', a=e, bg=DARK)
    text(d, (1400, 640), '2027', font(44, 'Bold'), CREAM, anchor='mm', a=e, bg=DARK)
    source(d, 'Cálculo do canal: 11% sobre R$ 1.621 e R$ 1.743')
    return im


def s15(t, D):
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    text(d, (W / 2, 330), 'Pensão alimentícia', font(90, 'DBlack'), INK, anchor='mm', a=a, bg=CREAM)
    c = ease(t, D * .3, D * .3 + .5)
    card(d, (360, 450, 1560, 760), CREAM, c)
    text(d, (W / 2, 540), 'fixada em % do salário mínimo?', font(54, 'ExtraBold'), INK, anchor='mm', a=c, bg=WHITE)
    text(d, (W / 2, 660), 'sobe junto, automaticamente', font(60, 'DBlack'), GREEN_D, anchor='mm', a=c, bg=WHITE)
    return im


def s16(t, D):
    im, d = canvas(DARK)
    text(d, (W / 2, 300), 'Cada R$ 1 a mais no mínimo custa', font(56, 'Bold'), MUTED, anchor='mm', a=ease(t, 0, .4), bg=DARK)
    c = ease(t, D * .2, D * .2 + .5)
    text(d, (W / 2, 500), 'R$ 405 milhões', font(170, 'DBlack'), YELLOW, anchor='mm', a=c, bg=DARK)
    text(d, (W / 2, 660), 'por ano às contas do governo', font(56, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK)
    source(d, 'Tesouro Nacional, via Correio')
    return im


# ---------------- 6. quanto compra ----------------

def s17(t, D):
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    text(d, (W / 2, 420), 'Quanto esse salário', font(110, 'DBlack'), INK, anchor='mm', a=a, bg=CREAM)
    text(d, (W / 2, 560), 'compra de verdade?', font(110, 'DBlack'), GREEN_D, anchor='mm', a=ease(t, .3, .7), bg=CREAM)
    return im


def s18(t, D):
    im, d = canvas(DARK)
    title(d, 'Salário mínimo necessário (Dieese)', DARK, ease(t, 0, .4), sub='família de 4 pessoas, outubro de 2026')
    base = 880
    for i, (lab, v, col, f0) in enumerate([('Mínimo oficial', 1621, MUTED, .15), ('Necessário', 7992.47, YELLOW, .45)]):
        c = ease(t, D * f0, D * f0 + .9)
        x0 = 460 + i * 620
        h = 560 * v / 7992.47 * c
        rrect(d, (x0, base - h, x0 + 380, base), 24, fill=col)
        text(d, (x0 + 190, base - h - 60), brl(v * c), font(70, 'DBlack'), CREAM, anchor='mm', a=ease(t, D * f0, D * f0 + .3), bg=DARK)
        text(d, (x0 + 190, base + 50), lab, font(42, 'Bold'), CREAM, anchor='mm', a=ease(t, D * f0, D * f0 + .3), bg=DARK)
    e = ease(t, D * .8, D * .8 + .3)
    text(d, (1720, 380), '≈ 5×', font(90, 'DBlack'), YELLOW, anchor='rm', a=e, bg=DARK)
    source(d, 'Dieese, Pesquisa da Cesta Básica, out/2026')
    return im


def s19(t, D):
    im, d = canvas(CREAM)
    title(d, 'Cesta básica em São Paulo (nov/2026)', CREAM, ease(t, 0, .4))
    c = ease(t, .3, 1.6)
    box = (240, 280, 800, 840)
    d.ellipse(box, fill=LINE)
    d.pieslice(box, -90, -90 + 360 * .6793 * c, fill=RED)
    text(d, (520, 560), f'{67.93 * c:.0f}%', font(120, 'DBlack'), CREAM, anchor='mm', a=c, bg=RED)
    e = ease(t, D * .3, D * .3 + .5)
    text(d, (1000, 450), brl(1018.49, 2) if False else 'R$ 1.018,49', font(110, 'DBlack'), INK, anchor='lm', a=e, bg=CREAM)
    text(d, (1000, 570), 'custo da cesta', font(48, 'Bold'), MUTED_L, anchor='lm', a=e, bg=CREAM)
    text(d, (1000, 680), '≈ 68% do mínimo líquido', font(52, 'DBlack'), RED, anchor='lm', a=e, bg=CREAM)
    source(d, 'Dieese, Pesquisa da Cesta Básica, nov/2026', bg=CREAM)
    return im


def s20(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    for i, (s, col, f0) in enumerate([('+ R$ 122 é ganho real, acima da inflação', GREEN, 0), ('mas ainda longe de mudar a vida', YELLOW, .45)]):
        c = ease(t, D * f0, D * f0 + .45)
        text(d, (W / 2, 440 + i * 160), s, font(68, 'DBlack'), col, anchor='mm', a=c, bg=DARK)
    return im


# ---------------- 7. resumo, opinião, CTA ----------------

def s21(t, D):
    im, d = canvas(CREAM)
    text(d, (W / 2, 110), 'Resumindo', font(70, 'DBlack'), INK, anchor='mm', a=ease(t, 0, .4), bg=CREAM)
    cards = [('Mínimo: R$ 1.743', 'a partir de janeiro', GREEN_D), ('Sobem junto', 'piso do INSS, BPC, seguro, abono', GREEN_D),
             ('Pagam mais', 'MEI e autônomo', RED), ('Acima do mínimo no INSS', 'reajuste só em janeiro', (196, 140, 10))]
    for i, (h, s, col) in enumerate(cards):
        t0 = D * (.05 + i * .2)
        c = ease(t, t0, t0 + .45)
        x0, y0 = 140 + (i % 2) * 830, 220 + (i // 2) * 380
        card(d, (x0, y0, x0 + 790, y0 + 340), CREAM, c)
        rrect(d, (x0, y0 + 20 * (1 - c), x0 + 22, y0 + 340 + 20 * (1 - c)), 10, fill=mix(CREAM, col, c))
        text(d, (x0 + 60, y0 + 120), h, font(56 if len(h) < 20 else 46, 'DBlack'), col, anchor='lm', a=c, bg=WHITE)
        text(d, (x0 + 60, y0 + 230), s, font(38, 'SemiBold'), INK, anchor='lm', a=c, bg=WHITE)
    return im


def s22(t, D):
    im, d = canvas(DARK)
    text(d, (140, 120), 'A opinião do canal', font(44, 'Bold'), MUTED, a=ease(t, 0, .4), bg=DARK)
    text(d, (140, 200), 'Esses R$ 122 vão ser disputados', font(64, 'DBlack'), CREAM, a=ease(t, .2, .6), bg=DARK)
    f = font(46, 'Bold')
    x = 140
    for i, s in enumerate(['loja', 'carnê', 'parcela nova no cartão']):
        b = ease(t, D * (.1 + i * .06), D * (.1 + i * .06) + .3)
        x = chip(d, (x, 300), s, f, CREAM, RED, b, DARK, pad=(32, 16)) + 20
    c = ease(t, D * .4, D * .4 + .5)
    card(d, (140, 440, 1780, 760), DARK, c, fill=DARK2, outline=False)
    text(d, (W / 2, 520), 'Antes de fevereiro, decida pra onde vai o aumento', font(48, 'DBlack'), CREAM, anchor='mm', a=c, bg=DARK2)
    text(d, (560, 650), 'tem dívida cara? quite', font(44, 'ExtraBold'), GREEN, anchor='mm', a=ease(t, D * .55, D * .55 + .4), bg=DARK2)
    text(d, (1360, 650), 'não tem? reserva', font(44, 'ExtraBold'), GREEN, anchor='mm', a=ease(t, D * .65, D * .65 + .4), bg=DARK2)
    e = ease(t, D * .82, D * .82 + .4)
    text(d, (W / 2, 900), 'aumento que vira parcela nova é só mais um boleto', font(52, 'DBlack'), YELLOW, anchor='mm', a=e, bg=DARK)
    return im


def s23(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .5)
    text(d, (560, 200), 'Vídeo anterior', font(44, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK)
    th = 'build/ep04/thumb.jpg'
    if os.path.exists(th):
        photo(im, th, (160, 260, 960, 710), radius=26, a=a, bg=DARK)
    text(d, (560, 780), 'PIS e dinheiro esquecido', font(44, 'ExtraBold'), CREAM, anchor='mm', a=a, bg=DARK)
    draw_ring(d, (1440, 300), 70, bg=DARK)
    text(d, (1440, 440), 'Brasil em Parcelas', font(64, 'DBlack'), CREAM, anchor='mm', a=ease(t, .3, .7), bg=DARK)
    c = ease(t, .5, .9)
    rrect(d, (1240, 510, 1640, 600), 45, fill=mix(DARK, RED, c))
    text(d, (1440, 555), 'INSCREVA-SE', font(44, 'DBlack'), CREAM, anchor='mm', a=c, bg=RED)
    b = ease(t, D * .55, D * .55 + .5)
    text(d, (1440, 730), 'O que você vai fazer', font(48, 'ExtraBold'), YELLOW, anchor='mm', a=b, bg=DARK)
    text(d, (1440, 795), 'com esses R$ 122?', font(48, 'ExtraBold'), YELLOW, anchor='mm', a=b, bg=DARK)
    text(d, (1440, 870), 'responde nos comentários', font(36, 'Medium'), MUTED, anchor='mm', a=b, bg=DARK)
    return im


SCENES = [s00, s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20,
          s21, s22, s23]
