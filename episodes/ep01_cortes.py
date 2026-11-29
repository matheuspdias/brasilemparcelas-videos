"""Cortes verticais (1080x1920) do ep01 para TikTok e Shorts.
Cada segmento: (fonte do áudio, função de cena, texto falado para a legenda)."""
from PIL import Image, ImageDraw
from engine.base import (font, ease, mix, text, rrect, number, photo, check, cross, arrow, draw_ring, wrap,
                         DARK, DARK2, CREAM, INK, GREEN, GREEN_D, YELLOW, RED, MUTED, MUTED_L, LINE)

VW, VH = 1080, 1920
IMG = 'media/ep01/img/'
CAP_Y = 1430  # legenda (acima da faixa de botões do TikTok)


def vcanvas(bg=DARK):
    im = Image.new('RGB', (VW, VH), bg)
    return im, ImageDraw.Draw(im)


def vsource(d, s, bg=DARK):
    col = MUTED if bg == DARK else MUTED_L
    for k, ln in enumerate(wrap('Fonte: ' + s, font(24, 'Medium'), 900)):
        d.text((90, 1330 + k * 30), ln, font=font(24, 'Medium'), fill=col)


def vbrand(d, bg=DARK):
    col = MUTED if bg == DARK else MUTED_L
    draw_ring(d, (110, 150), 26, bg=bg)
    d.text((150, 150), 'Brasil em Parcelas', font=font(32, 'Bold'), fill=col, anchor='lm')


def caption(im, d, said, t, D):
    """Legenda queimada: trechos de até ~26 caracteres, no tempo proporcional ao texto."""
    words = said.split()
    chunks, cur = [], ''
    for w in words:
        if len((cur + ' ' + w).strip()) > 20 and cur:
            chunks.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    if cur:
        chunks.append(cur)
    total = sum(len(c) + 4 for c in chunks)
    talk = max(D - 0.35, 0.1)
    acc = 0
    for c in chunks:
        dur = talk * (len(c) + 4) / total
        if acc <= t < acc + dur or (c is chunks[-1] and t >= acc):
            f = font(58, 'DBlack')
            d.text((VW / 2, CAP_Y), c.upper(), font=f, fill=(255, 255, 255), anchor='mm', stroke_width=8,
                   stroke_fill=(0, 0, 0))
            break
        acc += dur


def title(d, s, bg, t, y=300, size=64, col=None):
    col = col or (CREAM if bg == DARK else INK)
    a = ease(t, 0, .4)
    for k, ln in enumerate(wrap(s, font(size, 'DBlack'), 920)):
        text(d, (VW / 2, y + k * (size + 12)), ln, font(size, 'DBlack'), col, anchor='mm', a=a, bg=bg)


# ---------------- cenas ----------------

def hook_card(lines_, col=YELLOW, bg=DARK, img=None):
    def f(t, D):
        im, d = vcanvas(bg)
        vbrand(d, bg)
        if img:
            photo(im, IMG + img, (90, 330, 990, 900), zoom=1 + .06 * t / D, a=ease(t, 0, .4), bg=bg)
        y = 1020 if img else 560
        for k, ln in enumerate(lines_):
            a = ease(t, .1 + k * .25, .5 + k * .25)
            text(d, (VW / 2, y + k * 110), ln, font(92, 'DBlack'), col if k == len(lines_) - 1 else CREAM,
                 anchor='mm', a=a, bg=bg)
        return im
    return f


