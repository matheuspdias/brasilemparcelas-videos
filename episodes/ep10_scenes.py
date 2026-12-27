"""Ep10 — BYD Dolphin Mini ou HB20: 5 anos de custo. Uma cena por fala."""
import json, sys
from engine.base import *
from episodes.ep02_scenes import chip
from episodes.ep03_scenes import card, title, brl, WHITE
from episodes.ep06_scenes import shade, count, lower, big, hbar, BLK
from episodes.ep07_scenes import at, pill
sys.path.insert(0, 'episodes/ep10')
import conta as C

I = 'media/ep10/img/'
DM, DM2, DM3 = 'media/ep01/img/dolphin_mini_1.jpg', 'media/ep01/img/dolphin_mini_3.jpg', 'media/ep01/img/dolphin_mini_0.jpg'
HB, HB2, HB3 = I + 'hb20_2.jpg', I + 'hb20_3.jpg', I + 'hb20_1.jpg'
FALAS = json.load(open('episodes/ep10/falas.json'))
NAVY = (38, 58, 104)
PREM = 'cálculo do canal: 5 anos, 1.000 km/mês, São Paulo; Inmetro, Aneel, ANP e Creditas (out. e nov./2026)'
_cr = {}
CANAL = {'media/ep10/img/kwid_1.jpg': 'Autos de Primera'}
for _e in ('ep01', 'ep10', 'ep08', 'ep06'):
    for _k, _v in json.load(open(f'media/{_e}/img/credits.json')).items():
        _cr[f'media/{_e}/img/{_k}'] = _v
_W = {}


def cred(*ps):
    parts = [f"{CANAL.get(p) or _cr[p]['autor'].split(' (')[0]} ({_cr[p]['licenca']})" for p in ps]
    return 'Fotos: ' + '; '.join(dict.fromkeys(parts)) + ' · Wikimedia Commons'


def F(i, s, lead=.15):
    if i not in _W:
        dur = next(float(r.split('\t')[3]) for r in open('episodes/ep10/tts.tsv') if r.split('\t')[0] == str(i))
        _W[i] = json.load(open(f'media/ep10/audio/{i:03d}.words.json')), dur + .35
    w, D = _W[i]
    n = len(FALAS[i][:FALAS[i].index(s)].split())
    return max(0, (w[n][1] - lead) / D)


def foto(i, path, linhas, size=78, y=None, src=None, zoom=1.0, start=.35):
    """Foto cheia + frases no rodapé, cada uma no momento em que é dita. linhas: [(texto, trecho, cor)]"""
    y = y or H - 170 - (len(linhas) - 1) * (size + 18)
    def f(t, D):
        im, d = canvas(BLK)
        photo(im, path, (0, 0, W, H), radius=0, zoom=zoom + .07 * t / D)
        shade(im, .08, .95, start)
        d = ImageDraw.Draw(im)
        lower(d, [(s, c) for s, _, c in linhas], t, D, starts=[0 if k is None else D * F(i, k) for _, k, _ in linhas], size=size, y=y)
        if path in _cr:
            photo_credit(d, cred(path))
        if src:
            source(d, src)
        brand(d, BLK)
        return im
    return f


def duo(im, d, t, D, rows, a1=1, a2=1, win=None, bg=DARK):
    for k, (p, n, a) in enumerate([(DM, 'Dolphin Mini', a1), (HB, 'HB20', a2)]):
        x = 140 + k * 840
        photo(im, p, (x, 110, x + 800, 520), zoom=1.03 + .04 * t / D, a=a, bg=bg)
        if a > 0:
            chip(d, (x + 24, 440), n, font(38, 'DBlack'), DARK if k == 0 else WHITE, YELLOW if k == 0 else NAVY, a, bg, pad=(24, 12))
    for j, (lab, l, r, al, ar, cl, cr) in enumerate(rows):
        y = 590 + j * 125
        for k, (v, a, c) in enumerate([(l, al, cl), (r, ar, cr)]):
            x = 140 + k * 840
            text(d, (x + 10, y + 12), lab, font(36, 'Bold'), MUTED, anchor='lm', a=a, bg=bg)
            text(d, (x + 790, y + 12), v, font(70, 'DBlack'), c, anchor='rm', a=a, bg=bg)


CD = cred(DM, HB)

# ---------- placar: quanto o Dolphin Mini gasta a mais (+) ou a menos (−) que o HB20 em 5 anos
IT = [('combustível', -20624), ('seguro', 4351), ('IPVA', 3930), ('revisão', -144), ('perda de valor', 7997)]


