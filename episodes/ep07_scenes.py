"""Ep07 — Novo limite do MEI 2027: vale a pena voltar? Uma cena por fala."""
import math
from engine.base import *
from episodes.ep02_scenes import chip
from episodes.ep03_scenes import card, title, brl, WHITE
from episodes.ep06_scenes import shade, count, person, tag, kicker, lower, big, hbar, BLK

IMG = 'media/ep07/img/'
NAVY = (38, 58, 104)
AMBER = (214, 130, 60)
CONTA = 'cálculo do canal; Simples Nacional (1ª faixa) e salário mínimo de R$ 1.743'


def bg(im, name, t, D, zoom=1.0, z=.07, top=.18, bottom=.88, start=.35):
    photo(im, IMG + name, (0, 0, W, H), radius=0, zoom=zoom + z * t / max(D, .1))
    shade(im, top, bottom, start)


def paulo(d, cx, cy, s, a=1.0, b=CREAM):
    person(d, cx, cy, s, (34, 110, 70), (176, 118, 84), a, b, beard=True)


def renata(d, cx, cy, s, a=1.0, b=CREAM):
    if a > 0:  # cabelo comprido atrás
        d.rounded_rectangle((cx - s * .6, cy - s * .55, cx + s * .6, cy + s * .95), int(s * .5), fill=mix(b, (52, 34, 26), a))
    person(d, cx, cy, s, (222, 160, 40), (196, 140, 104), a, b, hair=(52, 34, 26))


def marcos(d, cx, cy, s, a=1.0, b=CREAM):
    person(d, cx, cy, s, (110, 116, 124), (206, 158, 124), a, b, hair=(150, 150, 150))


def at(t, D, f, dur=.45):
    return ease(t, D * f, D * f + dur)


