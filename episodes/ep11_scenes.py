"""Ep11 — Mobi, Kwid ou C3: 3 anos de custo com a Fipe de dez/2026. Uma cena por fala."""
import json
from engine.base import *
from episodes.ep02_scenes import chip
from episodes.ep03_scenes import card, title, brl, WHITE
from episodes.ep06_scenes import shade, count, lower, big, hbar, BLK
from episodes.ep07_scenes import at, pill

I = 'media/ep11/img/'
MO, MO2, MO3 = I + 'mobi_1.jpg', I + 'mobi_3.jpg', I + 'mobi_0.jpg'
KW, KW2, KW3 = I + 'kwid_5.jpg', I + 'kwid_1.jpg', I + 'kwid_0.jpg'
C3, C32, C33 = I + 'c3w_4.jpg', I + 'c3x_1.jpg', I + 'c3x_0.jpg'
PO, CO, DM, HB = 'media/ep10/img/posto_1.jpg', 'media/ep06/img/concessionaria.jpg', 'media/ep01/img/dolphin_mini_1.jpg', 'media/ep10/img/hb20_2.jpg'
FALAS = json.load(open('episodes/ep11/falas.json'))
NAVY, BLUE = (38, 58, 104), (130, 170, 255)
COL = {'Mobi': GREEN, 'Kwid': YELLOW, 'C3': BLUE}
FIPE = 'tabela Fipe de dezembro de 2026 (Mobi Like, Kwid Zen, C3 Live)'
PREM = 'cálculo do canal: 3 anos, 1.000 km/mês, São Paulo, preço de oferta; Fipe, Inmetro e ANP'
_cr, _W = {}, {}
for _e in ('ep01', 'ep06', 'ep10', 'ep11'):
    for _k, _v in json.load(open(f'media/{_e}/img/credits.json')).items():
        _cr[f'media/{_e}/img/{_k}'] = _v


def cred(*ps):
    ps = [p for p in ps if p in _cr and p != CO]
    s = '; '.join(dict.fromkeys(f"{_cr[p]['autor'].split(' (')[0].split(' from ')[0]} ({_cr[p]['licenca']})" for p in ps))
    return 'Fotos: ' + s + ' · Wikimedia Commons' if s else ''


def F(i, s, lead=.15):
    if i not in _W:
        dur = next(float(r.split('\t')[3]) for r in open('episodes/ep11/tts.tsv') if r.split('\t')[0] == str(i))
        _W[i] = json.load(open(f'media/ep11/audio/{i:03d}.words.json')), dur + .35
    w, D = _W[i]
    n = len(FALAS[i][:FALAS[i].index(s)].split())
    return max(0, (w[n][1] - lead) / D)


def A(i, t, D, tr, dur=.45):
    return ease(t, 0, .3) if tr is None else (1 if tr == 0 else at(t, D, F(i, tr), dur))


def foto(i, path, linhas, size=78, src=None, start=.35):
    def f(t, D):
        im, d = canvas(BLK)
        photo(im, path, (0, 0, W, H), radius=0, zoom=1 + .07 * t / D)
        shade(im, .08, .95, start)
        d = ImageDraw.Draw(im)
        lower(d, [(s, c) for s, _, c in linhas], t, D, starts=[0 if k is None else D * F(i, k) for _, k, _ in linhas], size=size,
              y=H - 170 - (len(linhas) - 1) * (size + 18))
        if cred(path):
            photo_credit(d, cred(path))
        if src:
            source(d, src)
        brand(d, BLK)
        return im
    return f