def v_fipe_vs_real(t, D):  # fala 0
    im, d = vcanvas(DARK)
    vbrand(d)
    title(d, 'Usados de até 3 anos · 1º sem. 2026', DARK, t, y=290, size=44)
    for i, (lab, val, col, t0) in enumerate([('Tabela Fipe', 2.4, CREAM, .3), ('Venda real', 9.3, RED, D * .42)]):
        y0 = 420 + i * 400
        a = ease(t, t0, t0 + .5)
        rrect(d, (90, y0, 990, y0 + 340), 36, fill=mix(DARK, DARK2, a))
        text(d, (VW / 2, y0 + 70), lab, font(50, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK2)
        text(d, (VW / 2, y0 + 210), '−' + number(val * ease(t, t0, t0 + 1.2)) + '%', font(170, 'DBlack'), col,
             anchor='mm', a=a, bg=DARK2)
    text(d, (VW / 2, 1250), 'Quase 4 vezes mais', font(64, 'ExtraBold'), YELLOW, anchor='mm',
         a=ease(t, D * .78, D * .78 + .4), bg=DARK)
    vsource(d, 'Auto Avaliar, via g1')
    return im


def v_china(t, D):  # fala 1
    im, d = vcanvas(DARK)
    vbrand(d)
    a = ease(t, 0, .5)
    for k, ln in enumerate(['Achou que seu carro', 'ainda vale o que valia?']):
        text(d, (VW / 2, 520 + k * 90), ln, font(66, 'Bold'), CREAM, anchor='mm', a=a, bg=DARK)
    b = ease(t, D * .55, D * .55 + .5)
    text(d, (VW / 2, 820), 'O motivo:', font(56, 'SemiBold'), MUTED, anchor='mm', a=b, bg=DARK)
    text(d, (VW / 2, 1010), 'CHINA', font(int(200 * (.85 + .15 * b)), 'DBlack'), RED, anchor='mm', a=b, bg=DARK)
    return im


def v_fipe_def(t, D):  # fala 14
    im, d = vcanvas(DARK)
    vbrand(d)
    title(d, 'O que quase ninguém te conta', DARK, t, y=290, size=56, col=YELLOW)
    for i, (h, s, col, t0) in enumerate([('Tabela Fipe', 'média de preços ANUNCIADOS', MUTED, D * .25),
                                         ('Preço real', 'o que foi VENDIDO de verdade', GREEN, D * .6)]):
        y0 = 450 + i * 420
        b = ease(t, t0, t0 + .5)
        rrect(d, (90, y0, 990, y0 + 330), 36, fill=mix(DARK, DARK2, b), outline=mix(DARK, col, b), width=4)
        text(d, (VW / 2, y0 + 100), h, font(70, 'DBlack'), col, anchor='mm', a=b, bg=DARK2)
        text(d, (VW / 2, y0 + 220), s, font(46, 'Bold'), CREAM, anchor='mm', a=b, bg=DARK2)
    text(d, (VW / 2, 830), '≠', font(110, 'DBlack'), RED, anchor='mm', a=ease(t, D * .6, D * .6 + .4), bg=DARK)
    return im


def v_25(t, D):  # fala 15
    im, d = vcanvas(CREAM)
    vbrand(d, CREAM)
    title(d, 'Os 25 usados mais procurados', CREAM, t, y=300, size=60)
    text(d, (VW / 2, 420), 'queda em 12 meses, até ago/2026', font(38, 'Medium'), MUTED_L, anchor='mm',
         a=ease(t, 0, .4), bg=CREAM)
    for i, (lab, v, col, t0) in enumerate([('Preço negociado', 10.2, RED, D * .3), ('Tabela Fipe', 4.0, MUTED_L, D * .55)]):
        x0 = 230 + i * 380
        p = ease(t, t0, t0 + .9)
        hb = 62 * v * p
        if hb > 20:
            rrect(d, (x0, 1200 - hb, x0 + 240, 1200), 24, fill=col)
        text(d, (x0 + 120, 1160 - hb - 40), '−' + number(v * p) + '%', font(72, 'DBlack'), col, anchor='mm',
             a=ease(t, t0, t0 + .3), bg=CREAM)
        text(d, (x0 + 120, 1250), lab, font(38, 'Bold'), INK, anchor='mm', a=ease(t, t0, t0 + .3), bg=CREAM)
    vsource(d, 'Auto Avaliar, via O Hoje', CREAM)
    return im


def v_762(t, D):  # fala 16
    im, d = vcanvas(DARK)
    vbrand(d)
    title(d, 'Em outubro, a Fipe começou a cair', DARK, t, y=290, size=56)
    p = ease(t, D * .35, D * .35 + 1.6)
    n = int(round(76.2 * p))
    for k in range(100):
        r, c = divmod(k, 10)
        x, y = 150 + c * 80, 420 + r * 60
        rrect(d, (x, y, x + 64, y + 48), 8, fill=RED if k < n else DARK2)
    text(d, (VW / 2, 1110), number(76.2 * p) + '%', font(150, 'DBlack'), RED, anchor='mm', bg=DARK)
    text(d, (VW / 2, 1230), 'dos preços de referência caíram', font(42, 'Bold'), CREAM, anchor='mm',
         a=ease(t, D * .35, D * .35 + .5), bg=DARK)
    vsource(d, 'Tabela Fipe, via A Tarde')
    return im


def v_rank(t, D):  # fala 17
    im, d = vcanvas(CREAM)
    vbrand(d, CREAM)
    title(d, 'Quem mais perdeu: modelos 2025', CREAM, t, y=300, size=58)
    rows = [('Toyota Corolla', 21.2, 'corolla_1'), ('VW T-Cross', 20.9, 'tcross_0'), ('Honda HR-V', 20.0, 'hrv_0')]
    for i, (n_, v, ph) in enumerate(rows):
        t0 = D * .3 + i * D * .2
        a = ease(t, t0, t0 + .4)
        y = 440 + i * 290
        photo(im, IMG + ph + '.jpg', (90, y, 420, y + 230), radius=22, a=a, bg=CREAM)
        text(d, (460, y + 50), n_, font(46, 'Bold'), INK, a=a, bg=CREAM)
        text(d, (460, y + 120), '−' + number(v * ease(t, t0, t0 + .8)) + '%', font(88, 'DBlack'), RED, a=a, bg=CREAM)
    vsource(d, 'Auto Avaliar, via Itatiaia · fotos: Wikimedia Commons', CREAM)
    return im


def v_suv23(t, D):  # fala 18
    im, d = vcanvas(DARK)
    vbrand(d)
    title(d, 'Quem comprou SUV em 2023', DARK, t, y=290, size=60)
    rows = [('BYD Song Plus', 'R$ 270 mil', 'R$ 164 mil', '−39%', 'songplus_0', D * .1),
            ('Jeep Compass', 'R$ 231 mil', 'R$ 156 mil', '−32%', 'compass_0', D * .5)]
    for i, (m, p_, f_, l_, ph, t0) in enumerate(rows):
        a = ease(t, t0, t0 + .5)
        y = 400 + i * 450
        rrect(d, (70, y, 1010, y + 410), 30, fill=mix(DARK, DARK2, a))
        photo(im, IMG + ph + '.jpg', (95, y + 25, 445, y + 255), radius=20, a=a, bg=DARK2)
        text(d, (480, y + 50), m, font(48, 'Bold'), CREAM, a=a, bg=DARK2)
        text(d, (480, y + 120), 'pagou ' + p_, font(40, 'Medium'), MUTED, a=a, bg=DARK2)
        text(d, (480, y + 175), 'Fipe hoje ' + f_, font(40, 'Bold'), CREAM, a=a, bg=DARK2)
        text(d, (VW / 2, y + 335), l_, font(100, 'DBlack'), RED, anchor='mm', a=a, bg=DARK2)
    vsource(d, 'Motorshow (Fipe de mar/2026) · fotos: Wikimedia Commons')
    return im


def v_metade(t, D):  # fala 19
    im, d = vcanvas(CREAM)
    vbrand(d, CREAM)
    title(d, 'No mesmo período', CREAM, t, y=300, size=64)
    for i, (n_, v, col, ph) in enumerate([('Song Plus', 39.1, RED, 'songplus_0'),
                                          ('Corolla Cross híbrido', 18.7, GREEN_D, 'corollacross_3')]):
        t0 = .2 + i * D * .3
        a = ease(t, t0, t0 + .4)
        y = 430 + i * 380
        photo(im, IMG + ph + '.jpg', (90, y, 400, y + 210), radius=22, a=a, bg=CREAM)
        text(d, (440, y + 30), n_, font(44, 'Bold'), INK, a=a, bg=CREAM)
        text(d, (440, y + 100), '−' + number(v * ease(t, t0, t0 + .8)) + '%', font(90, 'DBlack'), col, a=a, bg=CREAM)
    text(d, (VW / 2, 1220), 'Metade', font(120, 'DBlack'), GREEN_D, anchor='mm', a=ease(t, D * .6, D * .6 + .4), bg=CREAM)
    vsource(d, 'Motorshow · fotos: Wikimedia Commons', CREAM)
    return im


def v_resumo(t, D):  # fala 21
    im, d = vcanvas(CREAM)
    vbrand(d, CREAM)
    for k, (s, t0) in enumerate([('Mais novo', .2), ('Mais caro', D * .18), ('Concorre com chinês', D * .34)]):
        text(d, (VW / 2, 420 + k * 120), s, font(76, 'DBlack'), INK, anchor='mm', a=ease(t, t0, t0 + .4), bg=CREAM)
    a = ease(t, D * .5, D * .5 + .4)
    arrow(d, (VW / 2, 800), (VW / 2, 900), RED, width=14, head=36, prog=a)
    text(d, (VW / 2, 1000), 'perdeu mais', font(96, 'DBlack'), RED, anchor='mm', a=a, bg=CREAM)
    b = ease(t, D * .72, D * .72 + .4)
    rrect(d, (90, 1120, 990, 1290), 30, fill=mix(CREAM, GREEN_D, b))
    text(d, (VW / 2, 1180), 'Popular antigo: protegido.', font(50, 'ExtraBold'), CREAM, anchor='mm', a=b, bg=GREEN_D)
    text(d, (VW / 2, 1240), 'Por enquanto.', font(50, 'ExtraBold'), YELLOW, anchor='mm', a=b, bg=GREEN_D)
    return im


def v_descontos(t, D):  # fala 7
    im, d = vcanvas(DARK)
    vbrand(d)
    title(d, 'O carro novo ficou mais barato', DARK, t, y=290, size=58)
    rows = [('Outlander híbrido', 'até −R$ 55 mil', 'outlander_0', .4),
            ('Compass Sport', 'R$ 174 → 147 mil', 'compass_0', D * .3)]
    for i, (n_, v, ph, t0) in enumerate(rows):
        a = ease(t, t0, t0 + .5)
        y = 420 + i * 330
        rrect(d, (70, y, 1010, y + 290), 28, fill=mix(DARK, DARK2, a))
        photo(im, IMG + ph + '.jpg', (95, y + 25, 405, y + 265), radius=20, a=a, bg=DARK2)
        text(d, (440, y + 70), n_, font(44, 'Bold'), CREAM, a=a, bg=DARK2)
        text(d, (440, y + 150), v, font(54, 'DBlack'), YELLOW, a=a, bg=DARK2)
    a = ease(t, D * .62, D * .62 + .5)
    rrect(d, (70, 1100, 1010, 1270), 28, fill=mix(DARK, DARK2, a))
    text(d, (110, 1185), 'Preço médio do carro novo', font(42, 'Bold'), CREAM, anchor='lm', a=a, bg=DARK2)
    text(d, (970, 1185), '−3,5%', font(64, 'DBlack'), GREEN, anchor='rm', a=a, bg=DARK2)
    vsource(d, 'Auto Avaliar e Bright Consulting, via Itatiaia · fotos: Wikimedia Commons')
    return im


def v_comprar(t, D):  # fala 23
    im, d = vcanvas(CREAM)
    vbrand(d, CREAM)
    title(d, 'Se você vai comprar', CREAM, t, y=330, size=76, col=GREEN_D)
    text(d, (VW / 2, 470), 'um dos melhores momentos', font(50, 'Bold'), INK, anchor='mm', a=ease(t, .3, .8), bg=CREAM)
    text(d, (VW / 2, 535), 'dos últimos anos', font(50, 'Bold'), INK, anchor='mm', a=ease(t, .3, .8), bg=CREAM)
    b = ease(t, D * .55, D * .55 + .5)
    cx, cy = VW / 2, 860
    d.polygon([(cx, cy - 200), (cx + 220, cy + 180), (cx - 220, cy + 180)], fill=mix(CREAM, YELLOW, b))
    text(d, (cx, cy + 60), '!', font(230, 'DBlack'), INK, anchor='mm', a=b, bg=YELLOW)
    text(d, (VW / 2, 1200), 'Cuidado com a armadilha', font(60, 'ExtraBold'), RED, anchor='mm', a=b, bg=CREAM)
    return im


def v_taos(t, D):  # fala 24
    im, d = vcanvas(DARK)
    vbrand(d)
    title(d, 'Custo total no fim', DARK, t, y=290, size=64)
    for i, (h, s, v, col, ph, t0) in enumerate([('Taos seminovo', 'financiado a 1,6% ao mês', 178, RED, 'taos_3', D * .2),
                                                ('Compass zero', 'com desconto', 147, GREEN, 'compass_0', D * .42)]):
        y = 400 + i * 400
        a = ease(t, t0, t0 + .5)
        photo(im, IMG + ph + '.jpg', (70, y, 420, y + 240), radius=22, a=a)
        text(d, (450, y + 20), h, font(48, 'Bold'), CREAM, a=a, bg=DARK)
        text(d, (450, y + 80), s, font(34, 'Medium'), MUTED, a=a, bg=DARK)
        text(d, (450, y + 135), f'~R$ {int(v * ease(t, t0, t0 + .9))} mil', font(76, 'DBlack'), col, a=a, bg=DARK)
    c = ease(t, D * .65, D * .65 + .4)
    rrect(d, (140, 1180, 940, 1290), 55, fill=mix(DARK, YELLOW, c))
    text(d, (VW / 2, 1235), '~R$ 31 mil a mais', font(58, 'DBlack'), DARK, anchor='mm', a=c, bg=YELLOW)
    vsource(d, 'Auto Avaliar, via Itatiaia · fotos: Wikimedia Commons')
    return im


def v_chines_usado(t, D):  # fala 25
    im, d = vcanvas(CREAM)
    vbrand(d, CREAM)
    title(d, 'E o chinês usado?', CREAM, t, y=310, size=72)
    for i, (h, s, col, t0, ok) in enumerate([('Comprar usado', 'a maior perda ficou com o 1º dono', GREEN_D, D * .35, True),
                                             ('Comprar zero para revender', 'você é quem perde', RED, D * .65, False)]):
        y = 460 + i * 380
        a = ease(t, t0, t0 + .5)
        rrect(d, (90, y, 990, y + 320), 32, fill=mix(CREAM, (255, 252, 244), a), outline=mix(CREAM, col, a), width=5)
        if a > .3:
            (check if ok else cross)(d, (180, y + 95), 70, col, width=14)
        text(d, (250, y + 95), h, font(48, 'ExtraBold'), col, anchor='lm', a=a, bg=(255, 252, 244))
        for k, ln in enumerate(wrap(s, font(44, 'Bold'), 800)):
            text(d, (130, y + 180 + k * 56), ln, font(44, 'Bold'), INK, a=a, bg=(255, 252, 244))
    return im


def v_cta(t, D):
    im, d = vcanvas(DARK)
    draw_ring(d, (VW / 2, 620), 190, prog=ease(t, 0, 1.0))
    a = ease(t, .4, .9)
    text(d, (VW / 2, 920), 'Brasil em Parcelas', font(92, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    text(d, (VW / 2, 1020), 'vídeo completo no YouTube', font(50, 'Bold'), YELLOW, anchor='mm', a=a, bg=DARK)
    return im


A = ('fipe', 'A Fipe caiu 2,4%. O seu carro caiu 9,3%',
     [('ep01', 0, v_fipe_vs_real), ('ep01', 1, v_china), ('ep01', 14, v_fipe_def), ('ep01', 15, v_25),
      ('ep01', 16, v_762), ('ep01c', 2, v_cta)])
B = ('suv2023', 'Quem comprou SUV em 2023 perdeu até 39%',
     [('ep01c', 0, hook_card(['Comprou SUV', 'em 2023?', 'Notícia ruim.'], RED, img='songplus_0.jpg')),
      ('ep01', 17, v_rank), ('ep01', 18, v_suv23), ('ep01', 19, v_metade), ('ep01', 21, v_resumo),
      ('ep01c', 2, v_cta)])
C = ('armadilha', 'A armadilha do seminovo financiado',
     [('ep01c', 1, hook_card(['Vai financiar', 'um seminovo?', 'Faz essa conta.'], YELLOW, img='taos_3.jpg')),
      ('ep01', 7, v_descontos), ('ep01', 23, v_comprar), ('ep01', 24, v_taos), ('ep01', 25, v_chines_usado),
      ('ep01c', 2, v_cta)])
CORTES = [A, B, C]
