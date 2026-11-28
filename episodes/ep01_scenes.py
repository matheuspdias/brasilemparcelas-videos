"""Ep01 — Seu carro vale menos do que a Tabela Fipe diz. Uma cena por fala (índice = fala em tts_in)."""
from engine.base import *

IMG = 'media/ep01/img/'
CR = {k: None for k in ()}


def cr(*names):
    return credit_line('ep01', [n + '.jpg' for n in names])



def s00(t, D):  # gancho: Fipe -2,4% vs venda real -9,3%
    im, d = canvas(DARK)
    text(d, (W / 2, 170), 'Carros usados de até 3 anos · 1º semestre de 2026', font(40, 'SemiBold'), MUTED,
         anchor='mm', a=ease(t, 0, .5), bg=DARK)
    for i, (lab, val, col, t0) in enumerate([('Tabela Fipe', 2.4, CREAM, .4), ('Venda real', 9.3, RED, D * .42)]):
        cx = 560 + i * 800
        a = ease(t, t0, t0 + .5)
        rrect(d, (cx - 330, 300, cx + 330, 760), 36, fill=mix(DARK, DARK2, a))
        text(d, (cx, 380), lab, font(52, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK2)
        v = val * ease(t, t0, t0 + 1.2)
        text(d, (cx, 560), '−' + number(v) + '%', font(190, 'DBlack'), col, anchor='mm', a=a, bg=DARK2)
    a = ease(t, D * .78, D * .78 + .5)
    text(d, (W / 2, 880), 'Quase 4 vezes mais', font(64, 'ExtraBold'), YELLOW, anchor='mm', a=a, bg=DARK)
    source(d, 'Auto Avaliar, via g1 (jan–jun/2026)')
    return im


def s01(t, D):  # "o motivo tem nome... China"
    im, d = canvas(DARK)
    a = ease(t, 0, .5)
    for i, ln in enumerate(['Olhou a Fipe e achou que seu carro', 'ainda vale o que valia?']):
        text(d, (W / 2, 300 + i * 80), ln, font(62, 'Bold'), CREAM, anchor='mm', a=a, bg=DARK)
    b = ease(t, D * .55, D * .55 + .6)
    text(d, (W / 2, 520), 'O motivo:', font(56, 'SemiBold'), MUTED, anchor='mm', a=b, bg=DARK)
    sc = 0.85 + 0.15 * b
    text(d, (W / 2, 690), 'CHINA', font(int(230 * sc), 'DBlack'), RED, anchor='mm', a=b, bg=DARK)
    brand(d)
    return im


def s02(t, D):  # agenda
    im, d = canvas(CREAM)
    text(d, (160, 200), 'Neste vídeo', font(44, 'SemiBold'), MUTED_L, a=ease(t, 0, .4), bg=CREAM)
    items = ['O que está acontecendo', 'Quais carros perderam mais', 'Quais estão segurando o preço',
             'O que fazer se vai vender ou comprar']
    for i, s in enumerate(items):
        t0 = .4 + i * (D * .8 / len(items))
        a = ease(t, t0, t0 + .45)
        y = 330 + i * 150
        draw_ring(d, (200, y + 30), 34, bg=CREAM, filled=i + 1, cur=False) if a > .5 else None
        slide_text(d, (290, y), f'{i + 1}. {s}', font(68, 'Bold'), INK, t, t0, CREAM)
    return im


def s03(t, D):  # Brasil maior importador
    im, d = canvas(DARK)
    text(d, (160, 150), 'Maiores compradores de carros chineses', font(56, 'Bold'), CREAM, a=ease(t, 0, .4), bg=DARK)
    text(d, (160, 225), '1º semestre de 2026', font(36, 'Medium'), MUTED, a=ease(t, 0, .4), bg=DARK)
    rows = [('1º', 'Brasil', GREEN), ('', 'Rússia', MUTED), ('', 'Bélgica', MUTED)]
    for i, (pos, name, col) in enumerate(rows):
        t0 = .5 + (2 - i) * (D * .22) if i else .6
        a = ease(t, t0, t0 + .5)
        y = 380 + i * 170
        wbar = (1300 - i * 260) * a
        rrect(d, (160, y, 160 + max(wbar, 1), y + 120), 24, fill=mix(DARK, col if i == 0 else DARK2, a))
        text(d, (200, y + 60), name, font(60, 'ExtraBold'), DARK if i == 0 else CREAM, anchor='lm', a=a,
             bg=col if i == 0 else DARK2)
    a = ease(t, .6, 1.2)
    text(d, (1680, 440), '#1', font(150, 'DBlack'), YELLOW, anchor='mm', a=a, bg=DARK)
    source(d, 'Conselho Empresarial Brasil-China, via Tribuna PR · ordem do ranking, sem escala')
    brand(d)
    return im


def s04(t, D):  # 21,4% = 1 em cada 5
    im, d = canvas(CREAM)
    v = 21.4 * ease(t, .2, 1.6)
    text(d, (160, 160), 'Fatia das marcas chinesas nos emplacamentos', font(48, 'Bold'), INK, a=ease(t, 0, .4), bg=CREAM)
    text(d, (160, 240), 'setembro de 2026', font(34, 'Medium'), MUTED_L, a=ease(t, 0, .4), bg=CREAM)
    text(d, (160, 470), number(v) + '%', font(230, 'DBlack'), GREEN_D, anchor='lm', bg=CREAM)
    a = ease(t, D * .35, D * .35 + .5)
    text(d, (170, 640), 'mais que o dobro de um ano antes', font(48, 'SemiBold'), INK, a=a, bg=CREAM)
    for i in range(5):
        t0 = D * .55 + i * .18
        a = ease(t, t0, t0 + .35)
        if a <= 0:
            continue
        col = RED if i == 4 else (176, 168, 148)
        car(d, 160 + i * 330, 930 - (1 - a) * 30, 280, mix(CREAM, col, a), kind='hatch')
    a = ease(t, D * .8, D * .8 + .4)
    text(d, (1720, 470), '1 em cada 5', font(64, 'ExtraBold'), RED, anchor='rm', a=a, bg=CREAM)
    text(d, (1720, 545), 'carros zero é chinês', font(40, 'SemiBold'), INK, anchor='rm', a=a, bg=CREAM)
    source(d, 'Bright Consulting, via AutoPapo', bg=CREAM)
    return im


def s05(t, D):  # Dolphin Mini
    im, d = canvas(DARK)
    a = ease(t, 0, .6)
    photo(im, IMG + 'dolphin_mini_3.jpg', (100, 180, 980, 860), zoom=1.0 + .05 * t / D, a=a)
    photo_credit(d, cr('dolphin_mini_3') + ' · na Europa, Dolphin Surf')
    text(d, (1060, 300), 'BYD Dolphin Mini', font(76, 'ExtraBold'), CREAM, a=ease(t, .3, .8), bg=DARK)
    text(d, (1060, 400), 'elétrico · cerca de R$ 100 mil', font(44, 'Medium'), MUTED, a=ease(t, .5, 1), bg=DARK)
    b = ease(t, D * .45, D * .45 + .5)
    rrect(d, (1060, 520, 1760, 760), 30, fill=mix(DARK, YELLOW, b))
    text(d, (1110, 590), '#1', font(110, 'DBlack'), DARK, anchor='lm', a=b, bg=YELLOW)
    text(d, (1290, 565), 'carro mais emplacado', font(40, 'Bold'), DARK, a=b, bg=YELLOW)
    text(d, (1290, 620), 'do Brasil em fevereiro', font(40, 'Bold'), DARK, a=b, bg=YELLOW)
    source(d, 'Fenabrave, via Tribuna PR')
    brand(d)
    return im


def s06(t, D):  # mais tecnologia por menos dinheiro -> montadoras baixam preço
    im, d = canvas(CREAM)
    a = ease(t, 0, .5)
    text(d, (W / 2, 260), 'Mais tecnologia', font(96, 'DBlack'), GREEN_D, anchor='mm', a=a, bg=CREAM)
    text(d, (W / 2, 380), 'por menos dinheiro', font(96, 'DBlack'), INK, anchor='mm', a=a, bg=CREAM)
    p = ease(t, D * .4, D * .4 + .7)
    arrow(d, (W / 2, 470), (W / 2, 640), RED, width=14, head=40, prog=p)
    b = ease(t, D * .6, D * .6 + .5)
    text(d, (W / 2, 780), 'montadoras tradicionais baixam o preço', font(64, 'Bold'), RED, anchor='mm', a=b, bg=CREAM)
    return im


def s07(t, D):  # descontos
    im, d = canvas(DARK)
    text(d, (140, 130), 'E baixaram', font(64, 'ExtraBold'), CREAM, a=ease(t, 0, .4), bg=DARK)
    rows = [('Mitsubishi Outlander híbrido', 'até −R$ 55 mil', .5),
            ('Jeep Compass Sport', 'R$ 174 mil → R$ 147 mil', D * .3),
            ('Preço médio pago por carro novo', '−3,5%', D * .62)]
    for i, (a_, b_, t0) in enumerate(rows):
        a = ease(t, t0, t0 + .5)
        y = 290 + i * 210
        rrect(d, (140, y, 1780, y + 170), 28, fill=mix(DARK, DARK2, a))
        tx = 200
        if i < 2:
            photo(im, IMG + ['outlander_0.jpg', 'compass_0.jpg'][i], (155, y + 15, 375, y + 155), radius=18, a=a,
                  bg=DARK2)
            tx = 410
        text(d, (tx, y + 85), a_, font(52, 'Bold'), CREAM, anchor='lm', a=a, bg=DARK2)
        text(d, (1730, y + 85), b_, font(60, 'ExtraBold'), YELLOW if i < 2 else GREEN, anchor='rm', a=a, bg=DARK2)
    a = ease(t, D * .62, D * .62 + .5)
    text(d, (200, 960), 'primeira queda em seis anos (2025 → jun/2026)', font(34, 'Medium'), MUTED, a=a, bg=DARK)
    source(d, 'Auto Avaliar e Bright Consulting, via Itatiaia (mai–ago/2026)' if t < 0 else '', a=0)
    source(d, 'Auto Avaliar e Bright Consulting, via Itatiaia')
    photo_credit(d, cr('outlander_0', 'compass_0'))
    return im


def s08(t, D):  # efeito colateral na sua garagem
    im, d = canvas(DARK)
    a = ease(t, 0, .5)
    text(d, (W / 2, 220), 'Carro novo mais barato?', font(80, 'ExtraBold'), CREAM, anchor='mm', a=a, bg=DARK)
    b = ease(t, D * .45, D * .45 + .5)
    # garagem
    gx, gy = 560, 360
    d.polygon([(gx, gy + 120), (W / 2, gy), (W - gx, gy + 120)], fill=mix(DARK, LINE, b))
    rrect(d, (gx + 40, gy + 120, W - gx - 40, gy + 560), 10, fill=mix(DARK, DARK2, b))
    if b > 0:
        car(d, gx + 140, gy + 530, W - 2 * gx - 280, mix(DARK2, (150, 150, 160), b), kind='suv')
    c = ease(t, D * .7, D * .7 + .4)
    text(d, (W / 2, 990), 'O efeito colateral está na sua garagem', font(56, 'Bold'), YELLOW, anchor='mm', a=c, bg=DARK)
    return im


def s09(t, D):  # âncora 150 vs 145
    im, d = canvas(CREAM)
    text(d, (W / 2, 150), 'A âncora do preço do usado é o carro novo', font(56, 'Bold'), INK, anchor='mm',
         a=ease(t, 0, .4), bg=CREAM)
    for i, (lab, val, col, t0) in enumerate([('Zero km', 'R$ 150 mil', GREEN_D, .4),
                                              ('Igual, com 2 anos', 'R$ 145 mil', MUTED_L, D * .35)]):
        cx = 540 + i * 840
        a = ease(t, t0, t0 + .5)
        car(d, cx - 280, 640, 560, mix(CREAM, col, a), kind='suv')
        text(d, (cx, 720), lab, font(46, 'SemiBold'), INK, anchor='mm', a=a, bg=CREAM)
        text(d, (cx, 800), val, font(80, 'ExtraBold'), col, anchor='mm', a=a, bg=CREAM)
    b = ease(t, D * .7, D * .7 + .4)
    if b > 0:
        cross(d, (1380, 440), 300 * b, RED, width=22)
        text(d, (1380, 940), 'Ninguém compra', font(64, 'ExtraBold'), RED, anchor='mm', a=b, bg=CREAM)
    return im


def s10(t, D):  # dominó
    im, d = canvas(DARK)
    text(d, (W / 2, 170), 'Efeito dominó', font(80, 'ExtraBold'), CREAM, anchor='mm', a=ease(t, 0, .4), bg=DARK)
    boxes = ['Carro zero\nmais barato', 'Seminovo\nprecisa cair', 'Usado mais velho\ncai junto']
    for i, s in enumerate(boxes):
        t0 = .3 + i * D * .27
        a = ease(t, t0, t0 + .5)
        x0 = 120 + i * 600
        col = [GREEN, YELLOW, RED][i]
        rrect(d, (x0, 400, x0 + 480, 680), 32, fill=mix(DARK, col, a))
        text(d, (x0 + 240, 540), s, font(44, 'ExtraBold'), DARK, anchor='mm', a=a, bg=col)
        if i < 2:
            arrow(d, (x0 + 495, 540), (x0 + 585, 540), CREAM, width=10, head=26,
                  prog=ease(t, t0 + .4, t0 + .9))
    return im


def s11(t, D):  # mesma faixa de preço
    im, d = canvas(CREAM)
    text(d, (W / 2, 140), 'Faixa de R$ 100 mil a R$ 150 mil', font(64, 'ExtraBold'), INK, anchor='mm',
         a=ease(t, 0, .4), bg=CREAM)
    a = ease(t, .3, .9)
    car(d, 160, 640, 640, mix(CREAM, (130, 130, 140), a), kind='suv')
    text(d, (480, 730), 'SUV a combustão', font(48, 'Bold'), INK, anchor='mm', a=a, bg=CREAM)
    text(d, (480, 795), '2 a 3 anos de uso', font(40, 'Medium'), MUTED_L, anchor='mm', a=a, bg=CREAM)
    text(d, (W / 2, 520), 'vs', font(80, 'DBlack'), MUTED_L, anchor='mm', a=ease(t, D * .3, D * .3 + .3), bg=CREAM)
    b = ease(t, D * .35, D * .35 + .6)
    car(d, 1120, 640, 640, mix(CREAM, (90, 150, 200), b), kind='hatch')
    text(d, (1440, 730), 'Elétrico chinês', font(48, 'Bold'), INK, anchor='mm', a=b, bg=CREAM)
    text(d, (1440, 795), 'zero km', font(40, 'Medium'), MUTED_L, anchor='mm', a=b, bg=CREAM)
    c = ease(t, D * .72, D * .72 + .4)
    rrect(d, (1100, 870, 1780, 960), 45, fill=mix(CREAM, GREEN_D, c))
    text(d, (1440, 915), 'muita gente escolhe este', font(40, 'Bold'), CREAM, anchor='mm', a=c, bg=GREEN_D)
    return im


def s12(t, D):  # IBV 22,2%
    im, d = canvas(DARK)
    text(d, (160, 170), 'Desvalorização de carros a combustão', font(54, 'Bold'), CREAM, a=ease(t, 0, .4), bg=DARK)
    text(d, (160, 245), 'comparáveis aos elétricos lançados em 2023, até setembro de 2026', font(36, 'Medium'),
         MUTED, a=ease(t, 0, .4), bg=DARK)
    v = 22.2 * ease(t, .4, 2.0)
    text(d, (160, 560), '−' + number(v) + '%', font(260, 'DBlack'), RED, anchor='lm', bg=DARK)
    p = ease(t, .4, 2.0)
    rrect(d, (160, 760, 1760, 830), 35, fill=DARK2)
    rrect(d, (160, 760, 160 + max(70, 1600 * (1 - .222 * p)), 830), 35, fill=GREEN)
    text(d, (160, 880), 'valor que sobrou', font(34, 'Medium'), MUTED, bg=DARK)
    source(d, 'IBV Auto (Banco BV), via AutoPapo')
    brand(d)
    return im


def s13(t, D):  # outros fatores
    im, d = canvas(CREAM)
    text(d, (160, 170), 'Para ser justo: a China não é a única culpada', font(58, 'ExtraBold'), INK,
         a=ease(t, 0, .4), bg=CREAM)
    items = ['Crédito caro', 'Inadimplência', 'Orçamento apertado das famílias']
    for i, s in enumerate(items):
        t0 = .5 + i * D * .14
        a = ease(t, t0, t0 + .4)
        y = 330 + i * 120
        d.ellipse((170, y + 18, 200, y + 48), fill=mix(CREAM, MUTED_L, a))
        slide_text(d, (230, y), s, font(56, 'Bold'), MUTED_L, t, t0, CREAM)
    b = ease(t, D * .7, D * .7 + .5)
    rrect(d, (160, 740, 1760, 900), 30, fill=mix(CREAM, RED, b))
    text(d, (W / 2, 820), 'Os chineses foram o empurrão que mudou a referência de preço', font(50, 'Bold'), CREAM,
         anchor='mm', a=b, bg=RED)
    source(d, 'Roberto Padovani, economista-chefe do BV, via O Hoje', bg=CREAM)
    return im


def s14(t, D):  # Fipe = preços anunciados
    im, d = canvas(DARK)
    a = ease(t, 0, .5)
    text(d, (W / 2, 190), 'O que quase ninguém te conta', font(60, 'Bold'), YELLOW, anchor='mm', a=a, bg=DARK)
    for i, (h, s, col, t0) in enumerate([('Tabela Fipe', 'média de preços\nANUNCIADOS', MUTED, D * .25),
                                         ('Preço real', 'o que o carro foi\nVENDIDO de verdade', GREEN, D * .6)]):
        cx = 540 + i * 840
        b = ease(t, t0, t0 + .5)
        rrect(d, (cx - 360, 340, cx + 360, 800), 36, fill=mix(DARK, DARK2, b), outline=mix(DARK, col, b), width=4)
        text(d, (cx, 440), h, font(64, 'ExtraBold'), col, anchor='mm', a=b, bg=DARK2)
        text(d, (cx, 620), s, font(52, 'Bold'), CREAM, anchor='mm', a=b, bg=DARK2)
    text(d, (W / 2, 570), '≠', font(140, 'DBlack'), RED, anchor='mm', a=ease(t, D * .6, D * .6 + .4), bg=DARK)
    return im


def s15(t, D):  # 25 mais procurados: -10,2 vs -4
    im, d = canvas(CREAM)
    text(d, (160, 150), 'Os 25 usados mais procurados do país', font(56, 'ExtraBold'), INK, a=ease(t, 0, .4), bg=CREAM)
    text(d, (160, 225), 'queda de preço em 12 meses, até agosto de 2026', font(36, 'Medium'), MUTED_L,
         a=ease(t, 0, .4), bg=CREAM)
    base = 380
    scale = 880 / 10.2
    for i, (lab, v, col, t0) in enumerate([('Tabela Fipe', 4.0, MUTED_L, D * .55), ('Preço negociado', 10.2, RED, D * .3)]):
        y = base + i * 230
        p = ease(t, t0, t0 + .9)
        text(d, (160, y + 70), lab, font(48, 'Bold'), INK, anchor='lm', a=ease(t, t0, t0 + .3), bg=CREAM)
        if p > 0:
            rrect(d, (620, y + 20, 620 + max(40, v * scale * p), y + 120), 20, fill=col)
            text(d, (640 + v * scale * p, y + 70), '−' + number(v * p) + '%', font(64, 'DBlack'), col,
                 anchor='lm', bg=CREAM)
    source(d, 'Auto Avaliar, via O Hoje', bg=CREAM)
    return im


def s16(t, D):  # 76,2% das referências em queda
    im, d = canvas(DARK)
    text(d, (140, 150), 'Em outubro, a Fipe começou a alcançar', font(56, 'ExtraBold'), CREAM, a=ease(t, 0, .4), bg=DARK)
    p = ease(t, D * .35, D * .35 + 1.6)
    n = int(round(76.2 * p))
    for k in range(100):
        r, c = divmod(k, 10)
        x = 140 + c * 62
        y = 300 + r * 62
        col = RED if k < n else DARK2
        rrect(d, (x, y, x + 50, y + 50), 8, fill=col)
    text(d, (980, 520), number(76.2 * p) + '%', font(200, 'DBlack'), RED, anchor='lm', bg=DARK)
    a = ease(t, D * .35, D * .35 + .5)
    text(d, (990, 660), 'dos preços de referência', font(46, 'Bold'), CREAM, a=a, bg=DARK)
    text(d, (990, 720), 'de automóveis caíram no mês', font(46, 'Bold'), CREAM, a=a, bg=DARK)
    source(d, 'Tabela Fipe, via A Tarde')
    brand(d)
    return im


def s17(t, D):  # ranking 2025
    im, d = canvas(CREAM)
    text(d, (160, 140), 'Quem mais perdeu: modelos 2025', font(60, 'ExtraBold'), INK, a=ease(t, 0, .4), bg=CREAM)
    text(d, (160, 215), 'queda no preço negociado', font(36, 'Medium'), MUTED_L, a=ease(t, 0, .4), bg=CREAM)
    rows = [('Toyota Corolla', 21.2, 'corolla_1'), ('Volkswagen T-Cross', 20.9, 'tcross_0'),
            ('Honda HR-V', 20.0, 'hrv_0')]
    for i, (n_, v, ph) in enumerate(rows):
        t0 = D * .3 + i * D * .2
        p = ease(t, t0, t0 + .8)
        y = 330 + i * 190
        photo(im, IMG + ph + '.jpg', (160, y - 15, 360, y + 135), radius=18, a=ease(t, t0, t0 + .3), bg=CREAM)
        text(d, (390, y + 60), n_, font(46, 'Bold'), INK, anchor='lm', a=ease(t, t0, t0 + .3), bg=CREAM)
        if p > 0:
            rrect(d, (900, y + 10, 900 + 32 * v * p, y + 110), 20, fill=RED)
            text(d, (920 + 32 * v * p, y + 60), '−' + number(v * p) + '%', font(60, 'DBlack'), RED, anchor='lm', bg=CREAM)
    source(d, 'Auto Avaliar, via Itatiaia', bg=CREAM)
    photo_credit(d, cr('corolla_1', 'tcross_0', 'hrv_0'), bg=CREAM)
    return im


def s18(t, D):  # quem comprou SUV em 2023
    im, d = canvas(DARK)
    text(d, (140, 130), 'Quem comprou SUV em 2023', font(60, 'ExtraBold'), CREAM, a=ease(t, 0, .4), bg=DARK)
    hdr = ease(t, .2, .6)
    for x, h in [(360, 'Modelo'), (900, 'Pagou'), (1220, 'Fipe mar/2026'), (1590, 'Perda')]:
        text(d, (x, 260), h, font(34, 'SemiBold'), MUTED, a=hdr, bg=DARK)
    rows = [('BYD Song Plus', 'R$ 270 mil', 'R$ 164 mil', '−39%', D * .12),
            ('Jeep Compass', 'R$ 231 mil', 'R$ 156 mil', '−32%', D * .5)]
    for i, (m, p_, f_, l_, t0) in enumerate(rows):
        a = ease(t, t0, t0 + .5)
        y = 320 + i * 200
        rrect(d, (120, y, 1800, y + 160), 26, fill=mix(DARK, DARK2, a))
        photo(im, IMG + ['songplus_0.jpg', 'compass_0.jpg'][i], (135, y + 15, 335, y + 145), radius=16, a=a, bg=DARK2)
        text(d, (360, y + 80), m, font(48, 'Bold'), CREAM, anchor='lm', a=a, bg=DARK2)
        text(d, (900, y + 80), p_, font(48, 'SemiBold'), MUTED, anchor='lm', a=a, bg=DARK2)
        text(d, (1220, y + 80), f_, font(48, 'Bold'), CREAM, anchor='lm', a=a, bg=DARK2)
        text(d, (1590, y + 80), l_, font(60, 'DBlack'), RED, anchor='lm', a=a, bg=DARK2)
    b = ease(t, D * .8, D * .8 + .5)
    text(d, (140, 820), 'Até os chineses desvalorizam quando a marca corta o preço do modelo novo',
         font(42, 'Bold'), YELLOW, a=b, bg=DARK)
    source(d, 'Motorshow (compra em 2023, Fipe de março de 2026)')
    photo_credit(d, cr('songplus_0', 'compass_0'))
    return im


def s19(t, D):  # Corolla Cross híbrido -18,7 metade
    im, d = canvas(CREAM)
    text(d, (160, 150), 'No mesmo período', font(60, 'ExtraBold'), INK, a=ease(t, 0, .4), bg=CREAM)
    rows = [('BYD Song Plus', 39.1, RED, 'songplus_0'), ('Toyota Corolla Cross híbrido', 18.7, GREEN_D, 'corollacross_3')]
    for i, (n_, v, col, ph) in enumerate(rows):
        t0 = .3 + i * D * .3
        p = ease(t, t0, t0 + .8)
        y = 300 + i * 250
        photo(im, IMG + ph + '.jpg', (160, y, 420, y + 170), radius=18, a=ease(t, t0, t0 + .3), bg=CREAM)
        text(d, (450, y + 10), n_, font(44, 'Bold'), INK, a=ease(t, t0, t0 + .3), bg=CREAM)
        if p > 0:
            rrect(d, (450, y + 80, 450 + 30 * v * p, y + 160), 20, fill=col)
            text(d, (470 + 30 * v * p, y + 120), '−' + number(v * p) + '%', font(58, 'DBlack'), col, anchor='lm', bg=CREAM)
    b = ease(t, D * .7, D * .7 + .4)
    text(d, (1760, 900), 'Metade', font(110, 'DBlack'), GREEN_D, anchor='rm', a=b, bg=CREAM)
    source(d, 'Motorshow', bg=CREAM)
    photo_credit(d, cr('songplus_0', 'corollacross_3'), bg=CREAM)
    return im


def s20(t, D):  # populares: boa e ruim
    im, d = canvas(DARK)
    text(d, (W / 2, 120), 'E os populares?', font(70, 'ExtraBold'), CREAM, anchor='mm', a=ease(t, 0, .4), bg=DARK)
    a = ease(t, D * .15, D * .15 + .5)
    rrect(d, (120, 220, 930, 900), 32, fill=mix(DARK, DARK2, a))
    text(d, (170, 270), 'A boa', font(54, 'ExtraBold'), GREEN, a=a, bg=DARK2)
    for i, s in enumerate(['Onix', 'Kwid', 'Fox']):
        y = 400 + i * 110
        if a > .3:
            check(d, (200, y + 30), 50, GREEN, width=10)
        text(d, (260, y), s, font(58, 'Bold'), CREAM, a=a, bg=DARK2)
    text(d, (170, 780), 'seguraram o índice de\nusados no meio do ano', font(36, 'Medium'), MUTED, a=a, bg=DARK2)
    b = ease(t, D * .5, D * .5 + .5)
    rrect(d, (990, 220, 1800, 900), 32, fill=mix(DARK, DARK2, b))
    text(d, (1040, 270), 'A ruim', font(54, 'ExtraBold'), RED, a=b, bg=DARK2)
    text(d, (1040, 400), '16 estados', font(96, 'DBlack'), RED, a=b, bg=DARK2)
    text(d, (1040, 520), 'com queda no preço\ndos usados em julho', font(40, 'Bold'), CREAM, a=b, bg=DARK2)
    c = ease(t, D * .75, D * .75 + .4)
    text(d, (1040, 700), 'Onix, Gol, Uno e Kwid\ncomeçam a perder força', font(38, 'Medium'), YELLOW, a=c, bg=DARK2)
    source(d, 'Garagem360 e O Povo')
    return im


def s21(t, D):  # resumo da regra
    im, d = canvas(CREAM)
    text(d, (160, 150), 'Resumindo', font(56, 'Bold'), MUTED_L, a=ease(t, 0, .3), bg=CREAM)
    lines = [('Mais novo', .3), ('Mais caro', D * .18), ('Concorre com chinês', D * .34)]
    for i, (s, t0) in enumerate(lines):
        y = 260 + i * 130
        slide_text(d, (160, y), s, font(84, 'DBlack'), INK, t, t0, CREAM)
    a = ease(t, D * .5, D * .5 + .4)
    arrow(d, (1120, 420), (1260, 420), RED, width=14, head=36, prog=a)
    text(d, (1300, 420), 'perdeu\nmais', font(96, 'DBlack'), RED, anchor='lm', a=a, bg=CREAM)
    b = ease(t, D * .72, D * .72 + .4)
    rrect(d, (160, 740, 1760, 900), 30, fill=mix(CREAM, GREEN_D, b))
    text(d, (W / 2, 820), 'Popular antigo: protegido. Por enquanto.', font(58, 'ExtraBold'), CREAM, anchor='mm', a=b,
         bg=GREEN_D)
    return im


def s22(t, D):  # se vai vender
    im, d = canvas(DARK)
    text(d, (140, 130), 'Se você vai vender', font(72, 'DBlack'), YELLOW, a=ease(t, 0, .4), bg=DARK)
    items = ['A Fipe é o teto, não o preço de venda',
             'Pesquise anúncios iguais ao seu na sua cidade',
             'Veja há quanto tempo eles estão parados',
             'Segurar esperando o preço voltar pode sair caro']
    for i, s in enumerate(items):
        t0 = .4 + i * D * .2
        a = ease(t, t0, t0 + .4)
        y = 300 + i * 150
        rrect(d, (140, y, 1780, y + 120), 24, fill=mix(DARK, DARK2, a))
        if a > .3:
            check(d, (210, y + 62), 44, GREEN, width=9)
        text(d, (270, y + 60), s, font(48, 'Bold'), CREAM, anchor='lm', a=a, bg=DARK2)
    source(d, 'Jackson Bittencourt (PUCPR), via Gazeta do Povo, sobre a volta dos preços')
    return im


def s23(t, D):  # se vai comprar: bom momento + armadilha
    im, d = canvas(CREAM)
    text(d, (140, 150), 'Se você vai comprar', font(72, 'DBlack'), GREEN_D, a=ease(t, 0, .4), bg=CREAM)
    text(d, (140, 280), 'Um dos melhores momentos dos últimos anos', font(56, 'Bold'), INK, a=ease(t, .4, .9), bg=CREAM)
    b = ease(t, D * .6, D * .6 + .5)
    cx, cy = W / 2, 660
    d.polygon([(cx, cy - 190), (cx + 210, cy + 170), (cx - 210, cy + 170)], fill=mix(CREAM, YELLOW, b))
    text(d, (cx, cy + 50), '!', font(220, 'DBlack'), INK, anchor='mm', a=b, bg=YELLOW)
    text(d, (cx, 940), 'Mas cuidado com uma armadilha', font(54, 'ExtraBold'), RED, anchor='mm', a=b, bg=CREAM)
    return im


def s24(t, D):  # Taos financiado vs Compass zero
    im, d = canvas(DARK)
    text(d, (W / 2, 120), 'Custo total no fim do financiamento', font(58, 'ExtraBold'), CREAM, anchor='mm',
         a=ease(t, 0, .4), bg=DARK)
    cols = [('VW Taos seminovo', 'financiado a 1,6% ao mês', 178, RED, D * .25),
            ('Jeep Compass zero', 'com desconto', 147, GREEN, D * .45)]
    for i, (h, s, v, col, t0) in enumerate(cols):
        x0 = 330 + i * 760
        p = ease(t, t0, t0 + .9)
        hb = 2.6 * v * p
        rrect(d, (x0, 860 - hb, x0 + 500, 860), 24, fill=col) if hb > 30 else None
        text(d, (x0 + 250, 830 - hb - 40), f'~R$ {int(v * p)} mil', font(64, 'DBlack'), col, anchor='mm',
             a=ease(t, t0, t0 + .3), bg=DARK)
        text(d, (x0 + 250, 915), h, font(44, 'Bold'), CREAM, anchor='mm', a=ease(t, t0, t0 + .3), bg=DARK)
        text(d, (x0 + 250, 970), s, font(34, 'Medium'), MUTED, anchor='mm', a=ease(t, t0, t0 + .3), bg=DARK)
    photo(im, IMG + 'taos_3.jpg', (30, 560, 310, 760), radius=18, a=ease(t, D * .25, D * .25 + .3))
    photo(im, IMG + 'compass_0.jpg', (1610, 560, 1890, 760), radius=18, a=ease(t, D * .45, D * .45 + .3))
    photo_credit(d, cr('taos_3', 'compass_0'))
    c = ease(t, D * .65, D * .65 + .4)
    rrect(d, (720, 190, 1200, 280), 45, fill=mix(DARK, YELLOW, c))
    text(d, (960, 235), '~R$ 31 mil a mais', font(48, 'ExtraBold'), DARK, anchor='mm', a=c, bg=YELLOW)
    e = ease(t, D * .85, D * .85 + .3)
    text(d, (W - 80, 190), 'Compare o custo final,\nnão a parcela', font(34, 'Bold'), YELLOW, anchor='ra', a=e, bg=DARK)
    source(d, 'Auto Avaliar, via Itatiaia (exemplo com entrada de R$ 88 mil)')
    return im


def s25(t, D):  # chinês usado
    im, d = canvas(CREAM)
    text(d, (140, 150), 'Pensando num chinês usado?', font(64, 'ExtraBold'), INK, a=ease(t, 0, .4), bg=CREAM)
    for i, (h, s, col, t0, ok) in enumerate([('Comprar usado', 'a maior perda já ficou\ncom o primeiro dono', GREEN_D, D * .35, True),
                                             ('Comprar zero para\nrevender logo', 'você é o primeiro dono\nque perde', RED, D * .65, False)]):
        x0 = 140 + i * 840
        a = ease(t, t0, t0 + .5)
        rrect(d, (x0, 300, x0 + 800, 860), 32, fill=mix(CREAM, (255, 252, 244), a), outline=mix(CREAM, col, a), width=5)
        if a > .3:
            (check if ok else cross)(d, (x0 + 110, 420), 80, col, width=16)
        text(d, (x0 + 200, 420), h, font(52, 'ExtraBold'), col, anchor='lm', a=a, bg=(255, 252, 244))
        text(d, (x0 + 60, 620), s, font(48, 'Bold'), INK, a=a, bg=(255, 252, 244))
    return im


def s26(t, D):  # vai voltar? fábricas no Brasil
    im, d = canvas(DARK)
    text(d, (W / 2, 140), 'Esse preço vai voltar?', font(76, 'DBlack'), CREAM, anchor='mm', a=ease(t, 0, .4), bg=DARK)
    text(d, (W / 2, 240), 'Não tão cedo', font(60, 'ExtraBold'), RED, anchor='mm', a=ease(t, D * .2, D * .2 + .4), bg=DARK)
    for i, (city, uf, t0) in enumerate([('Camaçari', 'Bahia', D * .4), ('Iracemápolis', 'São Paulo', D * .55)]):
        cx = 620 + i * 680
        a = ease(t, t0, t0 + .5)
        py = 520 - (1 - a) * 40
        d.ellipse((cx - 50, py - 50, cx + 50, py + 50), fill=mix(DARK, YELLOW, a))
        d.polygon([(cx - 36, py + 30), (cx + 36, py + 30), (cx, py + 120)], fill=mix(DARK, YELLOW, a))
        d.ellipse((cx - 18, py - 18, cx + 18, py + 18), fill=DARK)
        text(d, (cx, 720), city, font(60, 'ExtraBold'), CREAM, anchor='mm', a=a, bg=DARK)
        text(d, (cx, 790), uf, font(40, 'Medium'), MUTED, anchor='mm', a=a, bg=DARK)
    b = ease(t, D * .75, D * .75 + .4)
    text(d, (W / 2, 930), 'Fábricas chinesas aqui: carro chinês mais competitivo, não menos', font(44, 'Bold'), YELLOW,
         anchor='mm', a=b, bg=DARK)
    source(d, 'AutoPapo')
    return im


def s27(t, D):  # opinião
    im, d = canvas(CREAM)
    text(d, (140, 160), '“', font(260, 'DBlack'), GREEN_D, a=ease(t, 0, .4), bg=CREAM)
    parts = [('A Fipe deixou de ser referência para esses carros.', INK, .2),
             ('Ninguém vai pagar Fipe num carro com menos tecnologia.', INK, D * .3),
             ('O chinês entrega muito mais pelo mesmo dinheiro.', GREEN_D, D * .7)]
    y = 380
    for s, col, t0 in parts:
        for ln in wrap(s, font(64, 'ExtraBold'), 1500):
            slide_text(d, (220, y), ln, font(64, 'ExtraBold'), col, t, t0, CREAM)
            y += 84
        y += 40
    text(d, (220, 1000), 'Opinião do canal', font(34, 'SemiBold'), MUTED_L, a=ease(t, .4, .8), bg=CREAM)
    return im


def s28(t, D):  # CTA
    im, d = canvas(DARK)
    p = ease(t, 0, 1.2)
    draw_ring(d, (W / 2, 330), 170, prog=p)
    a = ease(t, .6, 1.1)
    text(d, (W / 2, 590), 'Brasil em Parcelas', font(96, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    text(d, (W / 2, 680), 'as contas e as notícias que mexem no seu bolso', font(42, 'Medium'), MUTED, anchor='mm',
         a=a, bg=DARK)
    b = ease(t, D * .35, D * .35 + .4)
    rrect(d, (W / 2 - 230, 760, W / 2 + 230, 860), 50, fill=mix(DARK, RED, b))
    text(d, (W / 2, 810), 'Inscreva-se', font(52, 'ExtraBold'), CREAM, anchor='mm', a=b, bg=RED)
    c = ease(t, D * .7, D * .7 + .4)
    text(d, (W / 2, 950), 'Qual é o seu carro? Conta nos comentários', font(46, 'Bold'), YELLOW, anchor='mm', a=c,
         bg=DARK)
    return im


SCENES = [s00, s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19,
          s20, s21, s22, s23, s24, s25, s26, s27, s28]