def placar(d, n, a_new, y0=250, bg=CREAM):
    """n itens já mostrados; o último entra com a_new."""
    cx, sc = 1130, 640 / 21000
    for k in range(n):
        s, v = IT[k]
        a = a_new if k == n - 1 else 1
        y = y0 + k * 105
        text(d, (140, y + 40), s, font(48, 'DBlack'), INK, anchor='lm', a=a, bg=bg)
        w = max(abs(v) * sc * a, 6)
        col = GREEN_D if v < 0 else RED
        if a > 0:
            d.rounded_rectangle((cx - w, y, cx, y + 80) if v < 0 else (cx, y, cx + w, y + 80), 10, fill=mix(bg, col, min(1, a * 2)))
        if abs(v) < 500:
            text(d, (cx + 24, y + 40), 'empate', font(46, 'DBlack'), MUTED_L, anchor='lm', a=a, bg=bg)
        elif v < 0:
            text(d, (cx - w + 24, y + 40), '− ' + brl(abs(v)), font(50, 'DBlack'), WHITE, anchor='lm', a=a, bg=col)
        else:
            text(d, (cx + w + 24, y + 40), '+ ' + brl(v), font(50, 'DBlack'), RED, anchor='lm', a=a, bg=bg)
    d.line((cx, y0 - 20, cx, y0 + 5 * 105), fill=MUTED_L, width=4)


def pl(i, n, trecho, tit, extra=None):
    def f(t, D):
        im, d = canvas(CREAM)
        title(d, tit, CREAM, ease(t, 0, .3), sub='Dolphin Mini comparado ao HB20, em 5 anos')
        placar(d, n, at(t, D, F(i, trecho), .6))
        if extra:
            pill(d, 850, extra[0], at(t, D, F(i, extra[1])), CREAM, size=50)
        source(d, PREM, CREAM)
        brand(d, CREAM)
        return im
    return f


# ---------- gráfico do empate
def grafico(d, t, D, a1, a2, bg=DARK, lab1=1, only2=False):
    x0, x1, ym, sc = 200, 1780, 560, 330 / 26000
    X = lambda km: x0 + (km - 400) / 1700 * (x1 - x0)
    d.line((x0, ym, x1, ym), fill=MUTED, width=4)
    for km in (500, 1000, 1500, 2000):
        text(d, (X(km), ym + 34), f'{km:,}'.replace(',', '.'), font(30, 'Bold'), MUTED, anchor='mm', bg=bg)
    text(d, (x1, ym + 76), 'km por mês', font(30, 'Bold'), MUTED, anchor='rm', bg=bg)
    text(d, (x0, 215), 'elétrico ganha', font(40, 'DBlack'), YELLOW, anchor='lm', bg=bg)
    text(d, (x0, 890), 'HB20 ganha', font(40, 'DBlack'), (130, 170, 255), anchor='lm', bg=bg)
    def curva(fn, col, a, w):
        pts = [(X(km), ym - fn(km) * sc) for km in range(400, 2101, 25)]
        n = max(2, int(len(pts) * a))
        if a > 0:
            d.line(pts[:n], fill=col, width=w, joint='curve')
    s = lambda km: C.total('hb', km)['tot'] - C.total('dm', km)['tot']
    curva(s, mix(bg, YELLOW, .4) if a2 > 0 else YELLOW, a1, 10)
    curva(lambda km: -C.inv(km), YELLOW, a2, 12)
    for km, a, col in ((780, a1 if a2 <= 0 else a1 * (1 - .55 * a2), YELLOW), (1230, a2, GREEN)):
        b = max(0, (a - .4) / .6)
        if b > 0:
            c = mix(bg, col, b)
            d.ellipse((X(km) - 20, ym - 20, X(km) + 20, ym + 20), fill=c)
            chip(d, (X(km), ym - 150 if km < 1000 else ym + 110), f'{km:,} km'.replace(',', '.'), font(60, 'DBlack'), DARK, col, b, bg, anchor='m', pad=(28, 14))


# ================================================================ cenas
def s00(t, D):
    im, d = canvas(DARK)
    duo(im, d, t, D, [('na loja', 'R$ 118.990', 'R$ 96.140', 1, 1, RED, GREEN)])
    big(d, (W / 2, 750), 'em 5 anos, quem sai mais barato?', 76, CREAM, at(t, D, F(0, 'em cinco')), DARK)
    big(d, (W / 2, 870), 'depende de quantos km você roda', 76, YELLOW, at(t, D, F(0, 'Depende')), DARK)
    photo_credit(d, CD)
    return im


