"""Ep02 — O imposto que muda em janeiro. Uma cena por fala (índice = fala em episodes/ep02/falas.json)."""
import os
from engine.base import *

IMG = 'media/ep02/img/'
PH = {}  # chave -> arquivo escolhido (preenchido em PICK)
PICK = {'congresso': 'congresso_3', 'tcu': 'tcu_0', 'feira': 'feira_0', 'supermercado': 'supermercado_0',
        'salao': 'manicure_0', 'botijao': 'botijao_0', 'zfm': 'zfm_0', 'manicure': 'manicure_0',
        'academia': 'academia_0', 'cerveja': 'cerveja_0', 'senado': 'senado_0'}


def ph(key):
    f = IMG + PICK[key] + '.jpg'
    return f if os.path.exists(f) else None


def cr(*keys):
    return credit_line('ep02', [PICK[k] + '.jpg' for k in keys])


def pic(im, d, key, box, t, D, a=1.0, bg=DARK, radius=28, credit=True):
    f = ph(key)
    if not f:
        rrect(d, box, radius, fill=mix(bg, DARK2 if bg == DARK else (226, 220, 204), a))
        return
    photo(im, f, box, radius=radius, zoom=1.0 + .05 * t / max(D, .1), a=a, bg=bg)
    if credit:
        photo_credit(d, cr(key), bg)