def pill(d, y, s, a, b, col=YELLOW, fg=DARK, size=50, w=None):
    f = font(size, 'ExtraBold')
    w = w or d.textlength(s, font=f) + 110
    if a > 0:
        rrect(d, (W / 2 - w / 2, y, W / 2 + w / 2, y + size + 60), (size + 60) // 2, fill=mix(b, col, a))
        text(d, (W / 2, y + (size + 60) / 2), s, f, fg, anchor='mm', a=a, bg=col)


def ruler(d, y, a, b, mark=None, prog=1.0, who=None, col=RED):
    """Régua das faixas de faturamento de 2026 (0 a 140 mil)."""
    x0, w, mx = 160, 1600, 140
    X = lambda v: x0 + w * v / mx
    for v0, v1, c in [(0, 81, GREEN_D), (81, 97.2, GREEN), (97.2, 110, YELLOW), (110, 140, RED)]:
        if a > 0:
            d.rectangle((X(v0) + 2, y, X(v1) - 2, y + 90), fill=mix(b, c, a))
    fg = CREAM if b == DARK else INK
    for v, s, dy in [(81, '81 mil', 0), (97.2, '97,2 mil', 0), (110, '110 mil', 0)]:
        text(d, (X(v), y + 125 + dy), s, font(34, 'DBlack'), fg, anchor='mm', a=a, bg=b)
    if mark and prog > 0:
        x = X(mark * prog)
        d.polygon([(x - 26, y - 46), (x + 26, y - 46), (x, y - 6)], fill=col)
        text(d, (x, y - 80), who, font(44, 'DBlack'), fg, anchor='mm', a=prog, bg=b)
    return X


# ------------------------------------------------------------ abertura
def s00(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 170), 'limite do MEI', 60, MUTED, ease(t, 0, .3), DARK, w='Bold')
    v = count(t, .1, 1.3, 81, 110)
    big(d, (W / 2, 350), f'R$ {v:.0f} mil', 230, YELLOW, ease(t, 0, .3), DARK)
    big(d, (W / 2, 530), 'a partir de janeiro de 2027', 54, CREAM, at(t, D, .18), DARK, w='ExtraBold')
    c = at(t, D, .6)
    card(d, (360, 640, 1560, 940), DARK, c, fill=DARK2, outline=False)
    text(d, (W / 2, 710), 'prazo pra pedir a volta', font(44, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK2)
    text(d, (W / 2, 830), '4 a 29 de janeiro', font(110, 'DBlack'), CREAM, anchor='mm', a=c, bg=DARK2)
    brand(d)
    return im


def s01(t, D):
    im, d = canvas(BLK)
    bg(im, 'cena.jpg', t, D, zoom=1.0, top=.05, bottom=.92, start=.35)
    d = ImageDraw.Draw(im)
    lower(d, ['Perdeu o prazo?', ('+ R$ 8.800 no ano', RED)], t, D, starts=[D * .05, D * .6], size=92, y=760)
    brand(d, BLK)
    return im


def s02(t, D):
    im, d = canvas(DARK)
    title(d, 'Nesse vídeo', DARK, ease(t, 0, .4))
    for i, (s, f, col) in enumerate([('Quem volta sozinho', .12, GREEN), ('Quem precisa pedir', .28, YELLOW),
                                     ('Quem não pode voltar', .42, RED), ('No final: quando voltar é má ideia', .62, CREAM)]):
        c = at(t, D, f)
        y = 260 + i * 170
        card(d, (140, y, 1780, y + 140), DARK, c, fill=DARK2, outline=False)
        if c > 0:
            d.ellipse((190, y + 45, 240, y + 95), fill=mix(DARK2, col, c))
        text(d, (290, y + 70), s, font(56, 'ExtraBold'), CREAM, anchor='lm', a=c, bg=DARK2)
    brand(d)
    return im


# ------------------------------------------------------------ o limite
def s03(t, D):
    im, d = canvas(CREAM)
    title(d, 'O limite do MEI por ano', CREAM, ease(t, 0, .4))
    for i, (yr, v, col, f) in enumerate([(2026, 81, INK, .12), (2027, 110, GREEN_D, .38), (2028, 140, GREEN, .58)]):
        c = at(t, D, f, .8)
        x = 420 + i * 540
        h = 520 * v / 140 * c
        if c > 0:
            rrect(d, (x - 150, 880 - h, x + 150, 880), min(20, int(h / 2)), fill=col)
        text(d, (x, 880 - h - 50), f'R$ {v} mil', font(64, 'DBlack'), col, anchor='mm', a=c, bg=CREAM)
        text(d, (x, 930), str(yr), font(48, 'ExtraBold'), INK, anchor='mm', a=c, bg=CREAM)
    source(d, 'Lei Complementar 238/2026', CREAM)
    brand(d, CREAM)
    return im


def s04(t, D):
    im, d = canvas(DARK)
    title(d, 'É média, não é teto por mês', DARK, ease(t, 0, .4), sub='R$ 110 mil ÷ 12 = R$ 9.166')
    vals = [15, 4, 9, 11, 7, 12, 6, 10, 8, 9, 7, 12]
    base, k = 860, 34
    for i, v in enumerate(vals):
        c = at(t, D, .3 + i * .025, .4)
        x = 200 + i * 130
        if c > 0:
            rrect(d, (x, base - v * k * c, x + 95, base), 12, fill=GREEN if v <= 9.2 else YELLOW)
        text(d, (x + 47, base - v * k * c - 28), f'{v}', font(34, 'DBlack'), CREAM, anchor='mm', a=c, bg=DARK)
        text(d, (x + 47, base + 32), 'JFMAMJJASOND'[i], font(30, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK)
    a = at(t, D, .15)
    if a > 0:
        d.line((180, base - 9.166 * k, 180 + 1560 * a, base - 9.166 * k), fill=CREAM, width=4)
    big(d, (W / 2, 970), 'o que conta é o total do ano: R$ 110 mil', 54, YELLOW, at(t, D, .78), DARK, w='ExtraBold')
    brand(d)
    return im


def s05(t, D):
    im, d = canvas(CREAM)
    title(d, 'Faturamento não é lucro', CREAM, ease(t, 0, .4))
    for i, (s, v, col, f) in enumerate([('vendeu', 110, GREEN_D, .2), ('gastou em mercadoria', 60, RED, .42)]):
        c = at(t, D, f, .6)
        y = 300 + i * 200
        text(d, (160, y + 65), s, font(48, 'ExtraBold'), INK, anchor='lm', a=c, bg=CREAM)
        hbar(d, 720, y, 1000 * v / 110, 130, col, c, CREAM)
        text(d, (760, y + 65), f'R$ {v} mil', font(56, 'DBlack'), WHITE, anchor='lm', a=c, bg=col)
    pill(d, 780, 'pro governo, você faturou R$ 110 mil', at(t, D, .66), CREAM, col=INK, fg=YELLOW, size=56)
    brand(d, CREAM)
    return im


def s06(t, D):
    im, d = canvas(DARK)
    title(d, 'Funcionários', DARK, ease(t, 0, .4))
    for k, (h, n, f, col) in enumerate([('até 2026', 1, .5, MUTED), ('a partir de 2027', 2, .15, YELLOW)]):
        c = at(t, D, f)
        x = 160 + k * 820
        card(d, (x, 240, x + 780, 760), DARK, c, fill=DARK2, outline=False)
        text(d, (x + 390, 310), h, font(46, 'Bold'), col, anchor='mm', a=c, bg=DARK2)
        for j in range(n):
            person(d, x + 390 + (j - (n - 1) / 2) * 260, 460, 90, (70, 110, 150), (190, 134, 98), c, DARK2)
        text(d, (x + 390, 710), f'{n} funcionário' + ('s' if n > 1 else ''), font(50, 'DBlack'), CREAM, anchor='mm', a=c, bg=DARK2)
    big(d, (W / 2, 880), 'recebendo um salário mínimo ou o piso da categoria', 48, MUTED, at(t, D, .65), DARK, w='Bold')
    source(d, 'Lei Complementar 238/2026')
    brand(d)
    return im


# ------------------------------------------------------------ as três histórias
def s07(t, D):
    im, d = canvas(CREAM)
    big(d, (W / 2, 180), 'Com quem você se parece?', 76, INK, at(t, D, .1), CREAM)
    for k, (fn, n, s) in enumerate([(paulo, 'PAULO', 'R$ 96 mil'), (renata, 'RENATA', 'R$ 105 mil'), (marcos, 'MARCOS', 'R$ 125 mil')]):
        c = at(t, D, .2 + k * .15)
        x = 400 + k * 560
        fn(d, x, 440, 120, c)
        tag(d, x, 740, n, NAVY, c, CREAM, size=40, anchor='m')
        text(d, (x, 860), s, font(54, 'DBlack'), INK, anchor='mm', a=c, bg=CREAM)
    text(d, (W / 2, 950), 'faturamento em 2026', font(38, 'Bold'), MUTED_L, anchor='mm', a=at(t, D, .6), bg=CREAM)
    brand(d, CREAM)
    return im


def s08(t, D):
    im, d = canvas(CREAM)
    paulo(d, 260, 200, 80, ease(t, 0, .4))
    text(d, (400, 170), 'Paulo, eletricista', font(64, 'DBlack'), INK, anchor='lm', a=ease(t, 0, .4), bg=CREAM)
    text(d, (400, 250), 'faturou R$ 96 mil em 2026', font(48, 'ExtraBold'), MUTED_L, anchor='lm', a=at(t, D, .15), bg=CREAM)
    ruler(d, 580, at(t, D, .25), CREAM, 96, at(t, D, .35, 1.0), 'R$ 96 mil')
    pill(d, 830, 'passou do limite, mas menos de 20%', at(t, D, .6), CREAM, col=GREEN_D, fg=WHITE, size=52)
    source(d, 'Receita Federal, orientação de dezembro de 2026', CREAM)
    brand(d, CREAM)
    return im


def s09(t, D):
    im, d = canvas(BLK)
    bg(im, 'paulo.jpg', t, D, top=.05, bottom=.88, start=.45)
    d = ImageDraw.Draw(im)
    kicker(d, 'PAULO', t, .1)
    lower(d, ['Não precisa pedir nada.', ('Volta sozinho em 1º de janeiro.', YELLOW)], t, D, starts=[D * .05, D * .45], size=76, y=800)
    brand(d, BLK)
    return im


def s10(t, D):
    im, d = canvas(CREAM)
    title(d, 'Mas não sai de graça', CREAM, ease(t, 0, .4))
    rows = [('faturou', 'R$ 96 mil', INK, .1), ('limite de 2026', '− R$ 81 mil', INK, .2), ('passou', 'R$ 15 mil', RED, .32)]
    for i, (s, v, col, f) in enumerate(rows):
        c = at(t, D, f)
        y = 300 + i * 110
        text(d, (300, y), s, font(52, 'ExtraBold'), MUTED_L, anchor='lm', a=c, bg=CREAM)
        text(d, (1620, y), v, font(64, 'DBlack'), col, anchor='rm', a=c, bg=CREAM)
    a = at(t, D, .3)
    if a > 0:
        d.line((300, 465, 1620, 465), fill=mix(CREAM, LINE, a), width=4)
    c = at(t, D, .58)
    card(d, (300, 640, 1620, 880), CREAM, c)
    text(d, (360, 760), '6% de imposto', font(54, 'ExtraBold'), INK, anchor='lm', a=c, bg=WHITE)
    text(d, (1560, 760), '≈ R$ 900', font(110, 'DBlack'), RED, anchor='rm', a=c, bg=WHITE)
    source(d, 'cálculo do canal; alíquota inicial de serviços no Simples Nacional', CREAM)
    brand(d, CREAM)
    return im


def s11(t, D):
    im, d = canvas(CREAM)
    renata(d, 260, 200, 80, ease(t, 0, .4))
    text(d, (400, 170), 'Renata, loja de roupas na internet', font(60, 'DBlack'), INK, anchor='lm', a=ease(t, 0, .4), bg=CREAM)
    text(d, (400, 250), 'faturou R$ 105 mil em 2026', font(48, 'ExtraBold'), MUTED_L, anchor='lm', a=at(t, D, .22), bg=CREAM)
    ruler(d, 580, at(t, D, .28), CREAM, 105, at(t, D, .34, 1.0), 'R$ 105 mil')
    pill(d, 830, 'pode voltar, mas nada é automático', at(t, D, .66), CREAM, col=YELLOW, size=52)
    source(d, 'Receita Federal, orientação de dezembro de 2026', CREAM)
    brand(d, CREAM)
    return im


def cal(d, x, y, b, a, t, D, f):
    """Janeiro de 2027 (dia 1 = sexta-feira)."""
    for i, s in enumerate('DSTQQSS'):
        text(d, (x + i * 110 + 50, y), s, font(34, 'Bold'), MUTED, anchor='mm', a=a, bg=b)
    for n in range(1, 32):
        p = n + 4
        cx, cy = x + (p % 7) * 110, y + 40 + (p // 7) * 92
        on = 4 <= n <= 29
        c = ease(t, D * f + (n - 4) * .035, D * f + (n - 4) * .035 + .25) if on else 0
        col = mix(DARK2, RED if n == 29 else GREEN_D, c)
        if a > 0:
            rrect(d, (cx, cy, cx + 100, cy + 82), 14, fill=mix(b, col, a))
        text(d, (cx + 50, cy + 41), str(n), font(38, 'DBlack'), CREAM if on else MUTED, anchor='mm', a=a, bg=col)


def s12(t, D):
    im, d = canvas(DARK)
    title(d, 'A Renata tem que pedir', DARK, ease(t, 0, .4))
    a = ease(t, .1, .5)
    text(d, (160, 280), 'JANEIRO DE 2027', font(44, 'DBlack'), YELLOW, a=a, bg=DARK)
    cal(d, 160, 380, DARK, a, t, D, .25)
    for i, (h, s, f) in enumerate([('onde', 'Portal do Simples Nacional', .12), ('quando', '4 a 29 de janeiro', .32), ('o quê', 'opção pelo Simei', .52)]):
        c = at(t, D, f)
        y = 300 + i * 150
        text(d, (1080, y), h, font(36, 'Bold'), MUTED, anchor='lm', a=c, bg=DARK)
        text(d, (1080, y + 55), s, font(50, 'DBlack'), CREAM, anchor='lm', a=c, bg=DARK)
    text(d, (1080, 810), 'esqueceu? fora em 2027', font(50, 'DBlack'), RED, anchor='lm', a=at(t, D, .74), bg=DARK)
    source(d, 'Receita Federal')
    brand(d)
    return im


def s13(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .3)
    if a > 0:
        chip(d, (W / 2, 240), 'PEGADINHA', font(50, 'DBlack'), DARK, YELLOW, a, DARK, anchor='m')
    big(d, (W / 2, 500), 'Voltar em janeiro', 100, CREAM, at(t, D, .45), DARK)
    big(d, (W / 2, 640), 'não apaga o imposto de 2026.', 100, RED, at(t, D, .62), DARK)
    brand(d)
    return im


def s14(t, D):
    im, d = canvas(CREAM)
    title(d, 'A conta de 2026 da Renata', CREAM, ease(t, 0, .4), sub='passou de 20%: a saída do MEI vale desde 1º de janeiro de 2026')
    p = at(t, D, .15, 1.4)
    for i in range(12):
        x = 160 + i * 134
        on = p * 12 > 11 - i
        rrect(d, (x, 320, x + 122, 440), 14, fill=RED if on else WHITE, outline=LINE, width=3)
        text(d, (x + 61, 380), ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'][i], font(36, 'DBlack'),
             WHITE if on else INK, anchor='mm', bg=RED if on else WHITE)
    text(d, (W / 2, 500), 'ano inteiro como microempresa', font(44, 'ExtraBold'), RED, anchor='mm', a=at(t, D, .4), bg=CREAM)
    c = at(t, D, .62)
    card(d, (300, 600, 1620, 860), CREAM, c)
    text(d, (360, 730), '4% de R$ 105 mil', font(54, 'ExtraBold'), INK, anchor='lm', a=c, bg=WHITE)
    text(d, (1560, 730), '≈ R$ 4.200', font(110, 'DBlack'), RED, anchor='rm', a=c, bg=WHITE)
    text(d, (W / 2, 920), 'fora juros e multa', font(42, 'Bold'), MUTED_L, anchor='mm', a=at(t, D, .85), bg=CREAM)
    source(d, 'cálculo do canal, sem descontar as guias já pagas; alíquota inicial do comércio', CREAM)
    brand(d, CREAM)
    return im


def s15(t, D):
    im, d = canvas(DARK)
    title(d, 'A ordem certa pra Renata', DARK, ease(t, 0, .4), sub='dívida em aberto pode travar o pedido')
    for i, (n, s, f) in enumerate([('1', 'acertar 2026', .62), ('2', 'pedir o MEI', .8)]):
        c = at(t, D, f)
        x = 160 + i * 840
        card(d, (x, 360, x + 740, 760), DARK, c, fill=DARK2, outline=False)
        text(d, (x + 370, 490), n, font(150, 'DBlack'), YELLOW, anchor='mm', a=c, bg=DARK2)
        text(d, (x + 370, 660), s, font(64, 'DBlack'), CREAM, anchor='mm', a=c, bg=DARK2)
    p = at(t, D, .74)
    if p > 0:
        arrow(d, (912, 560), (988, 560), YELLOW, width=12, head=34, prog=p)
    e = at(t, D, .1) * (1 - at(t, D, .56, .3))
    big(d, (W / 2, 560), 'dívida aberta = pedido travado', 76, RED, e, DARK)
    brand(d)
    return im


def s16(t, D):
    im, d = canvas(CREAM)
    marcos(d, 260, 200, 80, ease(t, 0, .4))
    text(d, (400, 170), 'Marcos', font(64, 'DBlack'), INK, anchor='lm', a=ease(t, 0, .4), bg=CREAM)
    text(d, (400, 250), 'faturou R$ 125 mil em 2026', font(48, 'ExtraBold'), MUTED_L, anchor='lm', a=at(t, D, .1), bg=CREAM)
    ruler(d, 540, at(t, D, .18), CREAM, 125, at(t, D, .22, 1.0), 'R$ 125 mil')
    pill(d, 730, 'não volta em 2027', at(t, D, .36), CREAM, col=RED, fg=WHITE, size=52)
    big(d, (W / 2, 920), 'até R$ 140 mil em 2027? pode pedir pra 2028', 50, GREEN_D, at(t, D, .62), CREAM, w='ExtraBold')
    brand(d, CREAM)
    return im


def s17(t, D):
    im, d = canvas(DARK)
    title(d, 'Abriu a empresa no meio de 2026?', DARK, ease(t, 0, .4), sub='o limite é proporcional aos meses')
    for i in range(12):
        x = 160 + i * 134
        c = ease(t, D * .3 + (i - 6) * .12, D * .3 + (i - 6) * .12 + .3) if i >= 6 else 0
        col = mix(DARK2, GREEN, c)
        rrect(d, (x, 340, x + 122, 470), 14, fill=col)
        text(d, (x + 61, 405), ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'][i], font(36, 'DBlack'),
             CREAM if i >= 6 else MUTED, anchor='mm', bg=col)
    text(d, (W / 2, 550), 'abriu em julho: 6 meses', font(50, 'ExtraBold'), CREAM, anchor='mm', a=at(t, D, .42), bg=DARK)
    c = at(t, D, .68)
    big(d, (560, 760), 'R$ 110 mil', 100, MUTED, c, DARK)
    if c > 0:
        arrow(d, (840, 760), (960, 760), YELLOW, width=14, head=40, prog=c)
    big(d, (1360, 760), 'R$ 55 mil', 130, YELLOW, at(t, D, .8), DARK)
    brand(d)
    return im


def s18(t, D):
    im, d = canvas(CREAM)
    title(d, 'Saiu do MEI em 2024 ou 2025?', CREAM, ease(t, 0, .4))
    for i, (s, f, fn, col) in enumerate([('o pedido também é em janeiro', .3, check, GREEN_D), ('no mesmo portal', .46, check, GREEN_D)]):
        c = at(t, D, f)
        y = 340 + i * 130
        if c > 0:
            fn(d, (220, y), 40, mix(CREAM, col, c), width=12)
        text(d, (300, y), s, font(60, 'ExtraBold'), INK, anchor='lm', a=c, bg=CREAM)
    c = at(t, D, .62)
    card(d, (160, 640, 1760, 890), CREAM, c, fill=INK, outline=False)
    text(d, (W / 2, 715), 'confira hoje:', font(44, 'Bold'), MUTED, anchor='mm', a=c, bg=INK)
    text(d, (W / 2, 805), 'sua empresa ainda está no Simples Nacional?', font(62, 'DBlack'), YELLOW, anchor='mm', a=c, bg=INK)
    brand(d, CREAM)
    return im


def s19(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 240), 'entrada no Simples Nacional pra 2027', 54, MUTED, ease(t, 0, .4), DARK, w='Bold')
    big(d, (W / 2, 430), 'até 15 de outubro', 150, CREAM, at(t, D, .25), DARK)
    p = at(t, D, .38, .5)
    if p > 0:
        d.line((320, 440, 320 + 1280 * p, 420), fill=RED, width=20)
    pill(d, 680, 'fora do Simples? fale com um contador antes', at(t, D, .6), DARK, col=YELLOW, size=52)
    source(d, 'Resolução CGSN nº 194/2026')
    brand(d)
    return im


# ------------------------------------------------------------ quem não pode
def s20(t, D):
    im, d = canvas(BLK)
    bg(im, 'marcos.jpg', t, D, top=.1, bottom=.92, start=.3)
    d = ImageDraw.Draw(im)
    lower(d, [('Quem fica de fora', RED), 'mesmo faturando pouco: 4 situações'], t, D, starts=[D * .05, D * .4], size=80, y=790)
    brand(d, BLK)
    return im


def nope(n, head, items, src=None):
    def s(t, D):
        im, d = canvas(CREAM)
        a = ease(t, 0, .4)
        for i in range(4):
            col = RED if i < n else (214, 208, 192)
            rrect(d, (140 + i * 90, 120, 210 + i * 90, 136), 8, fill=mix(CREAM, col, a))
        text(d, (140, 175), f'{n}. {head}', font(80, 'DBlack'), RED, a=a, bg=CREAM)
        for i, (s_, f, ok) in enumerate(items):
            c = at(t, D, f)
            y = 390 + i * 145
            rrect(d, (140, y, 1780, y + 120), 26, fill=mix(CREAM, WHITE, c), outline=mix(CREAM, LINE, c), width=3)
            if c > 0:
                (check if ok else cross)(d, (215, y + 60), 32, mix(WHITE, GREEN_D if ok else RED, c), width=11)
            text(d, (290, y + 60), s_, font(50, 'ExtraBold'), INK, anchor='lm', a=c, bg=WHITE)
        if src:
            source(d, src, CREAM)
        brand(d, CREAM)
        return im
    return s


s21 = nope(1, 'Empresa limitada', [('empresário individual', .2, True), ('LTDA, mesmo com um único dono', .45, False),
                                   ('só pedir em janeiro não basta', .78, False)])
s22 = nope(2, 'Outra empresa no seu nome', [('sócio, titular ou administrador', .12, False),
                                           ('aquela sociedade antiga com o cunhado', .45, False), ('parada também conta', .7, False)])


def s23(t, D):
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    for i in range(4):
        rrect(d, (140 + i * 90, 120, 210 + i * 90, 136), 8, fill=mix(CREAM, RED if i < 3 else (214, 208, 192), a))
    text(d, (140, 175), '3. Atividade fora da lista', font(80, 'DBlack'), RED, a=a, bg=CREAM)
    for k, (h, col, L, f) in enumerate([('pode', GREEN_D, ['cabeleireiro', 'eletricista', 'fotógrafo'], .42),
                                        ('não pode', RED, ['médico', 'advogado', 'engenheiro'], .7)]):
        c = at(t, D, f)
        x = 140 + k * 840
        card(d, (x, 360, x + 800, 860), CREAM, c)
        text(d, (x + 60, 430), h, font(54, 'DBlack'), col, anchor='lm', a=c, bg=WHITE)
        for i, s_ in enumerate(L):
            ci = at(t, D, f + .02 + i * .05)
            if ci > 0:
                (check if k == 0 else cross)(d, (x + 90, 540 + i * 105), 28, mix(WHITE, col, ci), width=10)
            text(d, (x + 150, 540 + i * 105), s_, font(52, 'ExtraBold'), INK, anchor='lm', a=ci, bg=WHITE)
    source(d, 'lista oficial em gov.br/mei, "ocupações permitidas"', CREAM)
    brand(d, CREAM)
    return im


s24 = nope(4, 'Pendências (resolva até 29/01)', [('guia atrasada', .12, False), ('declaração anual não entregue', .26, False),
                                                 ('dívida com o estado ou a prefeitura', .46, False)])


# ------------------------------------------------------------ a conta
def s25(t, D):
    im, d = canvas(BLK)
    bg(im, 'calculadora.jpg', t, D, top=.3, bottom=.9, start=.2)
    d = ImageDraw.Draw(im)
    big(d, (W / 2, 420), 'Mas vale a pena?', 150, YELLOW, at(t, D, .15), BLK)
    big(d, (W / 2, 600), 'Paulo: R$ 8 mil por mês com serviço', 64, WHITE, at(t, D, .55), BLK, w='ExtraBold')
    photo_credit(d, 'Foto: Towfiqu barbhuiya / Unsplash', BLK)
    brand(d, BLK)
    return im


ME = [('imposto: 6% de R$ 8.000', 480), ('contador (planos mais baratos)', 157), ('INSS: 11% do salário mínimo', 192)]


def me_rows(d, t, D, starts, total=None):
    for i, ((s, v), f) in enumerate(zip(ME, starts)):
        c = 1 if f is None else at(t, D, f)
        y = 270 + i * 140
        card(d, (160, y, 1760, y + 118), CREAM, c)
        text(d, (220, y + 59), s, font(50, 'ExtraBold'), INK, anchor='lm', a=c, bg=WHITE)
        text(d, (1700, y + 59), brl(v), font(64, 'DBlack'), RED, anchor='rm', a=c, bg=WHITE)
    if total is not None:
        c = at(t, D, total)
        card(d, (160, 720, 1760, 920), CREAM, c, fill=INK, outline=False)
        text(d, (220, 820), 'por mês, como ME', font(54, 'ExtraBold'), CREAM, anchor='lm', a=c, bg=INK)
        text(d, (1700, 820), brl(count(t, D * total, D * total + .9, 0, 829)), font(120, 'DBlack'), YELLOW, anchor='rm', a=c, bg=INK)


def s26(t, D):
    im, d = canvas(CREAM)
    title(d, 'Como microempresa (ME)', CREAM, ease(t, 0, .4))
    me_rows(d, t, D, [.15, .48, 9])
    source(d, CONTA + '; contador: Contajá', CREAM)
    brand(d, CREAM)
    return im


def s27(t, D):
    im, d = canvas(CREAM)
    title(d, 'Como microempresa (ME)', CREAM, 1)
    me_rows(d, t, D, [None, None, .08], total=.66)
    source(d, CONTA + '; contador: Contajá', CREAM)
    brand(d, CREAM)
    return im


def s28(t, D):
    im, d = canvas(DARK)
    title(d, 'Como MEI', DARK, ease(t, 0, .4), sub='uma guia só')
    c = at(t, D, .4)
    big(d, (W / 2, 480), 'R$ 92,15', 260, GREEN, c, DARK)
    big(d, (W / 2, 670), 'por mês, com salário mínimo de R$ 1.743', 50, CREAM, at(t, D, .5), DARK, w='ExtraBold')
    pill(d, 780, 'INSS já incluído', at(t, D, .8), DARK, col=GREEN, size=50)
    source(d, 'cálculo do canal: 5% do salário mínimo + R$ 5 de ISS; valor depende do decreto do salário mínimo')
    brand(d)
    return im


def s29(t, D):
    im, d = canvas(CREAM)
    title(d, 'A diferença', CREAM, ease(t, 0, .4))
    for i, (s, v, col, f) in enumerate([('ME', 829, RED, .02), ('MEI', 92, GREEN_D, .1)]):
        c = at(t, D, f, .6)
        y = 270 + i * 150
        text(d, (160, y + 55), s, font(60, 'DBlack'), INK, anchor='lm', a=c, bg=CREAM)
        hbar(d, 360, y, 1360 * v / 829, 110, col, c, CREAM)
        x = 390 if v > 500 else 360 + 1360 * v / 829 + 30
        text(d, (x, y + 55), brl(v), font(56, 'DBlack'), WHITE if v > 500 else INK, anchor='lm', a=c, bg=col if v > 500 else CREAM)
    text(d, (W / 2, 640), '− R$ 737 por mês', font(64, 'ExtraBold'), INK, anchor='mm', a=at(t, D, .2), bg=CREAM)
    big(d, (W / 2, 800), brl(round(count(t, D * .42, D * .42 + 1, 0, 8839))) + ' por ano', 150, GREEN_D, at(t, D, .42), CREAM)
    source(d, CONTA, CREAM)
    brand(d, CREAM)
    return im


def s30(t, D):
    im, d = canvas(DARK)
    title(d, 'A guia não sobe com o faturamento', DARK, ease(t, 0, .4))
    for k, (v, f) in enumerate([('fatura R$ 30 mil', .4), ('fatura R$ 110 mil', .52)]):
        c = at(t, D, f)
        x = 160 + k * 820
        card(d, (x, 280, x + 780, 640), DARK, c, fill=DARK2, outline=False)
        text(d, (x + 390, 370), v, font(52, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK2)
        text(d, (x + 390, 520), 'R$ 92,15', font(120, 'DBlack'), GREEN, anchor='mm', a=c, bg=DARK2)
    big(d, (W / 2, 640 - 180), '=', 100, YELLOW, at(t, D, .62), DARK)
    pill(d, 780, 'só muda com o salário mínimo', at(t, D, .78), DARK, size=54)
    source(d, 'guia de serviços; comércio paga R$ 88,15 e comércio + serviços R$ 93,15')
    brand(d)
    return im


# ------------------------------------------------------------ quando não vale
def s31(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 380), 'Todo mundo deve voltar?', 90, CREAM, ease(t, 0, .4), DARK)
    big(d, (W / 2, 560), 'NÃO', 220, RED, at(t, D, .42, .25), DARK)
    big(d, (W / 2, 780), '3 casos pra pensar duas vezes', 60, YELLOW, at(t, D, .6), DARK, w='ExtraBold')
    brand(d)
    return im


def s32(t, D):
    im, d = canvas(CREAM)
    title(d, '1. Você está crescendo rápido', CREAM, ease(t, 0, .4))
    x0, y0, w, h = 260, 880, 1400, 560
    Y = lambda v: y0 - h * v / 150
    a = ease(t, .1, .5)
    if a > 0:
        d.line((x0, y0, x0 + w, y0), fill=mix(CREAM, LINE, a), width=4)
        d.line((x0, Y(110), x0 + w * a, Y(110)), fill=YELLOW, width=8)
    text(d, (x0, Y(110) - 36), 'limite: R$ 110 mil', font(40, 'DBlack'), INK, anchor='lm', a=a, bg=CREAM)
    p = at(t, D, .25, 2.2)
    n = max(2, int(60 * p))
    pts = [(x0 + w * i / 60, Y(140 * (i / 60) ** 1.25)) for i in range(n + 1)]
    if p > 0:
        d.line(pts, fill=RED if 140 * (n / 60) ** 1.25 > 110 else GREEN_D, width=14, joint='curve')
    text(d, (x0 + w, Y(140) - 45), 'R$ 140 mil', font(54, 'DBlack'), RED, anchor='rm', a=at(t, D, .55), bg=CREAM)
    text(d, (x0, y0 + 40), 'jan/2027', font(36, 'Bold'), MUTED_L, anchor='lm', a=a, bg=CREAM)
    text(d, (x0 + w, y0 + 40), 'dez/2027', font(36, 'Bold'), MUTED_L, anchor='rm', a=a, bg=CREAM)
    brand(d, CREAM)
    return im


def s33(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 240), 'passou de 20% do limite', 60, MUTED, ease(t, 0, .4), DARK, w='Bold')
    big(d, (W / 2, 430), 'R$ 132 mil', 210, RED, at(t, D, .28), DARK)
    big(d, (W / 2, 650), 'imposto de ME desde janeiro', 76, CREAM, at(t, D, .5), DARK)
    c = at(t, D, .75)
    renata(d, 640, 810, 60, c, DARK)
    text(d, (740, 850), 'a história da Renata outra vez', font(50, 'ExtraBold'), YELLOW, anchor='lm', a=c, bg=DARK)
    brand(d)
    return im


def s34(t, D):
    im, d = canvas(CREAM)
    title(d, '2. A aposentadoria', CREAM, ease(t, 0, .4))
    c = at(t, D, .15)
    card(d, (160, 290, 900, 640), CREAM, c)
    text(d, (530, 370), 'MEI contribui com', font(46, 'Bold'), MUTED_L, anchor='mm', a=c, bg=WHITE)
    text(d, (530, 510), '5%', font(170, 'DBlack'), INK, anchor='mm', a=c, bg=WHITE)
    c = at(t, D, .42)
    if c > 0:
        arrow(d, (915, 465), (980, 465), INK, width=12, head=30, prog=c)
    card(d, (1020, 290, 1760, 640), CREAM, c)
    text(d, (1390, 370), 'benefício de', font(46, 'Bold'), MUTED_L, anchor='mm', a=c, bg=WHITE)
    text(d, (1390, 490), '1 salário', font(110, 'DBlack'), GREEN_D, anchor='mm', a=c, bg=WHITE)
    text(d, (1390, 580), 'mínimo', font(56, 'DBlack'), GREEN_D, anchor='mm', a=c, bg=WHITE)
    pill(d, 780, 'quer mais? precisa contribuir por fora', at(t, D, .7), CREAM, col=INK, fg=YELLOW, size=54)
    brand(d, CREAM)
    return im


def s35(t, D):
    im, d = canvas(DARK)
    title(d, '3. Você vende pra outras empresas', DARK, ease(t, 0, .4), sub='com a reforma tributária')
    for k, (h, s, col, f) in enumerate([('fornecedor no regime regular', 'gera mais crédito', GREEN, .4), ('fornecedor MEI', 'não pode escolher esse regime', RED, .7)]):
        c = at(t, D, f)
        y = 310 + k * 270
        card(d, (160, y, 1760, y + 230), DARK, c, fill=DARK2, outline=False)
        text(d, (230, y + 75), h, font(46, 'Bold'), MUTED, anchor='lm', a=c, bg=DARK2)
        text(d, (230, y + 155), s, font(68, 'DBlack'), col, anchor='lm', a=c, bg=DARK2)
    source(d, 'InvestNews, com base nas regras de IBS e CBS')
    brand(d)
    return im


def s36(t, D):
    im, d = canvas(CREAM)
    title(d, 'Quem é o seu cliente?', CREAM, ease(t, 0, .4))
    for k, (h, s, col, f) in enumerate([('pessoa comum', 'quase não muda nada', GREEN_D, .05), ('empresa', 'pergunte antes de decidir', AMBER, .52)]):
        c = at(t, D, f)
        x = 160 + k * 820
        card(d, (x, 300, x + 780, 760), CREAM, c)
        text(d, (x + 390, 440), h, font(76, 'DBlack'), INK, anchor='mm', a=c, bg=WHITE)
        text(d, (x + 390, 600), s, font(50, 'ExtraBold'), col, anchor='mm', a=c, bg=WHITE)
    brand(d, CREAM)
    return im


# ------------------------------------------------------------ passo a passo
STEPS = ['somar tudo o que faturou em 2026', 'ver a situação em Consulta Optantes', 'resolver pendências e a conta de 2026', 'fazer o pedido a partir de 4 de janeiro']


def steps(done, news, note=None):
    def s(t, D):
        im, d = canvas(DARK)
        title(d, 'O passo a passo', DARK, 1 if done else ease(t, 0, .4))
        for i, s_ in enumerate(STEPS):
            f = news.get(i)
            c = 1 if i < done else (at(t, D, f) if f is not None else 0)
            y = 240 + i * 150
            hot = f is not None
            card(d, (140, y, 1780, y + 128), DARK, c, fill=DARK2, outline=False)
            if c > 0:
                d.ellipse((180, y + 24, 260, y + 104), fill=mix(DARK2, YELLOW if hot else GREEN_D, c))
            text(d, (220, y + 64), str(i + 1), font(48, 'DBlack'), DARK if hot else CREAM, anchor='mm', a=c, bg=YELLOW if hot else GREEN_D)
            text(d, (310, y + 64), s_, font(52, 'ExtraBold'), CREAM if hot else MUTED, anchor='lm', a=c, bg=DARK2)
        if note:
            big(d, (W / 2, 930), note[0], 50, YELLOW, at(t, D, note[1]), DARK, w='ExtraBold')
        source(d, 'Portal do Simples Nacional (Receita Federal)')
        brand(d)
        return im
    return s


s37 = steps(0, {0: .38}, ('inclusive o Pix que ficou sem nota', .7))
s38 = steps(1, {1: .05, 2: .6})
s39 = steps(3, {3: .1}, ('não deixe pro dia 29', .45))


def s40(t, D):
    im, d = canvas(CREAM)
    rrect(d, (0, 0, W, 210), 0, fill=RED)
    big(d, (W / 2, 105), 'CUIDADO COM GOLPE', 100, WHITE, ease(t, 0, .3), RED)
    for i, (fn, col, s, f) in enumerate([(check, GREEN_D, 'pedido só no portal do governo', .2), (check, GREEN_D, 'é de graça', .38),
                                         (cross, RED, 'boleto ou Pix pra "liberar o limite"', .55)]):
        c = at(t, D, f)
        y = 360 + i * 150
        if c > 0:
            fn(d, (230, y), 44, mix(CREAM, col, c), width=14)
        text(d, (320, y), s, font(64, 'ExtraBold'), INK, anchor='lm', a=c, bg=CREAM)
    big(d, (W / 2, 880), 'É MENTIRA', 120, RED, at(t, D, .85, .25), CREAM)
    brand(d, RED)
    return im


# ------------------------------------------------------------ opinião
def s41(t, D):
    im, d = canvas(DARK)
    text(d, (140, 130), 'A opinião do canal', font(48, 'Bold'), MUTED, a=ease(t, 0, .4), bg=DARK)
    for i, (s, f) in enumerate([('trabalha sozinho', .2), ('atende pessoa comum', .32), ('vai faturar até uns R$ 100 mil', .45)]):
        c = at(t, D, f)
        y = 290 + i * 120
        if c > 0:
            check(d, (190, y), 36, mix(DARK, GREEN, c), width=12)
        text(d, (270, y), s, font(64, 'ExtraBold'), CREAM, anchor='lm', a=c, bg=DARK)
    c = at(t, D, .74)
    card(d, (140, 700, 1780, 900), DARK, c, fill=GREEN, outline=False)
    text(d, (W / 2, 800), 'voltar pro MEI vale muito a pena', font(80, 'DBlack'), DARK, anchor='mm', a=c, bg=GREEN)
    brand(d)
    return im


def s42(t, D):
    im, d = canvas(CREAM)
    title(d, 'R$ 100 mil é o alarme', CREAM, at(t, D, .24), sub='R$ 110 mil não é meta')
    x0, w = 160, 1600
    p = at(t, D, .05, 2.5)
    if p > 0:
        rrect(d, (x0, 440, x0 + w, 600), 30, fill=(224, 218, 202))
        rrect(d, (x0, 440, x0 + max(60, w * .909 * p), 600), 30, fill=GREEN_D if p < .98 else AMBER)
    xa = x0 + w * .909
    c = at(t, D, .24)
    if c > 0:
        d.line((xa, 400, xa, 640), fill=mix(CREAM, RED, c), width=10)
    text(d, (xa, 360), '100 mil', font(54, 'DBlack'), RED, anchor='mm', a=c, bg=CREAM)
    text(d, (x0 + w, 680), '110 mil', font(44, 'DBlack'), INK, anchor='rm', a=ease(t, .1, .5), bg=CREAM)
    for k, (s, f) in enumerate([('recusar trabalho', .6), ('esconder venda', .72)]):
        c = at(t, D, f)
        chip(d, (560 + k * 800, 780), s, font(54, 'DBlack'), WHITE, RED, c, CREAM, anchor='m') if c > 0 else None
    text(d, (W / 2, 950), 'as duas saem caras', font(46, 'ExtraBold'), INK, anchor='mm', a=at(t, D, .86), bg=CREAM)
    brand(d, CREAM)
    return im


def s43(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 240), 'os R$ 8.800 de diferença', 80, CREAM, ease(t, 0, .4), DARK)
    for k, (h, s, col, f) in enumerate([('somem nas contas', 'só trocou de guia', RED, .3), ('viram reserva', '1 ano de respiro', GREEN, .64)]):
        c = at(t, D, f)
        x = 160 + k * 820
        card(d, (x, 400, x + 780, 800), DARK, c, fill=DARK2, outline=False)
        text(d, (x + 390, 510), h, font(54, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK2)
        text(d, (x + 390, 660), s, font(74, 'DBlack'), col, anchor='mm', a=c, bg=DARK2)
    brand(d)
    return im


def s44(t, D):
    im, d = canvas(DARK)
    for k, (fn, n) in enumerate([(paulo, 'PAULO'), (renata, 'RENATA'), (marcos, 'MARCOS')]):
        c = ease(t, .3 + k * .35, .7 + k * .35)
        x = 230 + k * 300
        fn(d, x, 330, 80, c, DARK)
        tag(d, x, 530, n, NAVY, c, DARK, anchor='m')
    text(d, (530, 720), 'Qual deles é você?', font(66, 'DBlack'), YELLOW, anchor='mm', a=ease(t, .2, .6), bg=DARK)
    text(d, (530, 810), 'conta nos comentários', font(42, 'Medium'), MUTED, anchor='mm', a=ease(t, .6, 1), bg=DARK)
    draw_ring(d, (1450, 330), 70, bg=DARK)
    text(d, (1450, 470), 'Brasil em Parcelas', font(64, 'DBlack'), CREAM, anchor='mm', a=at(t, D, .1), bg=DARK)
    c = at(t, D, .72)
    if c > 0:
        rrect(d, (1250, 540, 1650, 630), 45, fill=mix(DARK, RED, c))
    text(d, (1450, 585), 'INSCREVA-SE', font(44, 'DBlack'), CREAM, anchor='mm', a=c, bg=RED)
    text(d, (1450, 720), 'mande pra quem saiu do MEI', font(42, 'ExtraBold'), CREAM, anchor='mm', a=at(t, D, .38), bg=DARK)
    text(d, (1450, 780), 'prazo: 29 de janeiro', font(42, 'ExtraBold'), YELLOW, anchor='mm', a=at(t, D, .5), bg=DARK)
    return im


SCENES = [globals()[f's{i:02d}'] for i in range(45)]