def s01(t, D):
    im, d = canvas(DARK)
    title(d, 'A resposta curta', DARK, 1)
    for k, (v, s, col, p, f) in enumerate([('menos de 780 km/mês', 'HB20 ganha', (130, 170, 255), HB, F(1, 'abaixo')), ('mais de 780 km/mês', 'elétrico ganha', YELLOW, DM, F(1, 'Acima'))]):
        a = at(t, D, f)
        x = 140 + k * 840
        photo(im, p, (x, 230, x + 800, 560), a=a, zoom=1.04)
        text(d, (x + 400, 625), v, font(62, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
        text(d, (x + 400, 705), s, font(62, 'DBlack'), col, anchor='mm', a=a, bg=DARK)
    pill(d, 810, 'com a pegadinha: mais de 1.200 km', at(t, D, F(1, 'E, com')), DARK, col=GREEN, size=56)
    photo_credit(d, CD)
    return im


def s02(t, D):
    im, d = canvas(DARK)
    title(d, 'Neste vídeo', DARK, 1)
    for k, (s, tr) in enumerate([('A pegadinha que muda o resultado', None), ('3 situações em que eu não compraria o elétrico', 'as três')]):
        a = ease(t, 0, .3) if tr is None else at(t, D, F(2, tr))
        y = 330 + k * 230
        chip(d, (140, y), str(k + 1), font(70, 'DBlack'), DARK, YELLOW, a, DARK, pad=(38, 20))
        text(d, (320, y + 55), s, font(64, 'DBlack'), CREAM, anchor='lm', a=a, bg=DARK)
    brand(d)
    return im


def imposto(i, k14, k35, extra=None):
    def f(t, D):
        im, d = canvas(DARK)
        title(d, 'Imposto sobre o kit importado', DARK, ease(t, 0, .3), sub='carro elétrico montado no Brasil com peças de fora (CKD)')
        for k, (v, s, col, tr) in enumerate([('14%', 'até 31/12/2026', CREAM, k14), ('35%', 'desde 1º/1/2027', RED, k35)]):
            a = at(t, D, F(i, tr))
            x = 500 + k * 920
            text(d, (x, 500), v, font(280, 'DBlack'), col, anchor='mm', a=a, bg=DARK)
            text(d, (x, 700), s, font(52, 'ExtraBold'), MUTED, anchor='mm', a=a, bg=DARK)
        arrow(d, (870, 500), (1000, 500), YELLOW, width=14, head=40, prog=at(t, D, F(i, k35)))
        if extra:
            pill(d, 820, extra[0], at(t, D, F(i, extra[1])), DARK, size=52)
        source(d, 'cronograma do Gecex, noticiado em nov. e dez./2026')
        brand(d)
        return im
    return f


def s04(t, D):
    im, d = canvas(DARK)
    duo(im, d, t, D, [('versão', 'GL', 'Comfort 1.0', at(t, D, F(4, 'O Dolphin')), at(t, D, F(4, 'O HB20')), CREAM, CREAM),
                      ('tabela', 'R$ 118.990', 'R$ 96.140', at(t, D, F(4, '118')), at(t, D, F(4, '96')), YELLOW, GREEN)])
    pill(d, 840, 'diferença: R$ 22.850', at(t, D, F(4, 'A diferença')), DARK, size=64)
    photo_credit(d, CD); source(d, 'Webmotors e A Tarde, nov. e dez./2026')
    return im


def s05(t, D):
    im, d = canvas(DARK)
    duo(im, d, t, D, [('dezembro', 'R$ 109.990', 'R$ 89.790', at(t, D, F(5, 'O elétrico')), at(t, D, F(5, 'e o HB20')), YELLOW, GREEN)])
    big(d, (W / 2, 760), 'diferença: R$ 20.200', 90, CREAM, at(t, D, F(5, 'A diferença')), DARK)
    big(d, (W / 2, 880), 'vou usar o preço de tabela', 56, YELLOW, at(t, D, F(5, 'Então')), DARK, w='ExtraBold')
    photo_credit(d, CD); source(d, 'Webmotors e O Petróleo, dez./2026 (HB20 Limited 1.0 manual)')
    return im


def s06(t, D):
    im, d = canvas(CREAM)
    title(d, 'O que entra na conta de 5 anos', CREAM, ease(t, 0, .3))
    for k, (s, tr) in enumerate([('energia ou gasolina', 'energia'), ('seguro', 'seguro'), ('IPVA', 'IPVA'), ('revisão', 'revisão'), ('perda de valor', 'e o quanto')]):
        a = at(t, D, F(6, tr))
        x, y = 140 + (k % 2) * 840, 250 + (k // 2) * 170
        card(d, (x, y, x + 800, y + 140), CREAM, a)
        if a > .6:
            check(d, (x + 80, y + 70), 50, GREEN_D, 12)
        text(d, (x + 150, y + 70), s, font(58, 'DBlack'), INK, anchor='lm', a=a, bg=WHITE)
    pill(d, 800, '1.000 km por mês, em São Paulo', at(t, D, F(6, 'Rodando')), CREAM, size=54)
    brand(d, CREAM)
    return im


def s07(t, D):
    im, d = canvas(DARK)
    for k, (p, n, v, col, tr) in enumerate([(I + 'posto_1.jpg', 'HB20, gasolina', 'R$ 471', RED, '471'), (DM2, 'Dolphin Mini, em casa', 'R$ 127', GREEN, '127')]):
        a = at(t, D, 0 if k == 0 else F(7, 'No elétrico'))
        x = 140 + k * 840
        photo(im, p, (x, 200, x + 800, 600), zoom=1.03 + .04 * t / D, a=a)
        text(d, (x + 10, 660), n, font(46, 'Bold'), MUTED, anchor='lm', a=a, bg=DARK)
        text(d, (x + 10, 790), v, font(190, 'DBlack'), col, anchor='lm', a=at(t, D, F(7, tr)), bg=DARK)
    title(d, 'Rodar 1.000 km', DARK, 1)
    photo_credit(d, cred(I + 'posto_1.jpg', DM2))
    source(d, 'Inmetro; gasolina R$ 6,59/l; energia R$ 0,839/kWh')
    return im


def s08(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 330), '− R$ 344 por mês', 170, GREEN, ease(t, 0, .3), DARK)
    v = count(t, D * F(8, 'Em cinco'), D * F(8, 'Em cinco') + 1.2, 0, 20624)
    a = at(t, D, F(8, 'Em cinco'))
    big(d, (W / 2, 600), '− ' + brl(v), 220, YELLOW, a, DARK)
    big(d, (W / 2, 780), 'de combustível em 5 anos', 60, CREAM, a, DARK, w='ExtraBold')
    source(d, PREM); brand(d)
    return im


def s11(t, D):
    im, d = canvas(DARK)
    title(d, 'Seguro do Dolphin Mini, por ano', DARK, 1)
    for k, (m, v, col, tr) in enumerate([('março', 'R$ 3.891', RED, 'quase'), ('novembro', 'R$ 2.095', GREEN, None)]):
        a = ease(t, 0, .3) if tr is None else at(t, D, F(11, tr))
        x = 520 + (1 - k if False else k) * 880
        text(d, (x, 330), m, font(56, 'ExtraBold'), MUTED, anchor='mm', a=a, bg=DARK)
        text(d, (x, 480), v, font(170, 'DBlack'), col, anchor='mm', a=a, bg=DARK)
    pill(d, 720, 'faça a cotação no seu nome', at(t, D, F(11, 'faz a')), DARK, size=64)
    source(d, 'Creditas Seguros, média para homens casados, 11 capitais'); brand(d)
    return im


def s10(t, D):
    im, d = canvas(DARK)
    duo(im, d, t, D, [('seguro por ano', 'R$ 2.294', 'R$ 1.423', at(t, D, F(10, 'A do')), at(t, D, F(10, 'a cotação')), RED, GREEN)])
    photo_credit(d, CD); source(d, 'Creditas Seguros, nov./2026; média entre homem e mulher')
    return im


def s14(t, D):
    im, d = canvas(CREAM)
    title(d, 'IPVA do elétrico em 2027', CREAM, 1)
    for k, (s, v, col, tr) in enumerate([('São Paulo', '4%', RED, None), ('Rio Grande do Sul', 'isento', GREEN_D, 'No Rio'), ('Bahia, até R$ 300 mil', 'isento', GREEN_D, 'Na Bahia')]):
        a = ease(t, 0, .3) if tr is None else at(t, D, F(14, tr))
        y = 250 + k * 180
        card(d, (140, y, 1780, y + 150), CREAM, a)
        text(d, (200, y + 75), s, font(60, 'DBlack'), INK, anchor='lm', a=a, bg=WHITE)
        text(d, (1720, y + 75), v, font(80, 'DBlack'), col, anchor='rm', a=a, bg=WHITE)
    source(d, 'eletricos.app e OLX, regras estaduais para 2027', CREAM); brand(d, CREAM)
    return im


def s17(t, D):
    im, d = canvas(DARK)
    photo(im, DM2, (1040, 200, 1780, 720), zoom=1.03 + .04 * t / D)
    title(d, 'Dolphin Mini 2024 na Fipe', DARK, 1)
    for k, (s, v, col, tr) in enumerate([('lançamento', 'R$ 115.800', CREAM, 'por 115'), ('julho de 2026', 'R$ 98 mil', YELLOW, 'a Fipe')]):
        a = at(t, D, F(17, tr))
        text(d, (140, 280 + k * 200), s, font(44, 'Bold'), MUTED, anchor='lm', a=a, bg=DARK)
        text(d, (140, 370 + k * 200), v, font(110, 'DBlack'), col, anchor='lm', a=a, bg=DARK)
    text(d, (140, 780), 'Dolphin Mini: − 15%', font(76, 'DBlack'), YELLOW, anchor='lm', a=at(t, D, F(17, 'Caiu 15')), bg=DARK)
    text(d, (1040, 780), 'HB20: − 16%', font(76, 'DBlack'), (130, 170, 255), anchor='lm', a=at(t, D, F(17, 'O HB20')), bg=DARK)
    photo_credit(d, cred(DM2)); source(d, 'Gazeta do Povo, com a tabela Fipe de julho/2026')
    return im


def s20(t, D):
    im, d = canvas(CREAM)
    title(d, 'O total em 5 anos', CREAM, 1, sub='1.000 km por mês')
    for i, (s, v, lab, col, tr) in enumerate([('HB20', 89545, 'R$ 89.500', NAVY, 'O HB20'), ('Dolphin Mini', 85056, 'R$ 85 mil', GREEN_D, 'O Dolphin')]):
        a = at(t, D, F(20, tr), .7)
        y = 280 + i * 190
        text(d, (140, y + 70), s, font(52, 'DBlack'), INK, anchor='lm', a=a, bg=CREAM)
        hbar(d, 560, y, 1220 * v / 89545, 140, col, a, CREAM)
        text(d, (600, y + 70), lab, font(72, 'DBlack'), WHITE, anchor='lm', a=a, bg=col)
    big(d, (W / 2, 790), 'elétrico ganha por R$ 4.500', 100, GREEN_D, at(t, D, F(20, 'O elétrico')), CREAM)
    source(d, PREM, CREAM); brand(d, CREAM)
    return im


def s21(t, D):
    im, d = canvas(DARK)
    title(d, 'Quem ganha em cada quilometragem', DARK, 1)
    grafico(d, t, D, ease(t, .2, D * F(21, 'O empate') + .6), 0)
    source(d, PREM); brand(d)
    return im


def s23(t, D):
    im, d = canvas(DARK)
    photo(im, HB2, (140, 200, 960, 760), zoom=1.03 + .04 * t / D)
    text(d, (1040, 320), 'quem escolheu o HB20', font(52, 'ExtraBold'), MUTED, anchor='lm', a=1, bg=DARK)
    text(d, (1040, 430), 'R$ 22.850', font(150, 'DBlack'), GREEN, anchor='lm', a=at(t, D, F(23, '22')), bg=DARK)
    text(d, (1040, 550), 'na mão', font(76, 'DBlack'), CREAM, anchor='lm', a=at(t, D, F(23, 'na mão')), bg=DARK)
    if (a := at(t, D, F(23, 'Ele pode'))) > 0:
        chip(d, (1040, 650), 'rendendo', font(64, 'DBlack'), DARK, YELLOW, a, DARK, pad=(34, 18))
    photo_credit(d, cred(HB2)); brand(d)
    return im


def s24(t, D):
    im, d = canvas(CREAM)
    title(d, 'A regra da conta', CREAM, 1)
    for k, (s, v, col, tr) in enumerate([('começa com', 'R$ 22.850', INK, None), ('rende, já sem o IR', '+ 10% ao ano', GREEN_D, 'renda 10'), ('paga o gasto extra do HB20', 'todo mês', RED, 'saia dali')]):
        a = ease(t, 0, .3) if tr is None else at(t, D, F(24, tr))
        y = 270 + k * 190
        card(d, (140, y, 1780, y + 160), CREAM, a)
        text(d, (200, y + 80), s, font(54, 'DBlack'), INK, anchor='lm', a=a, bg=WHITE)
        text(d, (1720, y + 80), v, font(76, 'DBlack'), col, anchor='rm', a=a, bg=WHITE)
    source(d, 'suposição do canal; a Selic estava em 13,75% ao ano em dezembro de 2026', CREAM); brand(d, CREAM)
    return im


def s25(t, D):
    im, d = canvas(DARK)
    photo(im, HB, (140, 180, 1000, 780), zoom=1.03 + .05 * t / D)
    text(d, (1080, 290), 'HB20 termina com', font(56, 'ExtraBold'), MUTED, anchor='lm', a=at(t, D, F(25, 'quem')), bg=DARK)
    text(d, (1080, 430), '+ R$ 6 mil', font(150, 'DBlack'), GREEN, anchor='lm', a=at(t, D, F(25, 'com 6')), bg=DARK)
    if (a := at(t, D, F(25, 'O resultado'))) > 0:
        chip(d, (1080, 600), 'o resultado virou', font(70, 'DBlack'), WHITE, RED, a, DARK, pad=(36, 20))
    photo_credit(d, cred(HB)); source(d, PREM)
    return im


def s26(t, D):
    im, d = canvas(DARK)
    title(d, 'Com o dinheiro rendendo', DARK, 1)
    grafico(d, t, D, 1, ease(t, .1, D * F(26, 'pra 1.230') + .5) if t > .1 else 0)
    source(d, PREM + '; 10% a.a. líquido'); brand(d)
    return im


def s27(t, D):
    im, d = canvas(CREAM)
    title(d, 'Financiando só a diferença', CREAM, 1)
    for k, (s, v, tr) in enumerate([('valor', 'R$ 22.850', 'Esses'), ('prazo', '60 vezes', 'em 60'), ('juros', '1,97% ao mês', 'com a taxa')]):
        a = at(t, D, F(27, tr))
        text(d, (300, 300 + k * 105), s, font(52, 'ExtraBold'), MUTED_L, anchor='lm', a=a, bg=CREAM)
        text(d, (1620, 300 + k * 105), v, font(66, 'DBlack'), INK, anchor='rm', a=a, bg=CREAM)
    a = at(t, D, F(27, 'dão uns'))
    card(d, (300, 640, 1620, 870), CREAM, a, fill=INK, outline=False)
    text(d, (360, 755), 'parcela a mais', font(56, 'ExtraBold'), CREAM, anchor='lm', a=a, bg=INK)
    text(d, (1560, 755), 'R$ 653', font(140, 'DBlack'), YELLOW, anchor='rm', a=a, bg=INK)
    source(d, 'taxa média de veículos para pessoa física, Banco Central, out./2026; sem IOF e seguros', CREAM); brand(d, CREAM)
    return im


def s28(t, D):
    im, d = canvas(CREAM)
    title(d, 'Por mês', CREAM, 1)
    for i, (s, v, lab, col, a) in enumerate([('parcela a mais', 653, 'R$ 653', RED, 1), ('economia no posto', 344, 'R$ 344', GREEN_D, at(t, D, F(28, 'é de'), .7))]):
        y = 280 + i * 190
        text(d, (140, y + 70), s, font(50, 'DBlack'), INK, anchor='lm', a=a, bg=CREAM)
        hbar(d, 660, y, 1120 * v / 653, 140, col, a, CREAM)
        text(d, (700, y + 70), lab, font(76, 'DBlack'), WHITE, anchor='lm', a=a, bg=col)
    big(d, (W / 2, 800), 'economiza no posto, entrega pro banco', 76, INK, at(t, D, F(28, 'você economiza')), CREAM)
    brand(d, CREAM)
    return im


def s30(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 220), 'o carro sobe 21%?', 100, CREAM, 1, DARK)
    big(d, (W / 2, 450), 'NÃO', 260, RED, at(t, D, F(30, 'Não')), DARK)
    big(d, (W / 2, 680), 'o imposto é sobre o kit, não sobre o preço da loja', 60, YELLOW, at(t, D, F(30, 'O imposto')), DARK)
    big(d, (W / 2, 800), 'nenhum aumento da BYD anunciado até o fim de dezembro', 52, CREAM, at(t, D, F(30, 'eu não')), DARK, w='ExtraBold')
    source(d, 'BR Elétricos e Gazeta Brasil, nov. e dez./2026'); brand(d)
    return im


def s34(t, D):
    im, d = canvas(DARK)
    photo(im, I + 'rua_1.jpg', (1040, 220, 1780, 780), zoom=1.03 + .05 * t / D)
    title(d, '1.000 km no carregador rápido', DARK, 1)
    text(d, (140, 340), 'em casa', font(48, 'Bold'), MUTED, anchor='lm', a=at(t, D, F(34, 'de 127')), bg=DARK)
    text(d, (140, 430), 'R$ 127', font(120, 'DBlack'), GREEN, anchor='lm', a=at(t, D, F(34, 'de 127')), bg=DARK)
    text(d, (140, 570), 'na rua, a R$ 2 o kWh', font(48, 'Bold'), MUTED, anchor='lm', a=at(t, D, F(34, 'pra 270')), bg=DARK)
    text(d, (140, 680), 'R$ 270', font(160, 'DBlack'), RED, anchor='lm', a=at(t, D, F(34, 'pra 270')), bg=DARK)
    pill(d, 840, 'empate: mais de 2.000 km por mês', at(t, D, F(34, 'o empate')), DARK, size=52)
    photo_credit(d, cred(I + 'rua_1.jpg'))
    return im


def s39(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 260), 'km rodados no último ano', 90, CREAM, at(t, D, F(39, 'quantos')), DARK)
    a = at(t, D, F(39, 'Divide'))
    big(d, (W / 2, 500), '÷ 12', 260, YELLOW, a, DARK)
    big(d, (W / 2, 740), '= os seus km por mês', 80, GREEN, a, DARK)
    brand(d)
    return im