def trio(i, tit, rows, src=None, extra=None, fotos=(MO, KW, C3), ordem=('Mobi', 'Kwid', 'C3')):
    """Três colunas: foto + linhas [(rotulo, [v1,v2,v3], [trecho...], [cores] ou None, tamanho)]"""
    def f(t, D):
        im, d = canvas(DARK)
        title(d, tit, DARK, 1)
        for k, (p, n) in enumerate(zip(fotos, ordem)):
            x = 140 + k * 560
            photo(im, p, (x, 210, x + 520, 510), zoom=1.03 + .04 * t / D)
            chip(d, (x + 18, 440), n, font(36, 'DBlack'), DARK, COL[n], 1, DARK, pad=(22, 10))
            y = 560
            for lab, vals, trs, cols, sz in rows:
                a = A(i, t, D, trs[k])
                if lab:
                    text(d, (x + 260, y + 16), lab, font(34, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK)
                    y += 44
                text(d, (x + 260, y + sz / 2), vals[k] if a > 0 else '—', font(sz, 'DBlack'), cols[k] if cols else CREAM, anchor='mm', a=max(a, .18), bg=DARK)
                y += sz + 26
        if extra:
            pill(d, 860, extra[0], A(i, t, D, extra[1]), DARK, size=50)
        photo_credit(d, cred(*fotos))
        if src:
            source(d, src)
        brand(d)
        return im
    return f


def barras(i, tit, itens, sub=None, src=None, extra=None, mx=None, x0=430):
    """itens: [(nome, valor, rotulo, cor, trecho)]"""
    mx = mx or max(v for _, v, *_ in itens)
    def f(t, D):
        im, d = canvas(CREAM)
        title(d, tit, CREAM, 1, sub=sub)
        for k, (n, v, lab, col, tr) in enumerate(itens):
            a = A(i, t, D, tr, .7)
            y = 270 + k * 175
            rrect(d, (x0, y, 1780, y + 130), 14, fill=(233, 226, 208))
            text(d, (140, y + 65), n, font(58 if len(n) < 9 else 52, 'DBlack'), INK, anchor='lm', a=.25 + .75 * a, bg=CREAM)
            hbar(d, x0, y, (1780 - x0) * v / mx, 130, col, a, CREAM)
            text(d, (x0 + 40, y + 65), lab, font(68, 'DBlack'), WHITE, anchor='lm', a=a, bg=col)
        if extra:
            big(d, (W / 2, 850), extra[0], 72, extra[2] if len(extra) > 2 else INK, A(i, t, D, extra[1]), CREAM)
        if src:
            source(d, src, CREAM)
        brand(d, CREAM)
        return im
    return f


def frase(i, linhas, bg=DARK, src=None):
    """[(texto, trecho, cor, tamanho)] centralizado"""
    def f(t, D):
        im, d = canvas(bg)
        tot = sum(s[3] * 1.35 for s in linhas)
        y = 500 - tot / 2
        for s, tr, col, sz in linhas:
            big(d, (W / 2, y + sz * .67), s, sz, col, A(i, t, D, tr), bg)
            y += sz * 1.35
        if src:
            source(d, src, bg)
        brand(d, bg)
        return im
    return f


Y, WH, R, GD = YELLOW, WHITE, RED, GREEN_D
G3 = [GREEN, YELLOW, BLUE]
s00 = trio(0, 'O mais barato de manter sai mais caro no fim', [('oferta em dezembro', ['R$ 69.990', 'R$ 69.990', 'R$ 77.990'], [0, 0, 'saía por'], None, 84)],
           extra=('gasta menos, custa mais', 'Só que'))
s01 = barras(1, '3 anos de uso', [('1º Mobi', 1306, 'R$ 1.300 por mês', GD, 'O Mobi'), ('2º ?', 1434, '?', NAVY, 'E o segundo'), ('3º ?', 1451, '?', NAVY, 'E o segundo')],
             sub='gasolina, seguro, IPVA, revisão e perda de valor', src=PREM)
s02 = frase(2, [('Até o final', None, CREAM, 70), ('o erro de R$ 16 mil', 'porque', Y, 150), ('e a segurança, que muda a ordem', 'E porque', GREEN, 76)])
s03 = trio(3, 'Tabela x oferta de dezembro', [('tabela', ['R$ 86.490', 'R$ 82.990', 'R$ 88.990'], ['86.490', 'de 82.990', 'de 88.990'], [R, R, R], 74),
                                              ('oferta', ['R$ 69.990', 'R$ 69.990', 'R$ 77.990'], ['e 69.990', 'por 69.990', 'por 77.990'], [GREEN] * 3, 88)], src='Encontracarros e montadoras, dez./2026')
s04 = trio(4, 'A letra miúda', [('', ['só na cor preta', 'só na cor preta', 'lote de 10'], ['A do Mobi', 'a do Kwid', 'e a do C3'], None, 58)],
           extra=('ligue antes de ir', 'Antes'), src='condições divulgadas em dezembro de 2026')
s05 = frase(5, [('A conta', None, Y, 90), ('1.000 km por mês', 'mil', CREAM, 110), ('São Paulo, à vista', 'em São', CREAM, 110)])
s06 = trio(6, 'Gasolina por mês', [('', ['R$ 438', 'R$ 444', 'R$ 479'], ['perto', 'perto', 'uns 480'], G3, 120)], src='Inmetro; gasolina a R$ 6,59/l (ANP); 1.000 km')
s07 = foto(7, PO, [('C3 em 3 anos: + R$ 1.500 de gasolina', None, Y), ('mas isso não decide', 'mas', WH)], size=86)
s08 = trio(8, 'Seguro por ano', [('', ['R$ 2.250', 'R$ 2.200', 'R$ 2.510'], ['2.250', '2.200', 'e 2.510'], G3, 110)], src='VerificarAuto, mai./2026, perfil médio; muda com idade e CEP')
s09 = trio(9, 'As 3 primeiras revisões', [('', ['R$ 2.117', 'R$ 1.953', 'R$ 2.833'], ['2.100', '1.950', 'e 2.800'], G3, 110)], src='Autolist e Carros com Camanzi, linha 2026')
s10 = foto(10, KW, [('Kwid: o mais barato', None, Y), ('no seguro e na revisão', 'no seguro', WH)], size=100)
s11 = foto(11, KW2, [('“O Kwid é barato de manter”', None, WH), ('É verdade. Mas não é a conta inteira', 'E é verdade', Y)], size=84)
s12 = frase(12, [('a conta que não chega em boleto:', None, CREAM, 80), ('quanto ele perde de valor', 'quanto', R, 130)])
s13 = frase(13, [('Tabela Fipe', None, Y, 170), ('dezembro de 2026', 'de dezembro', CREAM, 90), ('quanto valia um modelo 2024?', 'quanto', GREEN, 90)])
s14 = trio(14, 'Quanto valia um 2024', [('Fipe', ['R$ 55.514', 'R$ 49.790', 'R$ 62.596'], [0, 'E o Kwid', 'O C3'], G3, 104)], src=FIPE)
s15 = barras(15, 'O que cada um perde em 3 anos', [('Mobi', 14476, 'R$ 14.476', GD, 'o Mobi'), ('C3', 15394, 'R$ 15.394', NAVY, 'O C3'), ('Kwid', 20200, 'R$ 20.200', R, 'E o Kwid')],
             sub='comprando pelo preço da oferta', src=FIPE)


def s16(t, D):
    im, d = canvas(DARK)
    title(d, 'Mesmo preço na loja: R$ 69.990', DARK, 1)
    a = A(16, t, D, 'três anos')
    for k, (p, n, v) in enumerate([(MO, 'Mobi', 'R$ 55.514'), (KW, 'Kwid', 'R$ 49.790')]):
        x = 140 + k * 840
        photo(im, p, (x, 200, x + 800, 600), zoom=1.03 + .04 * t / D)
        chip(d, (x + 24, 520), n, font(38, 'DBlack'), DARK, COL[n], 1, DARK, pad=(24, 12))
        text(d, (x + 400, 690), v, font(110, 'DBlack'), COL[n], anchor='mm', a=a, bg=DARK)
    pill(d, 810, 'quase R$ 6 mil de diferença', A(16, t, D, 'quase 6'), DARK, size=60)
    photo_credit(d, cred(MO, KW)); source(d, FIPE)
    return im


s17 = trio(17, 'IPVA em 3 anos (São Paulo, 4%)', [('', ['R$ 7.900', 'R$ 7.500', 'R$ 8.600'], ['Fica'] * 3, G3, 110)], src=PREM)
_T = [('Kwid', 52230, 'R$ 52.230', R), ('C3', 51611, 'R$ 51.611', NAVY), ('Mobi', 47000, 'R$ 47.000', GD)]
s18 = barras(18, 'O total em 3 anos', [('3º Kwid', *_T[0][1:], 'o Kwid')], sub='gasolina, seguro, IPVA, revisão e perda de valor', src=PREM, extra=('uns R$ 1.450 por mês', 'Uns'), mx=52230)
s19 = barras(19, 'O total em 3 anos', [('3º Kwid', *_T[0][1:], 0), ('2º C3', *_T[1][1:], None)], sub='gasolina, seguro, IPVA, revisão e perda de valor', src=PREM, extra=('diferença de R$ 600: empate', 'Como'), mx=52230)
s20 = barras(20, 'O total em 3 anos', [('3º Kwid', *_T[0][1:], 0), ('2º C3', *_T[1][1:], 0), ('1º Mobi', *_T[2][1:], None)], sub='gasolina, seguro, IPVA, revisão e perda de valor', src=PREM,
             extra=('R$ 5 mil a menos que o Kwid', 'São 5', GD), mx=52230)
s21 = foto(21, CO, [('Isso é com o preço da oferta', None, WH), ('O erro mais caro mora aqui', 'E é aqui', Y)], size=92)
s22 = barras(22, 'Mobi, 3 anos', [('oferta', 47000, 'R$ 47 mil', GD, 0), ('tabela', 64160, 'R$ 64 mil', R, 'a conta')], src=PREM, extra=('+ R$ 17 mil', 'São 17', R), mx=64160)
s23 = barras(23, 'Mobi zero em dezembro', [('Fipe', 74820, 'R$ 74.820', GD, 'A própria'), ('tabela', 86490, 'R$ 86.490', R, 'A tabela')], src='tabela Fipe e Fiat, dez./2026', extra=('quase R$ 12 mil acima', 'quase', R), mx=86490)
s24 = frase(24, [('A regra', None, CREAM, 70), ('olhe a Fipe do ZERO', 'olha', Y, 140), ('antes de negociar', 'olha', CREAM, 80), ('pediu mais? você já sai perdendo', 'Se a loja', R, 76)])
s25 = barras(25, 'Pagando a tabela cheia', [('C3', 63051, 'R$ 63 mil', GD, 'O C3'), ('Mobi', 64160, 'R$ 64 mil', NAVY, 'contra'), ('Kwid', 65750, 'R$ 65,7 mil', R, 'e quase')], sub='total em 3 anos', src=PREM.replace('de oferta', 'de tabela'),
             extra=('o vencedor muda', 0))
s26 = frase(26, [('O mais barato é', None, CREAM, 90), ('o melhor desconto', 'É o que', Y, 150), ('no dia da compra', 'no dia', CREAM, 90)])
s27 = trio(27, '20% de entrada + 48 vezes', [('parcela', ['R$ 1.814', 'R$ 1.814', 'R$ 2.022'], ['a parcela', 'a parcela', 'A do C3'], G3, 110)], src='taxa média de veículos do Banco Central, out./2026 (1,97% ao mês); sem IOF e seguros')
s28 = barras(28, 'Mobi financiado', [('juros', 31095, 'R$ 31 mil de juros', R, None), ('perda', 14476, 'R$ 14 mil', NAVY, 'É mais')], src='cálculo do canal, 48 vezes a 1,97% ao mês', extra=('os juros pesam mais que a desvalorização', 'É mais'), mx=31095)


def s29(t, D):
    im, d = canvas(DARK)
    title(d, 'Latin NCAP: proteção de adultos', DARK, 1)
    for k, (p, n, st, ano, tr) in enumerate([(KW, 'Kwid', 3, 'teste de 2017', 'o Kwid'), (MO, 'Mobi', 1, 'teste de 2017', 'O Mobi'), (C3, 'C3', 0, 'teste de 2023', 'E o C3')]):
        x = 140 + k * 560
        photo(im, p, (x, 210, x + 520, 510), zoom=1.03 + .04 * t / D)
        chip(d, (x + 18, 440), n, font(36, 'DBlack'), DARK, COL[n], 1, DARK, pad=(22, 10))
        a = A(29, t, D, tr)
        if a > 0:
            for j in range(5):
                cx, cy, r = x + 60 + j * 100, 610, 42
                pts = [(cx + (r if q % 2 == 0 else r * .42) * math.sin(q * math.pi / 5), cy - (r if q % 2 == 0 else r * .42) * math.cos(q * math.pi / 5)) for q in range(10)]
                d.polygon(pts, fill=mix(DARK, YELLOW if j < st else (60, 84, 76), a))
        text(d, (x + 260, 730), f'{st} de 5', font(90, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
        text(d, (x + 260, 810), ano, font(38, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK)
    photo_credit(d, cred(KW, MO, C3)); source(d, 'Latin NCAP, 2017 e 2023'); brand(d)
    return im


s30 = frase(30, [('Não é comparação justa', None, R, 110), ('Mobi e Kwid: 2017', 'O Kwid', CREAM, 90), ('C3: 2023, regra mais dura', 'O C3', Y, 90)], src='Latin NCAP')
s31 = trio(31, 'Airbags no carro testado', [('', ['2', '4', '2'], ['O Mobi', 'o Kwid', 'e o C3'], G3, 190)], src='Latin NCAP; confira a ficha da versão que você vai comprar')
s32 = barras(32, 'Porta-malas', [('C3', 315, '315 litros', NAVY, 'O porta-malas'), ('Kwid', 290, '290 litros', GD, 'O do Kwid'), ('Mobi', 200, 'uns 200 litros', R, 'O do Mobi')], src='Webmotors', extra=('com carrinho de bebê, fica apertado', 'Com'))
s33 = trio(33, 'Qual dos três?', [('', ['menor custo', 'mais tempo', 'mais espaço'], ['Depende'] * 3, G3, 76)])
s34 = foto(34, MO2, [('MOBI', None, GREEN), ('sozinho ou em dois, na cidade', 'na cidade', WH), ('desde que com desconto', 'Desde', Y)], size=92)
s35 = foto(35, C3, [('C3', None, BLUE), ('família e porta-malas', 'e usa', WH), ('paga R$ 8 mil a mais, recupera parte', 'Você paga', Y)], size=84)
s36 = foto(36, KW2, [('KWID', None, Y), ('pra ficar com o carro por muitos anos', 'por muitos', WH)], size=88)
s37 = barras(37, 'A quarta opção: o usado', [('Kwid zero', 69990, 'R$ 69.990', NAVY, 0), ('2024', 49790, 'R$ 49.790', GD, 'Aquele')], src=FIPE, extra=('o 1º dono pagou a diferença', 'Quem', GD))
s38 = foto(38, MO3, [('A opinião do canal', None, Y), ('na oferta: Mobi', 'eu iria', WH), ('só tabela: nenhum. Um usado, com laudo', 'Se só', WH)], size=78)
s39 = foto(39, CO, [('Oferta muda toda semana', None, Y), ('fontes e contas na descrição', 'As fontes', WH)], size=88)


def s40(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 180), 'Mobi, Kwid ou C3?', 110, YELLOW, 1, DARK)
    big(d, (W / 2, 295), 'conta nos comentários', 54, CREAM, ease(t, .3, .7), DARK, w='ExtraBold')
    a = A(40, t, D, 'E, se')
    rrect(d, (560, 390, 1360, 840), 28, outline=mix(DARK, YELLOW, a), width=6)
    text(d, (W / 2, 615), 'elétrico ou flex?', font(64, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    big(d, (W / 2, 930), 'inscreva-se no Brasil em Parcelas', 54, GREEN, A(40, t, D, 'Se inscreve'), DARK)
    return im


SCENES = [globals()[f's{i:02d}'] for i in range(41)]
