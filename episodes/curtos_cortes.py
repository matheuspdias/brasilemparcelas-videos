"""Vídeos curtos próprios do TikTok/Shorts (verticais). curto01: carro financiado; curto02: rotativo do cartão."""
from engine.base import (font, ease, mix, text, rrect, number, check, cross, arrow, draw_ring, wrap, car,
                         DARK, DARK2, CREAM, INK, GREEN, GREEN_D, YELLOW, RED, MUTED, MUTED_L, LINE)
from episodes.ep01_cortes import VW, VH, vcanvas, vsource, vbrand, caption, title, v_cta


def brl(v):
    return 'R$ ' + f'{v:,.0f}'.replace(',', '.')


# ---------------- curto01: carro de R$ 100 mil financiado ----------------

def c1_hook(t, D):
    im, d = vcanvas(DARK)
    vbrand(d)
    a = ease(t, 0, .5)
    car(d, 140, 820 - (1 - a) * 30, 800, mix(DARK, (168, 170, 176), a), kind='suv')
    text(d, (VW / 2, 330), 'R$ 100 mil', font(130, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    b = ease(t, D * .45, D * .45 + .4)
    text(d, (VW / 2, 980), 'financiado custa', font(64, 'Bold'), MUTED, anchor='mm', a=b, bg=DARK)
    text(d, (VW / 2, 1110), 'quanto?', font(140, 'DBlack'), YELLOW, anchor='mm', a=b, bg=DARK)
    return im


def c1_premissas(t, D):
    im, d = vcanvas(CREAM)
    vbrand(d, CREAM)
    title(d, 'A simulação', CREAM, t, y=300, size=72)
    rows = [('Preço do carro', 'R$ 100 mil', INK, .3), ('Entrada', 'R$ 20 mil', INK, D * .15),
            ('Financiado', 'R$ 80 mil', INK, D * .25), ('Juros médios', '26,4% ao ano', RED, D * .45),
            ('Por mês', '≈ 1,97%', RED, D * .75)]
    for i, (k, v, col, t0) in enumerate(rows):
        a = ease(t, t0, t0 + .4)
        y = 430 + i * 160
        rrect(d, (90, y, 990, y + 130), 26, fill=mix(CREAM, (255, 252, 244), a))
        text(d, (130, y + 65), k, font(46, 'Bold'), MUTED_L, anchor='lm', a=a, bg=(255, 252, 244))
        text(d, (950, y + 65), v, font(56, 'DBlack'), col, anchor='rm', a=a, bg=(255, 252, 244))
    vsource(d, 'taxa média do financiamento de veículos para pessoa física, Autodata (out/2026)', CREAM)
    return im


def plano(n, parcela, juros, t, D, bg):
    im, d = vcanvas(bg)
    vbrand(d, bg)
    fg = CREAM if bg == DARK else INK
    card = DARK2 if bg == DARK else (255, 252, 244)
    title(d, f'Em {n} meses', bg, t, y=300, size=84)
    a = ease(t, .3, .8)
    rrect(d, (90, 420, 990, 700), 32, fill=mix(bg, card, a))
    text(d, (VW / 2, 490), 'parcela', font(46, 'Bold'), MUTED if bg == DARK else MUTED_L, anchor='mm', a=a, bg=card)
    text(d, (VW / 2, 600), brl(parcela * ease(t, .3, 1.3)), font(110, 'DBlack'), fg, anchor='mm', a=a, bg=card)
    b = ease(t, D * .45, D * .45 + .5)
    rrect(d, (90, 760, 990, 1040), 32, fill=mix(bg, RED, b))
    text(d, (VW / 2, 830), 'só de juros', font(46, 'Bold'), CREAM, anchor='mm', a=b, bg=RED)
    text(d, (VW / 2, 940), brl(juros * ease(t, D * .45, D * .45 + 1.2)), font(110, 'DBlack'), CREAM, anchor='mm',
         a=b, bg=RED)
    vsource(d, 'cálculo do canal pela tabela Price, sem IOF, seguro e tarifas', bg)
    return im


def c1_48(t, D):
    return plano(48, 2593, 44467, t, D, DARK)


def c1_60(t, D):
    return plano(60, 2286, 57136, t, D, CREAM)


def c1_total(t, D):
    im, d = vcanvas(DARK)
    vbrand(d)
    title(d, 'Total em 60 meses', DARK, t, y=300, size=72)
    p = ease(t, .3, 1.6)
    # barra empilhada: carro (100) + juros (57)
    x0, w = 110, 860
    tot = 157.1
    yb = 470
    rrect(d, (x0, yb, x0 + w * (100 / tot) * p, yb + 200), 26, fill=GREEN)
    if p > .6:
        q = ease(t, .9, 1.8)
        rrect(d, (x0 + w * (100 / tot) + 8, yb, x0 + w * (100 / tot) + 8 + (w * 57.1 / tot - 8) * q, yb + 200), 26, fill=RED)
    text(d, (x0 + w * (100 / tot) / 2, yb + 100), 'carro', font(48, 'ExtraBold'), DARK, anchor='mm', a=ease(t, .8, 1.2), bg=GREEN)
    text(d, (x0 + w * (100 / tot) + 8 + (w * 57.1 / tot) / 2, yb + 100), 'juros', font(48, 'ExtraBold'), CREAM,
         anchor='mm', a=ease(t, 1.5, 1.9), bg=RED)
    b = ease(t, D * .3, D * .3 + .5)
    text(d, (VW / 2, 820), '≈ R$ 157 mil', font(130, 'DBlack'), YELLOW, anchor='mm', a=b, bg=DARK)
    c = ease(t, D * .6, D * .6 + .5)
    for k in range(2):
        col = mix(DARK, (168, 170, 176), c) if k == 0 else mix(DARK, (110, 112, 118), c)
        if k == 1:
            car(d, 610, 1260, 300, col, kind='suv')
        else:
            car(d, 170, 1260, 400, col, kind='suv')
    text(d, (VW / 2, 1310), 'um carro e meio', font(56, 'ExtraBold'), CREAM, anchor='mm', a=c, bg=DARK)
    return im


def c1_cet(t, D):
    im, d = vcanvas(CREAM)
    vbrand(d, CREAM)
    title(d, 'E ainda falta somar', CREAM, t, y=300, size=68)
    for i, s in enumerate(['IOF', 'Seguro', 'Tarifas']):
        t0 = .3 + i * D * .12
        a = ease(t, t0, t0 + .4)
        y = 430 + i * 140
        text(d, (VW / 2, y + 50), '+ ' + s, font(76, 'DBlack'), RED, anchor='mm', a=a, bg=CREAM)
    b = ease(t, D * .5, D * .5 + .5)
    rrect(d, (90, 900, 990, 1250), 34, fill=mix(CREAM, GREEN_D, b))
    text(d, (VW / 2, 980), 'Antes de assinar:', font(48, 'Bold'), CREAM, anchor='mm', a=b, bg=GREEN_D)
    text(d, (VW / 2, 1080), 'peça o CET', font(84, 'DBlack'), YELLOW, anchor='mm', a=b, bg=GREEN_D)
    text(d, (VW / 2, 1180), 'compare o valor final, não a parcela', font(40, 'Bold'), CREAM, anchor='mm', a=b, bg=GREEN_D)
    return im


def cta_seguir(t, D):
    im, d = vcanvas(DARK)
    draw_ring(d, (VW / 2, 640), 190, prog=ease(t, 0, 1.0))
    a = ease(t, .3, .8)
    text(d, (VW / 2, 940), 'Brasil em Parcelas', font(92, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    text(d, (VW / 2, 1040), 'segue para mais contas', font(52, 'Bold'), YELLOW, anchor='mm', a=a, bg=DARK)
    return im


# ---------------- curto02: R$ 1.000 no rotativo ----------------

def cartao(d, cx, cy, w, a, bg):
    h = w * 0.63
    col = mix(bg, (40, 70, 160), a)
    rrect(d, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(w * .06), fill=col)
    rrect(d, (cx - w * .38, cy - h * .22, cx - w * .22, cy - h * .02), 10, fill=mix(bg, YELLOW, a))
    for k in range(4):
        rrect(d, (cx - w * .38 + k * w * .2, cy + h * .18, cx - w * .24 + k * w * .2, cy + h * .26), 6,
              fill=mix(col, CREAM, .7 * a))


def c2_hook(t, D):
    im, d = vcanvas(DARK)
    vbrand(d)
    a = ease(t, 0, .5)
    cartao(d, VW / 2, 600, 700, a, DARK)
    text(d, (VW / 2, 990), 'R$ 1.000', font(150, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    b = ease(t, D * .3, D * .3 + .4)
    text(d, (VW / 2, 1140), 'no rotativo vira quanto?', font(62, 'Bold'), YELLOW, anchor='mm', a=b, bg=DARK)
    return im


def c2_taxa(t, D):
    im, d = vcanvas(CREAM)
    vbrand(d, CREAM)
    title(d, 'Juro médio do rotativo', CREAM, t, y=300, size=68)
    text(d, (VW / 2, 400), 'setembro de 2026', font(40, 'Medium'), MUTED_L, anchor='mm', a=ease(t, 0, .4), bg=CREAM)
    v = 451.7 * ease(t, .3, 1.8)
    text(d, (VW / 2, 620), number(v) + '%', font(190, 'DBlack'), RED, anchor='mm', bg=CREAM)
    text(d, (VW / 2, 760), 'ao ano', font(64, 'Bold'), INK, anchor='mm', a=ease(t, .3, .8), bg=CREAM)
    b = ease(t, D * .55, D * .55 + .5)
    rrect(d, (140, 900, 940, 1100), 100, fill=mix(CREAM, RED, b))
    text(d, (VW / 2, 1000), '≈ 15% ao mês', font(80, 'DBlack'), CREAM, anchor='mm', a=b, bg=RED)
    vsource(d, 'Banco Central, via O Povo', CREAM)
    return im


def c2_semlimite(t, D):
    im, d = vcanvas(DARK)
    vbrand(d)
    title(d, 'Se não existisse limite', DARK, t, y=300, size=66)
    # curva de crescimento mês a mês
    x0, y0, w, h = 130, 1200, 820, 700
    pts = []
    p = ease(t, .3, D * .8)
    for m in range(13):
        v = 1000 * 1.15294 ** m
        pts.append((x0 + w * m / 12, y0 - h * (v - 1000) / 4600))
    k = max(1, int(round(12 * p)))
    d.line([(x0, y0), (x0 + w, y0)], fill=LINE, width=4)
    if k >= 1:
        d.line(pts[:k + 1], fill=RED, width=12, joint='curve')
        x, y = pts[k]
        d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=RED)
        v = 1000 * 1.15294 ** k
        text(d, (min(x, 900), y - 60), brl(v), font(64, 'DBlack'), CREAM, anchor='mm', bg=DARK)
    text(d, (x0, y0 + 50), 'hoje', font(36, 'Medium'), MUTED, anchor='lm', bg=DARK)
    text(d, (x0 + w, y0 + 50), '12 meses', font(36, 'Medium'), MUTED, anchor='rm', bg=DARK)
    vsource(d, 'cálculo do canal com a taxa média de set/2026 (Banco Central)')
    return im


def c2_teto(t, D):
    im, d = vcanvas(CREAM)
    vbrand(d, CREAM)
    title(d, 'Mas existe um teto', CREAM, t, y=300, size=76, col=GREEN_D)
    text(d, (VW / 2, 410), 'desde janeiro de 2024', font(44, 'Bold'), MUTED_L, anchor='mm', a=ease(t, .2, .6), bg=CREAM)
    a = ease(t, D * .25, D * .25 + .5)
    rrect(d, (90, 500, 990, 760), 32, fill=mix(CREAM, (255, 252, 244), a), outline=mix(CREAM, GREEN_D, a), width=5)
    for k, ln in enumerate(['juros + encargos não podem', 'passar do valor da dívida']):
        text(d, (VW / 2, 585 + k * 75), ln, font(50, 'Bold'), INK, anchor='mm', a=a, bg=(255, 252, 244))
    b = ease(t, D * .6, D * .6 + .5)
    text(d, (VW / 2, 900), 'R$ 1.000 vira no máximo', font(52, 'Bold'), INK, anchor='mm', a=b, bg=CREAM)
    text(d, (VW / 2, 1060), 'R$ 2.000', font(170, 'DBlack'), RED, anchor='mm', a=b, bg=CREAM)
    vsource(d, 'Lei 14.690/2023 (Desenrola) e Resolução CMN 5.112', CREAM)
    return im


def c2_30dias(t, D):
    im, d = vcanvas(DARK)
    vbrand(d)
    title(d, 'O rotativo dura pouco', DARK, t, y=300, size=68)
    steps = [('Fatura não paga', 'entra no rotativo', RED, .3), ('Próxima fatura', 'pagar ou parcelar', YELLOW, D * .35),
             ('Parcelamento', 'juros menores, mas altos', GREEN, D * .65)]
    for i, (h, s, col, t0) in enumerate(steps):
        a = ease(t, t0, t0 + .5)
        y = 440 + i * 300
        rrect(d, (110, y, 970, y + 220), 30, fill=mix(DARK, DARK2, a), outline=mix(DARK, col, a), width=5)
        text(d, (VW / 2, y + 80), h, font(58, 'DBlack'), col, anchor='mm', a=a, bg=DARK2)
        text(d, (VW / 2, y + 160), s, font(44, 'Bold'), CREAM, anchor='mm', a=a, bg=DARK2)
        if i < 2:
            arrow(d, (VW / 2, y + 225), (VW / 2, y + 285), CREAM, width=8, head=20, prog=ease(t, t0 + .4, t0 + .8))
    vsource(d, 'regra do Banco Central; Idec')
    return im


def c2_conclusao(t, D):
    im, d = vcanvas(CREAM)
    vbrand(d, CREAM)
    a = ease(t, 0, .5)
    text(d, (VW / 2, 360), 'Mesmo com a lei,', font(64, 'Bold'), INK, anchor='mm', a=a, bg=CREAM)
    text(d, (VW / 2, 470), 'você pode pagar', font(64, 'Bold'), INK, anchor='mm', a=a, bg=CREAM)
    text(d, (VW / 2, 600), 'o DOBRO', font(140, 'DBlack'), RED, anchor='mm', a=a, bg=CREAM)
    for i, (s, ok, t0) in enumerate([('Pague a fatura inteira', True, D * .3),
                                     ('Não deu? Compare o parcelamento', True, D * .55),
                                     ('Não deixe a dívida rodando', False, D * .75)]):
        b = ease(t, t0, t0 + .4)
        y = 780 + i * 150
        rrect(d, (90, y, 990, y + 120), 26, fill=mix(CREAM, (255, 252, 244), b))
        if b > .3:
            (check if ok else cross)(d, (160, y + 60), 50, GREEN_D if ok else RED, width=10)
        text(d, (220, y + 60), s, font(44, 'Bold'), INK, anchor='lm', a=b, bg=(255, 252, 244))
    return im


C1 = ('carro100mil', 'Um carro de R$ 100 mil financiado custa quanto?',
      [('curto01', 0, c1_hook), ('curto01', 1, c1_premissas), ('curto01', 2, c1_48), ('curto01', 3, c1_60),
       ('curto01', 4, c1_total), ('curto01', 5, c1_cet), ('curto01', 6, cta_seguir)])
C2 = ('rotativo', 'R$ 1.000 no rotativo vira quanto?',
      [('curto02', 0, c2_hook), ('curto02', 1, c2_taxa), ('curto02', 2, c2_semlimite), ('curto02', 3, c2_teto),
       ('curto02', 4, c2_30dias), ('curto02', 5, c2_conclusao), ('curto02', 6, cta_seguir)])
CORTES = [C1, C2]


def c1_prazo(t, D):
    im, d = vcanvas(DARK)
    vbrand(d)
    title(d, 'Esticar o prazo', DARK, t, y=300, size=76)
    for i, (h, p_, j, col, t0) in enumerate([('48 meses', 'parcela R$ 2.593', 44467, GREEN, .3),
                                             ('60 meses', 'parcela R$ 2.286', 57136, RED, D * .3)]):
        a = ease(t, t0, t0 + .5)
        y = 420 + i * 300
        rrect(d, (90, y, 990, y + 250), 30, fill=mix(DARK, DARK2, a), outline=mix(DARK, col, a), width=5)
        text(d, (140, y + 70), h, font(56, 'DBlack'), col, anchor='lm', a=a, bg=DARK2)
        text(d, (140, y + 160), p_, font(42, 'Bold'), MUTED, anchor='lm', a=a, bg=DARK2)
        text(d, (950, y + 125), 'juros ' + brl(j), font(48, 'ExtraBold'), CREAM, anchor='rm', a=a, bg=DARK2)
    b = ease(t, D * .6, D * .6 + .5)
    rrect(d, (140, 1060, 940, 1220), 80, fill=mix(DARK, YELLOW, b))
    text(d, (VW / 2, 1140), '+ R$ 12.669 de juros', font(66, 'DBlack'), DARK, anchor='mm', a=b, bg=YELLOW)
    return im


C1[2].insert(4, ('curto01', 7, c1_prazo))