def s40(t, D):
    im, d = canvas(CREAM)
    title(d, 'Qual escolher', CREAM, 1)
    for k, (s, v, col, tr) in enumerate([('menos de 800 km/mês', 'flex econômico', NAVY, 'Menos'), ('de 800 a 1.200', 'quase empate', (190, 130, 20), 'De 800'), ('mais de 1.200', 'elétrico', GREEN_D, 'Acima')]):
        a = at(t, D, F(40, tr))
        y = 230 + k * 180
        card(d, (140, y, 1780, y + 150), CREAM, a, fill=col, outline=False)
        text(d, (200, y + 75), s, font(62, 'DBlack'), WHITE, anchor='lm', a=a, bg=col)
        text(d, (1720, y + 75), v, font(68, 'DBlack'), WHITE, anchor='rm', a=a, bg=col)
    pill(d, 800, 'com tomada em casa e sem financiar a diferença', at(t, D, F(40, 'com tomada')), CREAM, size=50)
    brand(d, CREAM)
    return im


def s41(t, D):
    im, d = canvas(DARK)
    duo(im, d, t, D, [], at(t, D, F(41, 'Se eu')) if t else 0, at(t, D, F(41, 'Se usasse')))
    for k, (a_, b_, col, tr) in enumerate([('50 km por dia', 'e garagem', YELLOW, 'Se eu'), ('só fim de semana', 'e R$ 22 mil rendendo', GREEN, 'Se usasse')]):
        a = at(t, D, F(41, tr))
        x = 540 + k * 840
        big(d, (x, 610), a_, 72, col, a, DARK)
        big(d, (x, 700), b_, 58, CREAM, a, DARK)
    if t < D * F(41, 'Se eu'):
        big(d, (W / 2, 300), 'A opinião do canal', 110, YELLOW, 1 - at(t, D, F(41, 'Se eu') - .02), DARK)
    pill(d, 830, 'é um carro pra quem roda', at(t, D, F(41, 'é um')), DARK, size=54)
    photo_credit(d, CD)
    return im