def chip(d, xy, s, f, fg, bgc, a, bg, pad=(34, 18), anchor='l'):
    x, y = xy
    w = d.textlength(s, font=f)
    h = f.size
    if anchor == 'm':
        x -= (w + 2 * pad[0]) / 2
    rrect(d, (x, y, x + w + 2 * pad[0], y + h + 2 * pad[1]), (h + 2 * pad[1]) // 2, fill=mix(bg, bgc, a))
    text(d, (x + pad[0], y + pad[1] + h / 2), s, f, fg, anchor='lm', a=a, bg=bgc)
    return x + w + 2 * pad[0]


def up(d, c, col, s=60, a=1.0, bg=DARK, down=False):
    x, y = c
    k = -1 if down else 1
    colr = mix(bg, col, a)
    d.polygon([(x, y - k * s / 2), (x - s / 2, y), (x - s / 5, y), (x - s / 5, y + k * s / 2), (x + s / 5, y + k * s / 2),
               (x + s / 5, y), (x + s / 2, y)], fill=colr)


# ---------------- 1. gancho ----------------

def s00(t, D):  # 30 dias: PIS e Cofins acabam, entra a CBS
    im, d = canvas(DARK)
    a = ease(t, 0, .5)
    rrect(d, (160, 200, 760, 820), 40, fill=mix(DARK, CREAM, a))
    rrect(d, (160, 200, 760, 330), 40, fill=mix(DARK, RED, a))
    d.rectangle((160, 290, 760, 330), fill=mix(DARK, RED, a))
    flip = ease(t, D * .12, D * .12 + .6)
    mon, day, yr = ('DEZEMBRO', '2', '2026') if flip < .5 else ('JANEIRO', '1º', '2027')
    text(d, (460, 265), mon, font(56, 'DBlack'), CREAM, anchor='mm', a=a, bg=RED)
    text(d, (460, 560), day, font(260, 'DBlack'), INK, anchor='mm', a=a * abs(flip * 2 - 1) if 0 < flip < 1 else a,
         bg=CREAM)
    text(d, (460, 750), yr, font(60, 'Bold'), MUTED_L, anchor='mm', a=a, bg=CREAM)
    text(d, (1000, 250), 'Deixam de existir:', font(48, 'SemiBold'), MUTED, a=ease(t, D * .2, D * .2 + .4), bg=DARK)
    for i, s in enumerate(['PIS', 'COFINS']):
        t0 = D * .28 + i * .35
        b = ease(t, t0, t0 + .4)
        y = 340 + i * 150
        text(d, (1000, y), s, font(110, 'DBlack'), CREAM, a=b, bg=DARK)
        st = ease(t, D * .5, D * .5 + .5)
        if st > 0:
            w = d.textlength(s, font=font(110, 'DBlack'))
            d.line((990, y + 62, 990 + (w + 20) * st, y + 62), fill=RED, width=14)
    c = ease(t, D * .7, D * .7 + .5)
    text(d, (1000, 700), 'Entra:', font(48, 'SemiBold'), MUTED, a=c, bg=DARK)
    text(d, (1180, 720), 'CBS', font(150, 'DBlack'), GREEN, anchor='lm', a=c, bg=DARK)
    brand(d)
    return im


def s01(t, D):  # sobe ou cai? depende
    im, d = canvas(CREAM)
    a = ease(t, 0, .5)
    text(d, (W / 2, 180), 'O preço vai subir ou cair?', font(84, 'DBlack'), INK, anchor='mm', a=a, bg=CREAM)
    b = ease(t, D * .22, D * .22 + .4)
    text(d, (W / 2, 290), 'Depende do que você compra', font(52, 'SemiBold'), MUTED_L, anchor='mm', a=b, bg=CREAM)
    cols = [('Tende a cair', GREEN_D, 'down', .42), ('Pode subir', RED, 'up', .58), ('Dinheiro de volta', YELLOW, 'cash', .72)]
    for i, (lab, col, kind, f0) in enumerate(cols):
        t0 = D * f0
        c = ease(t, t0, t0 + .45)
        x0 = 170 + i * 540
        rrect(d, (x0, 400 - 20 * (1 - c), x0 + 500, 880 - 20 * (1 - c)), 36, fill=mix(CREAM, DARK, c))
        cx = x0 + 250
        if kind == 'cash':
            text(d, (cx, 600), 'R$', font(150, 'DBlack'), col, anchor='mm', a=c, bg=DARK)
            text(d, (cx, 790), '~28 mi de famílias', font(40, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK)
        else:
            up(d, (cx, 600), col, 170, c, DARK, down=kind == 'down')
        text(d, (cx, 470), lab, font(50, 'ExtraBold'), CREAM, anchor='mm', a=c, bg=DARK)
    return im


def s02(t, D):  # item por item
    im, d = canvas(DARK)
    text(d, (W / 2, 260), 'Item por item', font(120, 'DBlack'), CREAM, anchor='mm', a=ease(t, 0, .4), bg=DARK)
    items = ['Produtos', 'Cesta básica', 'Serviços', 'Imposto do pecado', 'Cashback', 'MEI']
    f = font(46, 'Bold')
    ws = [d.textlength(s, font=f) + 68 for s in items]
    rows = [items[:3], items[3:]]
    k = 0
    for r, row in enumerate(rows):
        tot = sum(ws[k:k + len(row)]) + 30 * (len(row) - 1)
        x = W / 2 - tot / 2
        for s in row:
            t0 = .3 + k * min(.25, D / 10)
            c = ease(t, t0, t0 + .35)
            x = chip(d, (x, 480 + r * 130), s, f, DARK, [GREEN, GREEN, RED, YELLOW, YELLOW, CREAM][k], c, DARK) + 30
            k += 1
    brand(d)
    return im


# ---------------- 2. o que acontece em janeiro ----------------

def s03(t, D):  # 2023 aprovada, 2026 teste, 2027 começa de verdade
    im, d = canvas(DARK)
    pic(im, d, 'congresso', (0, 0, W, 560), t, D, a=ease(t, 0, .6), radius=0)
    d.rectangle((0, 560, W, H), fill=DARK)
    pts = [('2023', 'reforma aprovada', MUTED, .05), ('2026', 'ano de teste', MUTED, .3), ('2027', 'começa de verdade', GREEN, .55)]
    y = 740
    p = ease(t, .1, D * .65)
    d.line((240, y, 240 + 1440 * p, y), fill=(60, 90, 74), width=8)
    for i, (yr, lab, col, f0) in enumerate(pts):
        x = 240 + i * 720
        c = ease(t, D * f0, D * f0 + .4)
        d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=mix(DARK, col, c))
        text(d, (x, y - 80), yr, font(72 if i == 2 else 60, 'DBlack'), col if i == 2 else CREAM, anchor='mm', a=c, bg=DARK)
        text(d, (x, y + 75), lab, font(40, 'SemiBold'), col if i == 2 else MUTED, anchor='mm', a=c, bg=DARK)
    c = ease(t, D * .8, D * .8 + .4)
    text(d, (W / 2, 960), 'A partir de janeiro, 4 mudanças', font(52, 'ExtraBold'), YELLOW, anchor='mm', a=c, bg=DARK)
    return im


def s04(t, D):  # as 4 mudanças
    im, d = canvas(CREAM)
    text(d, (140, 110), 'Em janeiro de 2027', font(56, 'DBlack'), INK, a=ease(t, 0, .4), bg=CREAM)
    cards = [('1', 'PIS e Cofins acabam', 'os dois saem do preço', RED, .02),
             ('2', 'Entra a CBS', 'novo imposto federal sobre consumo', GREEN_D, .14),
             ('3', 'IPI vai a zero', 'na maioria dos produtos\n(exceto itens da Zona Franca de Manaus)', DARK, .3),
             ('4', 'Imposto Seletivo', 'o "imposto do pecado", em fevereiro', (196, 140, 10), .72)]
    for i, (n, ttl, sub, col, f0) in enumerate(cards):
        t0 = D * f0
        c = ease(t, t0, t0 + .45)
        x0, y0 = 140 + (i % 2) * 830, 220 + (i // 2) * 400
        rrect(d, (x0, y0 + 20 * (1 - c), x0 + 790, y0 + 360 + 20 * (1 - c)), 34, fill=mix(CREAM, (255, 253, 247), c),
              outline=mix(CREAM, LINE, c), width=3)
        d.ellipse((x0 + 40, y0 + 40, x0 + 130, y0 + 130), fill=mix(CREAM, col, c))
        text(d, (x0 + 85, y0 + 85), n, font(56, 'DBlack'), CREAM, anchor='mm', a=c, bg=col)
        text(d, (x0 + 160, y0 + 85), ttl, font(54, 'ExtraBold'), INK, anchor='lm', a=c, bg=(255, 253, 247))
        for k, ln in enumerate(sub.split('\n')):
            text(d, (x0 + 50, y0 + 190 + k * 52), ln, font(38, 'Medium'), MUTED_L, a=c, bg=(255, 253, 247))
    source(d, 'EC 132/2023 e LC 214/2025, via InvestNews e Contábeis', bg=CREAM)
    return im


def s05(t, D):  # ICMS e ISS caem a partir de 2029
    im, d = canvas(DARK)
    text(d, (140, 110), 'ICMS (estados) + ISS (cidades)', font(56, 'DBlack'), CREAM, a=ease(t, 0, .4), bg=DARK)
    text(d, (140, 185), 'quanto ainda existe de cada um, ano a ano', font(36, 'Medium'), MUTED, a=ease(t, 0, .4), bg=DARK)
    yrs = [(2027, 100), (2028, 100), (2029, 90), (2030, 80), (2031, 70), (2032, 60), (2033, 0)]
    base, top = 860, 300
    for i, (yr, v) in enumerate(yrs):
        t0 = .3 + i * (D * .55 / 7)
        c = ease(t, t0, t0 + .4)
        x = 180 + i * 230
        h = (base - top) * v / 100 * c
        col = RED if yr >= 2029 else (120, 140, 128)
        if v:
            rrect(d, (x, base - h, x + 150, base), 16, fill=col)
            text(d, (x + 75, base - h - 40), f'{v}%', font(40, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK)
        else:
            text(d, (x + 75, base - 60), 'fim', font(48, 'DBlack'), GREEN, anchor='mm', a=c, bg=DARK)
            text(d, (x + 75, base - 120), 'IBS', font(48, 'DBlack'), GREEN, anchor='mm', a=c, bg=DARK)
        text(d, (x + 75, base + 45), str(yr), font(38, 'SemiBold'), MUTED, anchor='mm', a=c, bg=DARK)
    c = ease(t, D * .78, D * .78 + .4)
    rrect(d, (560, 960, 1360, 1040), 40, fill=mix(DARK, YELLOW, c))
    text(d, (W / 2, 1000), 'Janeiro: troca só da parte federal', font(40, 'ExtraBold'), DARK, anchor='mm', a=c, bg=YELLOW)
    return im


# ---------------- 3. quanto vai ser a CBS ----------------

def s06(t, D):  # TCU 11,3%; Senado até 15/12
    im, d = canvas(DARK)
    pic(im, d, 'tcu', (100, 160, 820, 880), t, D, a=ease(t, 0, .5))
    text(d, (920, 220), 'Alíquota de referência da CBS', font(46, 'SemiBold'), MUTED, a=ease(t, .1, .5), bg=DARK)
    v = 11.3 * ease(t, D * .3, D * .3 + 1.2)
    text(d, (910, 440), number(v) + '%', font(240, 'DBlack'), YELLOW, anchor='lm', a=ease(t, D * .3, D * .3 + .3), bg=DARK)
    text(d, (930, 590), 'cálculo do TCU, outubro de 2026', font(40, 'Bold'), CREAM, a=ease(t, D * .3, D * .3 + .4), bg=DARK)
    c = ease(t, D * .55, D * .55 + .4)
    rrect(d, (920, 680, 1780, 840), 30, fill=mix(DARK, DARK2, c))
    text(d, (960, 735), 'Senado decide até 15/12', font(48, 'ExtraBold'), CREAM, anchor='lm', a=c, bg=DARK2)
    text(d, (960, 795), 'se não decidir, vale o número do TCU', font(36, 'Medium'), MUTED, anchor='lm', a=ease(t, D * .8, D * .8 + .4), bg=DARK2)
    source(d, 'TCU, via InvestNews e Tribuna do Sertão')
    return im


def s07(t, D):  # 9,21% x 11,3% x <8,5%
    im, d = canvas(CREAM)
    text(d, (140, 120), 'Três números da CBS', font(60, 'DBlack'), INK, a=ease(t, 0, .4), bg=CREAM)
    rows = [('Projeção usada até julho', 9.21, MUTED_L, '9,21%', .12),
            ('Cálculo do TCU', 11.3, RED, '11,3%', .02),
            ('Média efetiva (Fazenda)', 8.5, GREEN_D, 'abaixo de 8,5%', .55)]
    for i, (lab, v, col, s, f0) in enumerate(rows):
        t0 = D * f0
        c = ease(t, t0, t0 + .6)
        y = 300 + i * 220
        text(d, (140, y), lab, font(44, 'Bold'), INK, a=ease(t, t0, t0 + .3), bg=CREAM)
        wbar = 1200 * v / 11.3 * c
        rrect(d, (140, y + 70, 140 + max(wbar, 2), y + 160), 20, fill=col)
        text(d, (140 + wbar + 30, y + 115), s, font(56, 'DBlack'), col, anchor='lm', a=c, bg=CREAM)
    source(d, 'TCU; Ministério da Fazenda, via InvestNews', bg=CREAM)
    return im


def s08(t, D):  # guarda esse número
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    text(d, (W / 2, 300), 'Guarda esse número', font(64, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK)
    sc = 1 + .04 * math.sin(t * 3)
    c = ease(t, .2, .7)
    rrect(d, (560, 400, 1360, 760), 50, fill=mix(DARK, YELLOW, c))
    text(d, (W / 2, 580), '11,3%', font(int(230 * sc), 'DBlack'), DARK, anchor='mm', a=c, bg=YELLOW)
    brand(d)
    return im


# ---------------- 4. mais barato ----------------

def s09(t, D):  # industrializados: IPI zero e fim da cascata
    im, d = canvas(CREAM)
    text(d, (140, 110), 'Produtos industrializados', font(60, 'DBlack'), INK, a=ease(t, 0, .4), bg=CREAM)
    up(d, (1720, 140), GREEN_D, 110, ease(t, .3, .7), CREAM, down=True)
    c = ease(t, D * .2, D * .2 + .4)
    chip(d, (140, 230), 'IPI → zero', font(48, 'ExtraBold'), CREAM, GREEN_D, c, CREAM)
    steps = ['Matéria-prima', 'Fábrica', 'Atacado', 'Loja']
    collapse = ease(t, D * .78, D * .78 + .6)
    for i, s in enumerate(steps):
        t0 = D * .4 + i * (D * .08)
        b = ease(t, t0, t0 + .35)
        x = 140 + i * 420
        rrect(d, (x, 820, x + 360, 900), 20, fill=mix(CREAM, DARK, b))
        text(d, (x + 180, 860), s, font(38, 'Bold'), CREAM, anchor='mm', a=b, bg=DARK)
        layers = i + 1
        for k in range(layers):
            hh = 70 * (1 - collapse) if k else 70
            y1 = 800 - sum(70 * (1 - collapse) if q else 70 for q in range(k)) - k * 8 * (1 - collapse)
            if hh < 2:
                continue
            col = RED if k else (226, 170, 60)
            rrect(d, (x + 30, y1 - hh, x + 330, y1), 14, fill=mix(CREAM, col, b))
            if k and hh > 40:
                text(d, (x + 180, y1 - hh / 2), 'imposto sobre imposto', font(26, 'SemiBold'), CREAM, anchor='mm', a=b, bg=col)
    c = ease(t, D * .55, D * .55 + .4)
    text(d, (140, 380), 'Hoje: imposto em cascata', font(46, 'Bold'), RED, a=c * (1 - collapse), bg=CREAM)
    text(d, (140, 380), 'Novo sistema: acaba a cascata', font(46, 'Bold'), GREEN_D, a=collapse, bg=CREAM)
    return im


def s10(t, D):  # cesta básica alíquota zero
    im, d = canvas(DARK)
    if ph('feira'):
        pic(im, d, 'feira', (1000, 140, 1820, 900), t, D, a=ease(t, 0, .5))
    else:
        a0 = ease(t, 0, .5)
        cx = 1400
        d.arc((cx - 260, 230, cx + 260, 700), 180, 360, fill=mix(DARK, (196, 140, 60), a0), width=26)
        for k, col in enumerate([RED, YELLOW, GREEN, (226, 120, 60), (240, 236, 220)]):
            x = cx - 300 + k * 130
            d.ellipse((x, 380 + (k % 2) * 30, x + 150, 530 + (k % 2) * 30), fill=mix(DARK, col, a0))
        d.polygon([(cx - 360, 470), (cx + 360, 470), (cx + 300, 860), (cx - 300, 860)], fill=mix(DARK, (196, 140, 60), a0))
        for k in range(5):
            y = 520 + k * 70
            d.line((cx - 340 + k * 10, y, cx + 340 - k * 10, y), fill=mix(DARK, (150, 100, 40), a0), width=6)
    text(d, (120, 150), 'Cesta básica nacional', font(60, 'DBlack'), CREAM, a=ease(t, 0, .4), bg=DARK)
    c = ease(t, .4, .8)
    chip(d, (120, 250), 'alíquota zero de CBS e IBS', font(44, 'ExtraBold'), DARK, GREEN, c, DARK)
    items = ['Arroz', 'Feijão', 'Leite', 'Carnes', 'Ovos', 'Frutas', 'Hortaliças']
    for i, s in enumerate(items):
        t0 = D * .45 + i * (D * .45 / 7)
        b = ease(t, t0, t0 + .3)
        x, y = 140 + (i // 4) * 420, 430 + (i % 4) * 120
        if b > 0:
            check(d, (x + 25, y + 30), 26 * b, GREEN, width=9)
        text(d, (x + 80, y + 30), s, font(54, 'Bold'), CREAM, anchor='lm', a=b, bg=DARK)
    source(d, 'LC 214/2025, anexo I')
    return im


def s11(t, D):  # aviso honesto
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    d.polygon([(260, 200), (160, 380), (360, 380)], fill=mix(CREAM, YELLOW, a))
    text(d, (260, 320), '!', font(110, 'DBlack'), DARK, anchor='mm', a=a, bg=YELLOW)
    text(d, (430, 290), 'Aviso honesto', font(80, 'DBlack'), INK, anchor='lm', a=a, bg=CREAM)
    rows = [('"Tende a ficar mais barato"', INK, .1), ('não é promessa de etiqueta menor', RED, .2),
            ('O repasse depende da concorrência', INK, .45), ('Muitos alimentos já tinham imposto baixo', INK, .72)]
    for i, (s, col, f0) in enumerate(rows):
        b = ease(t, D * f0, D * f0 + .4)
        y = 500 + i * 110 + (40 if i >= 2 else 0)
        text(d, (170, y), s, font(56 if i < 2 else 50, 'ExtraBold' if i < 2 else 'SemiBold'), col, anchor='lm', a=b, bg=CREAM)
    return im


# ---------------- 5. serviços ----------------

def s12(t, D):  # a parte que quase ninguém explica: serviços
    im, d = canvas(DARK)
    pic(im, d, 'salao', (0, 0, W, H), t, D, a=ease(t, 0, .5), radius=0)
    ov = Image.new('RGB', (W, H), DARK)
    im.paste(Image.blend(im, ov, .55))
    d = ImageDraw.Draw(im)
    text(d, (W / 2, 420), 'A parte que quase ninguém explica', font(60, 'Bold'), CREAM, anchor='mm', a=ease(t, .1, .5), bg=DARK)
    c = ease(t, D * .45, D * .45 + .4)
    text(d, (W / 2, 590), 'SERVIÇOS', font(200, 'DBlack'), YELLOW, anchor='mm', a=c, bg=DARK)
    photo_credit(d, cr('salao'))
    return im


def s13(t, D):  # lucro presumido 3,65% -> 11,3%
    im, d = canvas(CREAM)
    text(d, (140, 110), 'Empresas de serviço no lucro presumido', font(54, 'DBlack'), INK, a=ease(t, 0, .4), bg=CREAM)
    f = font(40, 'Bold')
    x = 140
    for i, s in enumerate(['salões', 'academias', 'escritórios', 'clínicas']):
        b = ease(t, .3 + i * .2, .6 + i * .2)
        x = chip(d, (x, 200), s, f, INK, (230, 222, 200), b, CREAM) + 20
    base = 900
    for i, (lab, v, col, f0) in enumerate([('Hoje: PIS + Cofins', 3.65, MUTED_L, .35), ('Janeiro: CBS', 11.3, RED, .62)]):
        c = ease(t, D * f0, D * f0 + .7)
        x0 = 420 + i * 640
        h = 430 * v / 11.3 * c
        rrect(d, (x0, base - h, x0 + 380, base), 24, fill=col)
        text(d, (x0 + 190, base - h - 70), number(v * c, 2 if i == 0 else 1) + '%', font(96, 'DBlack'), col, anchor='mm',
             a=ease(t, D * f0, D * f0 + .3), bg=CREAM)
        text(d, (x0 + 190, base + 50), lab, font(42, 'Bold'), INK, anchor='mm', a=ease(t, D * f0, D * f0 + .3), bg=CREAM)
    c = ease(t, D * .86, D * .86 + .3)
    text(d, (1480, 420), 'Lembra dele?', font(46, 'ExtraBold'), (196, 140, 10), anchor='lm', a=c, bg=CREAM)
    source(d, 'Fenacon · alíquota de referência calculada pelo TCU', bg=CREAM)
    return im


def s14(t, D):  # salário não gera crédito; CNC até 54%
    im, d = canvas(DARK)
    text(d, (140, 110), 'Por que serviço sente mais?', font(60, 'DBlack'), CREAM, a=ease(t, 0, .4), bg=DARK)
    # pizza de custos
    c = ease(t, .3, 1.2)
    box = (180, 280, 680, 780)
    d.ellipse(box, fill=(60, 84, 72))
    d.pieslice(box, -90, -90 + 360 * .65 * c, fill=RED)
    text(d, (430, 840), 'maior custo: salários', font(42, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK)
    b = ease(t, D * .3, D * .3 + .4)
    cross(d, (850, 450), 40 * b, RED, width=12) if b > 0 else None
    text(d, (920, 450), 'salário não gera crédito', font(54, 'ExtraBold'), CREAM, anchor='lm', a=b, bg=DARK)
    text(d, (920, 520), 'pra abater do imposto', font(40, 'Medium'), MUTED, anchor='lm', a=b, bg=DARK)
    e = ease(t, D * .55, D * .55 + .5)
    rrect(d, (840, 620, 1780, 860), 34, fill=mix(DARK, DARK2, e))
    text(d, (890, 690), 'Confederação Nacional do Comércio:', font(36, 'SemiBold'), MUTED, anchor='lm', a=e, bg=DARK2)
    text(d, (890, 790), 'até +54%', font(110, 'DBlack'), RED, anchor='lm', a=e, bg=DARK2)
    text(d, (1420, 790), 'na carga de\nalguns segmentos', font(34, 'SemiBold'), CREAM, anchor='lm', a=e, bg=DARK2)
    source(d, 'CNC, via Startups.com.br')
    return im


def s15(t, D):  # R$ 100 -> ~R$ 107
    im, d = canvas(CREAM)
    a = ease(t, 0, .5)
    x0, y0, x1, y1 = 620, 140, 1300, 900
    d.rectangle((x0, y0, x1, y1), fill=mix(CREAM, (255, 255, 255), a))
    for k in range(18):
        xx = x0 + k * (x1 - x0) / 17
        d.polygon([(xx - 19, y1), (xx, y1 + 22), (xx + 19, y1)], fill=mix(CREAM, (255, 255, 255), a))
    text(d, ((x0 + x1) / 2, 220), 'NOTA DE SERVIÇO', font(44, 'DBlack'), INK, anchor='mm', a=a, bg=(255, 255, 255))
    d.line((x0 + 60, 290, x1 - 60, 290), fill=mix((255, 255, 255), LINE, a), width=3)
    text(d, (x0 + 60, 380), 'Serviço', font(44, 'SemiBold'), MUTED_L, anchor='lm', a=a, bg=(255, 255, 255))
    p = ease(t, D * .15, D * .15 + 1.6)
    v = 100 + 6.94 * p
    col = mix(INK, RED, p)
    text(d, (x1 - 60, 380), 'R$ ' + f'{v:.2f}'.replace('.', ','), font(56, 'DBlack'), col, anchor='rm', a=a, bg=(255, 255, 255))
    if p > .99:
        up(d, (x1 + 110, 380), RED, 110, 1, CREAM)
    b = ease(t, D * .45, D * .45 + .4)
    text(d, ((x0 + x1) / 2, 560), 'se a empresa repassar', font(40, 'Bold'), INK, anchor='mm', a=b, bg=(255, 255, 255))
    text(d, ((x0 + x1) / 2, 615), 'a diferença inteira', font(40, 'Bold'), INK, anchor='mm', a=b, bg=(255, 255, 255))
    e = ease(t, D * .7, D * .7 + .4)
    text(d, ((x0 + x1) / 2, 760), 'Pressão para cima', font(52, 'DBlack'), RED, anchor='mm', a=e, bg=(255, 255, 255))
    text(d, ((x0 + x1) / 2, 830), 'não é todo serviço, nem todo repasse', font(32, 'Medium'), MUTED_L, anchor='mm', a=e, bg=(255, 255, 255))
    source(d, 'Simulação de lucro presumido: 3,65% → CBS 11,3%, sem créditos', bg=CREAM)
    return im


def s16(t, D):  # saúde e educação 60%
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    text(d, (W / 2, 260), 'A exceção', font(60, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK)
    c = ease(t, .3, .8)
    rrect(d, (360, 360, 1560, 760), 50, fill=mix(DARK, GREEN, c))
    text(d, (W / 2, 470), 'Saúde e educação', font(80, 'DBlack'), DARK, anchor='mm', a=c, bg=GREEN)
    text(d, (W / 2, 630), '−60% na alíquota', font(110, 'DBlack'), DARK, anchor='mm', a=ease(t, .6, 1.1), bg=GREEN)
    brand(d)
    return im


# ---------------- 6. imposto do pecado ----------------

def s17(t, D):  # alíquotas do Imposto Seletivo 2027
    im, d = canvas(CREAM)
    text(d, (140, 100), 'Imposto Seletivo · a partir de 2/2/2027', font(54, 'DBlack'), INK, a=ease(t, 0, .4), bg=CREAM)
    text(d, (140, 170), 'alíquotas de 2027 · MP 1.399/2026', font(36, 'Medium'), MUTED_L, a=ease(t, 0, .4), bg=CREAM)
    cards = [('Cerveja', '4,2%', '', .3), ('Bebidas açucaradas', '2,6%', '', .4),
             ('Carros', '6,3%', 'base, sobe ou desce\nconforme o modelo', .5),
             ('Cigarro', '66,7%', 'sobre base de 15% do preço\n+ R$ 3,50 por maço', .68)]
    for i, (lab, v, sub, f0) in enumerate(cards):
        c = ease(t, D * f0, D * f0 + .45)
        x0 = 140 + i * 420
        rrect(d, (x0, 290 + 20 * (1 - c), x0 + 380, 900 + 20 * (1 - c)), 34, fill=mix(CREAM, DARK, c))
        if i == 0:
            for k in range(2):
                bx = x0 + 120 + k * 90
                rrect(d, (bx, 380, bx + 60, 510), 16, fill=mix(DARK, (196, 120, 30), c))
                d.rectangle((bx + 20, 340, bx + 40, 385), fill=mix(DARK, (196, 120, 30), c))
                d.rectangle((bx, 420, bx + 60, 460), fill=mix(DARK, CREAM, c))
        if i == 2:
            car(d, x0 + 40, 440, 300, mix(DARK, CREAM, c), kind='suv')
        if i == 1:
            for k in range(3):
                xx = x0 + 90 + k * 80
                rrect(d, (xx, 340, xx + 55, 500), 18, fill=mix(DARK, [RED, YELLOW, GREEN][k], c))
        if i == 3:
            rrect(d, (x0 + 60, 410, x0 + 320, 450), 8, fill=mix(DARK, CREAM, c))
            rrect(d, (x0 + 60, 410, x0 + 120, 450), 8, fill=mix(DARK, (226, 170, 60), c))
        text(d, (x0 + 190, 590), lab, font(34 if len(lab) > 12 else 40, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK)
        text(d, (x0 + 190, 700), v, font(96, 'DBlack'), YELLOW, anchor='mm', a=c, bg=DARK)
        for k, ln in enumerate(sub.split('\n') if sub else []):
            text(d, (x0 + 190, 800 + k * 36), ln, font(24, 'Medium'), MUTED, anchor='mm', a=c, bg=DARK)
    source(d, 'MP 1.399/2026, via Folha de Pernambuco, BB Investalk e Brapi', bg=CREAM)
    if ph('cerveja'):
        photo_credit(d, cr('cerveja'), CREAM)
    return im


def s18(t, D):  # 2027 = IPI de hoje; 2028 definitivo
    im, d = canvas(DARK)
    text(d, (140, 110), 'Mas tem um detalhe', font(64, 'DBlack'), CREAM, a=ease(t, 0, .4), bg=DARK)
    c = ease(t, .4, 1.0)
    for i, (lab, col) in enumerate([('IPI de hoje', (120, 140, 128)), ('Seletivo 2027', YELLOW)]):
        x0 = 200 + i * 520
        h = 360 * c
        rrect(d, (x0, 760 - h, x0 + 320, 760), 22, fill=col)
        text(d, (x0 + 160, 810), lab, font(40, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK)
    text(d, (620, 580), '=', font(160, 'DBlack'), CREAM, anchor='mm', a=ease(t, D * .2, D * .2 + .4), bg=DARK)
    b = ease(t, D * .35, D * .35 + .4)
    text(d, (200, 900), 'sem salto de preço em 2027', font(48, 'ExtraBold'), GREEN, a=b, bg=DARK)
    e = ease(t, D * .6, D * .6 + .5)
    rrect(d, (1200, 360, 1780, 760), 36, fill=mix(DARK, DARK2, e))
    text(d, (1490, 450), '2028', font(110, 'DBlack'), RED, anchor='mm', a=e, bg=DARK2)
    text(d, (1490, 560), 'alíquotas definitivas', font(40, 'Bold'), CREAM, anchor='mm', a=e, bg=DARK2)
    text(d, (1490, 640), 'projeto vai ao Congresso', font(34, 'Medium'), MUTED, anchor='mm', a=e, bg=DARK2)
    text(d, (1490, 690), 'até maio de 2027', font(34, 'Medium'), MUTED, anchor='mm', a=e, bg=DARK2)
    source(d, 'MP 1.399/2026, via BB Investalk')
    return im


# ---------------- 7. cashback ----------------

def s19(t, D):  # cashback da reforma
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    text(d, (W / 2, 260), 'Dinheiro que volta', font(64, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK)
    c = ease(t, D * .2, D * .2 + .5)
    text(d, (W / 2, 450), 'CASHBACK', font(220, 'DBlack'), YELLOW, anchor='mm', a=c, bg=DARK)
    b = ease(t, D * .45, D * .45 + .4)
    chip(d, (W / 2, 640), 'famílias no Cadastro Único', font(52, 'ExtraBold'), DARK, CREAM, b, DARK, anchor='m')
    brand(d)
    return im


def s20(t, D):  # contas 100%, botijão 100%, outras 20%
    im, d = canvas(CREAM)
    text(d, (140, 100), 'Quanto da CBS volta', font(60, 'DBlack'), INK, a=ease(t, 0, .4), bg=CREAM)
    bills = ['Luz', 'Água', 'Esgoto', 'Gás encanado', 'Telefone']
    for i, s in enumerate(bills):
        t0 = .2 + i * (D * .35 / 5)
        c = ease(t, t0, t0 + .3)
        x, y = 140 + (i % 3) * 300, 230 + (i // 3) * 170
        rrect(d, (x, y, x + 270, y + 140), 24, fill=mix(CREAM, DARK, c))
        text(d, (x + 135, y + 70), s, font(36, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK)
    c = ease(t, D * .2, D * .2 + .4)
    text(d, (140, 620), '100%', font(110, 'DBlack'), GREEN_D, a=c, bg=CREAM)
    text(d, (460, 660), 'desconto na própria fatura', font(40, 'Bold'), INK, a=c, bg=CREAM)
    b = ease(t, D * .55, D * .55 + .4)
    if ph('botijao'):
        pic(im, d, 'botijao', (1100, 220, 1780, 560), t, D, a=b, bg=CREAM, credit=False)
    elif b > 0:
        cx = 1300
        rrect(d, (cx - 130, 300, cx + 130, 560), 70, fill=mix(CREAM, (30, 110, 200), b))
        rrect(d, (cx - 60, 250, cx + 60, 310), 14, fill=mix(CREAM, (30, 110, 200), b))
        d.rectangle((cx - 130, 420, cx + 130, 440), fill=mix(CREAM, (20, 80, 150), b))
        text(d, (cx, 380), '13 kg', font(44, 'DBlack'), CREAM, anchor='mm', a=b, bg=(30, 110, 200))
    text(d, (1100, 610), 'Botijão de 13 kg: 100%', font(46, 'ExtraBold'), INK, a=b, bg=CREAM)
    text(d, (1100, 670), 'por depósito', font(38, 'Medium'), MUTED_L, a=b, bg=CREAM)
    e = ease(t, D * .82, D * .82 + .4)
    rrect(d, (140, 820, 1780, 930), 30, fill=mix(CREAM, YELLOW, e))
    text(d, (W / 2, 875), 'Outras compras: 20% de volta', font(52, 'DBlack'), DARK, anchor='mm', a=e, bg=YELLOW)
    source(d, 'LC 214/2025, via InvestNews', bg=CREAM)
    if ph('botijao') and b > 0:
        photo_credit(d, cr('botijao'), CREAM)
    return im


def s21(t, D):  # R$ 10 bi, 27,7 mi famílias
    im, d = canvas(DARK)
    text(d, (W / 2, 180), 'Estimativa do governo para 2027', font(48, 'SemiBold'), MUTED, anchor='mm', a=ease(t, 0, .4), bg=DARK)
    for i, (big, lab, col, f0) in enumerate([('R$ 10 bi', 'devolvidos ou não cobrados', YELLOW, .1),
                                              ('27,7 mi', 'de famílias', GREEN, .5)]):
        c = ease(t, D * f0, D * f0 + .5)
        cx = 520 + i * 880
        text(d, (cx, 500), big, font(170, 'DBlack'), col, anchor='mm', a=c, bg=DARK)
        text(d, (cx, 640), lab, font(46, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK)
    source(d, 'Ministério da Fazenda, via InvestNews')
    brand(d)
    return im


def s22(t, D):  # checklist para receber
    im, d = canvas(CREAM)
    text(d, (140, 120), 'Para receber', font(72, 'DBlack'), INK, a=ease(t, 0, .4), bg=CREAM)
    items = [('CPF regular na Receita', ''), ('CadÚnico atualizado', 'inclusive o endereço'),
             ('CPF na nota', 'em todas as compras, a partir de 1º/1')]
    for i, (s, sub) in enumerate(items):
        t0 = .3 + i * (D * .8 / 3)
        c = ease(t, t0, t0 + .4)
        y = 300 + i * 220
        rrect(d, (140, y, 1780, y + 180), 30, fill=mix(CREAM, (255, 253, 247), c), outline=mix(CREAM, LINE, c), width=3)
        rrect(d, (180, y + 45, 270, y + 135), 18, fill=mix(CREAM, GREEN_D, c))
        if c > .5:
            check(d, (225, y + 90), 30, CREAM, width=10)
        text(d, (320, y + 70), s, font(58, 'ExtraBold'), INK, anchor='lm', a=c, bg=(255, 253, 247))
        if sub:
            text(d, (320, y + 135), sub, font(38, 'Medium'), MUTED_L, anchor='lm', a=c, bg=(255, 253, 247))
    return im


# ---------------- 8. resumo e fechamento ----------------

def s23(t, D):  # tabela-resumo
    im, d = canvas(DARK)
    text(d, (W / 2, 110), 'Resumindo', font(70, 'DBlack'), CREAM, anchor='mm', a=ease(t, 0, .4), bg=DARK)
    cols = [('Tende a cair', GREEN, ['Industrializados', 'Cesta básica: zero'], .12),
            ('Pode subir', RED, ['Serviços', 'Seletivo: sem salto\nem 2027'], .45),
            ('Volta pra você', YELLOW, ['Cashback', 'para o CadÚnico'], .78)]
    for i, (h, col, rows, f0) in enumerate(cols):
        c = ease(t, D * f0, D * f0 + .45)
        x0 = 140 + i * 560
        rrect(d, (x0, 220, x0 + 520, 900), 34, fill=mix(DARK, DARK2, c))
        rrect(d, (x0, 220, x0 + 520, 330), 34, fill=mix(DARK, col, c))
        d.rectangle((x0, 300, x0 + 520, 330), fill=mix(DARK, col, c))
        text(d, (x0 + 260, 275), h, font(50, 'DBlack'), DARK, anchor='mm', a=c, bg=col)
        yy = 420
        for r in rows:
            for ln in r.split('\n'):
                text(d, (x0 + 260, yy), ln, font(46, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK2)
                yy += 60
            yy += 50
    return im


def s24(t, D):  # opinião: MEI x nanoempreendedor
    im, d = canvas(CREAM)
    text(d, (140, 100), 'Minha opinião', font(44, 'Bold'), MUTED_L, a=ease(t, 0, .4), bg=CREAM)
    text(d, (140, 160), 'Trabalha por conta própria?', font(66, 'DBlack'), INK, a=ease(t, 0, .4), bg=CREAM)
    # régua de faturamento anual (2027)
    x0, x1, y = 160, 1760, 470
    p = ease(t, D * .08, D * .08 + 1.0)
    d.line((x0, y, x0 + (x1 - x0) * p, y), fill=mix(CREAM, INK, p), width=8)
    def X(v):
        return x0 + (x1 - x0) * v / 140
    n = ease(t, D * .12, D * .12 + .5)
    rrect(d, (x0, y - 70, X(55), y - 12), 16, fill=mix(CREAM, GREEN, n))
    text(d, ((x0 + X(55)) / 2, y - 41), 'nano: pessoa física, sem CBS', font(32, 'Bold'), DARK, anchor='mm', a=n, bg=GREEN)
    m = ease(t, D * .03, D * .03 + .5)
    rrect(d, (X(55), y - 70, X(110), y - 12), 16, fill=mix(CREAM, YELLOW, m if m else 0) if m else CREAM)
    text(d, ((X(55) + X(110)) / 2, y - 41), 'MEI', font(36, 'DBlack'), DARK, anchor='mm', a=m, bg=YELLOW)
    for v, lab, sub, f0 in [(55, 'R$ 55 mil/ano', '≈ R$ 4.583/mês', .2), (110, 'R$ 110 mil/ano', '≈ R$ 9.166/mês', .05)]:
        c = ease(t, D * f0, D * f0 + .4)
        d.line((X(v), y - 80, X(v), y + 20), fill=mix(CREAM, INK, c), width=6)
        text(d, (X(v), y + 60), lab, font(40, 'ExtraBold'), INK, anchor='mm', a=c, bg=CREAM)
        text(d, (X(v), y + 110), sub, font(34, 'SemiBold'), MUTED_L, anchor='mm', a=c, bg=CREAM)
    text(d, (x0, y + 60), 'R$ 0', font(34, 'SemiBold'), MUTED_L, anchor='lm', a=p, bg=CREAM)
    # profissões
    f = font(36, 'Bold')
    jobs = ['manicure', 'cabeleireiro', 'diarista', 'eletricista', 'encanador', 'personal trainer', 'aula particular']
    x, row = 160, 0
    for i, s in enumerate(jobs):
        t0 = D * .36 + i * (D * .2 / 7)
        c = ease(t, t0, t0 + .3)
        wv = d.textlength(s, font=f) + 60
        if x + wv > 1780:
            x, row = 160, row + 1
        x = chip(d, (x, 690 + row * 90), s, f, INK, (230, 222, 200), c, CREAM, pad=(30, 14)) + 18
    e = ease(t, D * .72, D * .72 + .5)
    rrect(d, (160, 900, 1760, 1010), 30, fill=mix(CREAM, DARK, e))
    text(d, (W / 2, 955), 'Faturou acima de R$ 4.583/mês? Abrir MEI pesa menos que ficar no CPF', font(40, 'ExtraBold'),
         CREAM, anchor='mm', a=e, bg=DARK)
    source(d, 'LC 238/2026 (teto do MEI) e LC 214/2025, art. 26 (nanoempreendedor) · opinião do canal', bg=CREAM)
    return im


def s25(t, D):  # CTA
    im, d = canvas(DARK)
    a = ease(t, 0, .5)
    draw_ring(d, (W / 2, 280), 90, bg=DARK)
    text(d, (W / 2, 450), 'Brasil em Parcelas', font(90, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    c = ease(t, .4, .8)
    rrect(d, (760, 540, 1160, 630), 45, fill=mix(DARK, RED, c))
    text(d, (W / 2, 585), 'INSCREVA-SE', font(44, 'DBlack'), CREAM, anchor='mm', a=c, bg=RED)
    b = ease(t, D * .5, D * .5 + .5)
    text(d, (W / 2, 780), 'Qual serviço você mais usa', font(56, 'ExtraBold'), YELLOW, anchor='mm', a=b, bg=DARK)
    text(d, (W / 2, 850), 'e acha que vai ficar mais caro?', font(56, 'ExtraBold'), YELLOW, anchor='mm', a=b, bg=DARK)
    text(d, (W / 2, 940), 'responde nos comentários', font(38, 'Medium'), MUTED, anchor='mm', a=b, bg=DARK)
    return im


SCENES = [s00, s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20,
          s21, s22, s23, s24, s25]