def s43(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 180), 'Quantos km você roda por mês?', 96, YELLOW, 1, DARK)
    big(d, (W / 2, 290), 'conta nos comentários', 54, CREAM, ease(t, .3, .7), DARK, w='ExtraBold')
    a = at(t, D, F(43, 'E, se'))
    rrect(d, (560, 390, 1360, 840), 28, outline=mix(DARK, YELLOW, a), width=6)
    text(d, (W / 2, 615), 'zero ou usado?', font(64, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    big(d, (W / 2, 930), 'inscreva-se no Brasil em Parcelas', 54, GREEN, at(t, D, F(43, 'Se inscreve')), DARK)
    return im


Y, WH = YELLOW, WHITE
s09 = foto(9, I + 'posto_1.jpg', [('A diferença quase paga?', None, Y), ('É aqui que muita comparação para', 'E é aqui', WH)])
s12 = pl(12, 2, 'o seguro', 'Entra o seguro')
s13 = pl(13, 3, 'dá quase', 'Entra o IPVA')
s15 = pl(15, 4, 'cerca', 'Entra a revisão')
s16 = foto(16, DM3, [('E a revenda?', None, Y), ('O elétrico perde metade do valor?', 'Será', WH)], size=88)
s18 = foto(18, I + 'kwid_1.jpg', [('Kwid elétrico 2023', None, WH), ('menos da metade do preço em 3 anos', 'ficou', Y)], size=80, src='Guia Carros, tabela Fipe de out./2023 a out./2026')
s19 = pl(19, 5, '8 mil', 'Entra a perda de valor', ('35% em 5 anos pros dois: é uma suposição', '35%'))
s22 = foto(22, HB2, [('Parece resolvido', None, WH), ('Falta a pegadinha', 'Mas', Y)], size=110)
s31 = foto(31, I + 'byd_1.jpg', [('Pode subir, ou só ter menos promoção', 'Pode subir', WH), ('Pergunte: esse carro já estava no estoque?', 'Então', Y)], size=72)
s32 = foto(32, I + 'painel_1.jpg', [('Mesmo se subir R$ 5 mil:', None, WH), ('quantos quilômetros você roda?', 'quantos', Y)], size=88)
s33 = foto(33, I + 'tomada_4.jpg', [('Eu não compraria se…', None, WH), ('1. não tenho tomada na garagem', 'você não', Y)], size=88)
s35 = foto(35, I + 'predio_4.jpg', [('Mora em prédio?', None, WH), ('Primeiro o síndico, depois o vendedor', 'Fala', Y)], size=84)
s36 = foto(36, DM2, [('2. é o único carro e eu viajo muito', None, Y), ('224 km por carga, pelo Inmetro (versão GL)', 'Essa', WH)], size=78)
s37 = foto(37, HB3, [('3. eu troco de carro a cada 2 anos', None, Y), ('a economia vem aos poucos', 'A economia', WH), ('o preço maior, no primeiro dia', 'Já o', WH)], size=72)
s38 = foto(38, DM3, [('Bateria: garantia anunciada de 8 anos', None, WH), ('Peça o termo de garantia por escrito', 'Pede', Y)], size=78)
s42 = foto(42, I + 'painel_1.jpg', [('São médias', None, Y), ('seguro, luz e estado mudam o resultado', 'O seu seguro', WH), ('fontes na descrição', 'As fontes', WH)], size=76)
s03 = imposto(3, 'sobe', 'pra 35%', ('vale a pena correr?', 'Eu também'))
s29 = imposto(29, 'Antes', 'passa a', ('acaba a cota sem imposto', 'E acaba'))
SCENES = [globals()[f's{i:02d}'] for i in range(44)]

# ---------- cenas sem espera vazia
_i03, _i29 = imposto(3, 'No dia', 'pra 35%', ('vale a pena correr?', 'Eu também')), imposto(29, 'Em 1º', 'passa a', ('acaba a cota sem imposto', 'E acaba'))
_m03 = foto(3, DM3, [('Tem uma data nessa história', None, Y)], size=100)
_m29 = foto(29, DM2, [('Montado na Bahia', 'O Dolphin', WH), ('com peças que vêm da China', 'com peças', Y)], size=92)


def troca(i, a, b, trecho):
    return lambda t, D: (a if t < D * F(i, trecho) else b)(t, D)


_s39 = s39


def s39(t, D):
    im = _s39(t, D)
    d = ImageDraw.Draw(im)
    big(d, (W / 2, 130), 'faça a sua conta', 60, MUTED, 1, DARK, w='ExtraBold')
    k = at(t, D, F(39, 'quantos'))
    if k < 1:
        big(d, (W / 2, 500), '1 número', 220, YELLOW, 1 - k, DARK)
    return im


SCENES[3], SCENES[29], SCENES[39] = troca(3, _m03, _i03, 'No dia'), troca(29, _m29, _i29, 'Em 1º'), s39
