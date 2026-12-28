"""Ep12 — Os carros que mais perderam valor em 2026. Uma cena por fala."""
import json
from engine.base import *
from episodes.ep02_scenes import chip
from episodes.ep03_scenes import card, title, brl, WHITE
from episodes.ep06_scenes import shade, count, lower, big, hbar, BLK
from episodes.ep07_scenes import at, pill

I = 'media/ep12/img/'
E1, E10 = 'media/ep01/img/', 'media/ep10/img/'
COMP, COMP2, CCR, CCR2, COR, TCR, HRV = E1 + 'compass_0.jpg', E1 + 'compass_1.jpg', E1 + 'corollacross_3.jpg', E1 + 'corollacross_0.jpg', E1 + 'corolla_1.jpg', E1 + 'tcross_0.jpg', E1 + 'hrv_2.jpg'
REN, REN3, TRK, TRK2, RAN, RAN4, NIV, NIV1, PUL, PUL4, HIL, ONX, CIV = [I + f + '.jpg' for f in ('renegade_1', 'renegade_3', 'tracker_3', 'tracker_2', 'ranger_1', 'ranger_4', 'nivus_0', 'nivus_1', 'pulse_1', 'pulse_4', 'hilux_0', 'onix_4', 'civic_1')]
EQX, HAN, BLZ, CAM, ARG = [I + f + '.jpg' for f in ('equinox_0', 'han_2', 'blazer_1', 'camry_4', 'argo_3')]
HB, HB1, BYD, CO, KW, KW2, PAT = E10 + 'hb20_2.jpg', E10 + 'hb20_1.jpg', E10 + 'byd_1.jpg', 'media/ep06/img/concessionaria.jpg', 'media/ep11/img/kwid_5.jpg', 'media/ep11/img/kwid_1.jpg', 'media/ep08/img/patio_0.jpg'
FALAS = json.load(open('episodes/ep12/falas.json'))
NAVY, BLUE = (38, 58, 104), (130, 170, 255)
COL = {}
AA = 'Auto Avaliar para o g1: preço de venda, ago./2025 a ago./2026, modelos 2019 a 2025'
FIN = 'cálculo do canal: 1,97% ao mês (Banco Central, out./2026), sem IOF e seguros'
_cr, _W = {}, {}
for _e in ('ep01', 'ep06', 'ep08', 'ep10', 'ep11', 'ep12'):
    for _k, _v in json.load(open(f'media/{_e}/img/credits.json')).items():
        _cr[f'media/{_e}/img/{_k}'] = _v


def cred(*ps):
    ps = [p for p in ps if p in _cr and p != CO]
    s = '; '.join(dict.fromkeys(f"{_cr[p]['autor'].split(' (')[0].split(' from ')[0]} ({_cr[p]['licenca']})" for p in ps))
    return 'Fotos: ' + s + ' · Wikimedia Commons' if s else ''


def F(i, s, lead=.15):
    if i not in _W:
        dur = next(float(r.split('\t')[3]) for r in open('episodes/ep12/tts.tsv') if r.split('\t')[0] == str(i))
        _W[i] = json.load(open(f'media/ep12/audio/{i:03d}.words.json')), dur + .35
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
              y=H - (225 if src and size > 100 else 170) - (len(linhas) - 1) * (size + 18))
        if cred(path):
            photo_credit(d, cred(path))
        if src:
            source(d, src)
        brand(d, BLK)
        return im
    return f


def trio(i, tit, rows, src=None, extra=None, fotos=(), ordem=()):
    """Três colunas: foto + linhas [(rotulo, [v1,v2,v3], [trecho...], [cores] ou None, tamanho)]"""
    def f(t, D):
        im, d = canvas(DARK)
        title(d, tit, DARK, 1)
        for k, (p, n) in enumerate(zip(fotos, ordem)):
            x = 140 + k * 560
            photo(im, p, (x, 210, x + 520, 510), zoom=1.03 + .04 * t / D)
            chip(d, (x + 18, 440), n, font(36, 'DBlack'), DARK, COL.get(n, YELLOW), 1, DARK, pad=(22, 10))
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
            fora = (1780 - x0) * v / mx < 150
            text(d, (x0 + (70 if fora else 40), y + 65), lab, font(68, 'DBlack'), col if fora else WHITE, anchor='lm', a=a, bg=(233, 226, 208) if fora else col)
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


def mosaico(i, fotos, linhas, src=None):
    """8 fotos em grade, escurecidas, com texto por cima"""
    def f(t, D):
        im, d = canvas(BLK)
        for k, p in enumerate(fotos):
            photo(im, p, (k % 4 * 480, k // 4 * 540, k % 4 * 480 + 476, k // 4 * 540 + 536), radius=0, zoom=1.03 + .05 * t / D)
        im.paste(Image.blend(im, Image.new('RGB', im.size, BLK), .62)); d = ImageDraw.Draw(im)
        y = 520 - sum(s[3] * 1.3 for s in linhas) / 2
        for s, tr, col, sz in linhas:
            big(d, (W / 2, y + sz * .65), s, sz, col, A(i, t, D, tr), BLK); y += sz * 1.3
        if src:
            source(d, src)
        brand(d, BLK)
        return im
    return f


def rank(i, itens, linhas=()):
    """itens: [(pos, nome, pct, foto, trecho da posição, trecho do pct)] 1 ou 2 carros; a foto do 2º entra no trecho"""
    def f(t, D):
        k = 0
        for j, it in enumerate(itens):
            if t >= (0 if j == 0 else D * F(i, it[4])):
                k = j
        pos, nome, pct, path, tp, tv = itens[k]
        t0 = 0 if k == 0 else D * F(i, tp)
        im, d = canvas(BLK)
        photo(im, path, (0, 0, W, H), radius=0, zoom=1.02 + .06 * (t - t0) / D)
        shade(im, .1, .95, .3)
        d = ImageDraw.Draw(im)
        a = ease(t, t0, .35)
        rrect(d, (120, 110, 400, 330), 30, fill=R if pos <= 3 else Y)
        text(d, (260, 220), f'{pos}º', font(150, 'DBlack'), WH if pos <= 3 else DARK, anchor='mm', a=1, bg=R if pos <= 3 else Y)
        y = 745 if not linhas else 640
        text(d, (120, y), nome, font(118 if len(nome) < 16 else 96, 'DBlack'), WH, anchor='lm', a=a, bg=BLK)
        b = A(i, t, D, tv)
        val = f'−{pct:.1f}%'.replace('.', ',')
        text(d, (1800, y), val, font(170, 'DBlack'), Y, anchor='rm', a=b, bg=BLK)
        rrect(d, (120, y + 95, 1800, y + 119), 12, fill=(70, 70, 70))
        if b > .02:
            rrect(d, (120, y + 95, 120 + int(1680 * pct / 16 * b) + 24, y + 119), 12, fill=R)
        for q, (s, tr, col) in enumerate(linhas):
            text(d, (120, y + 190 + q * 80), s, font(64, 'DBlack'), col, anchor='lm', a=A(i, t, D, tr), bg=BLK)
        photo_credit(d, cred(path)); source(d, AA); brand(d, BLK)
        return im
    return f


def compara(i, tit, itens, src=None, extra=None):
    """dois cartões com foto: [(foto, rotulo, valor, cor, trecho)]"""
    def f(t, D):
        im, d = canvas(DARK)
        title(d, tit, DARK, 1)
        for k, (p, n, v, col, tr) in enumerate(itens):
            x = 140 + k * 840
            photo(im, p, (x, 200, x + 800, 570), zoom=1.03 + .04 * t / D)
            text(d, (x + 400, 625), n, font(44, 'Bold'), CREAM, anchor='mm', a=1, bg=DARK)
            text(d, (x + 400, 720), v, font(110, 'DBlack'), col, anchor='mm', a=A(i, t, D, tr), bg=DARK)
        if extra:
            pill(d, 850, extra[0], A(i, t, D, extra[1]), DARK, size=56)
        photo_credit(d, cred(*[x[0] for x in itens]))
        if src:
            source(d, src)
        brand(d)
        return im
    return f


G8 = [CIV, TRK, RAN, COR, NIV, PUL, HIL, HB]
s00 = mosaico(0, G8, [('25 CARROS', None, WH, 130), ('todos perderam valor', 0, Y, 100), ('o campeão: −R$ 15.700', 'E o', R, 140), ('a cada R$ 100 mil', 'de cada', WH, 76)], src=AA)
s01 = mosaico(1, [ONX, CCR, KW2, TCR, HRV, ARG, RAN4, HB1], [('do 10º ao 1º', None, Y, 170), ('+ os 5 que seguraram o preço', 'mostrar', GREEN, 90)])
s02 = foto(2, CO, [('no final do vídeo:', None, WH), ('dívida maior que o carro', 'gente', Y)], size=104)
s03 = frase(3, [('Auto Avaliar', None, Y, 150), ('agosto de 2025 x agosto de 2026', 'comparou', CREAM, 90), ('carros de 2019 a 2025', 'em carros', CREAM, 80)], src='levantamento publicado pelo g1 em setembro de 2026')
s04 = barras(4, 'Queda média em 12 meses', [('Fipe', 4, '4%', NAVY, 'a tabela'), ('Venda real', 10.2, '10,2%', R, 'Na venda')], sub='os 25 usados mais procurados', src=AA, extra=('mais que o dobro', 'foram', R), x0=520)
s05 = rank(5, [(10, 'Honda Civic', 10.1, CIV, None, '10,1%'), (9, 'Chevrolet Onix', 10.1, ONX, 'Em nono', 'com a mesma')])
s06 = rank(6, [(8, 'Toyota Hilux', 10.3, HIL, None, 'com 10,3%')], [('picape de R$ 200 mil: −R$ 20 mil', 'numa picape', WH)])
s07 = rank(7, [(7, 'Fiat Pulse', 10.5, PUL, None, '10,5%'), (6, 'VW Nivus', 11.2, NIV, 'em sexto', '11,2%')])
s08 = rank(8, [(5, 'Corolla Cross', 11.8, CCR, None, 'com 11,8%')], [('“Toyota não perde valor”? Em 2026, perdeu', 'Toyota tem', WH)])
s09 = rank(9, [(4, 'Ford Ranger', 11.8, RAN, None, 'também')])
s10 = rank(10, [(3, 'Chevrolet Tracker', 13.5, TRK, None, 'com 13,5%')], [('−R$ 13.500 a cada R$ 100 mil', 'De cada', WH)])
s11 = rank(11, [(2, 'Jeep Renegade', 13.8, REN, None, '13,8%')])
s12 = rank(12, [(1, 'Jeep Compass', 15.7, COMP, None, 'perdeu')])
s13 = compara(13, 'Compass Série S 2025, com 47 mil km', [(COMP, 'tabela Fipe', 'R$ 156.246', CREAM, 'valia'), (COMP2, 'anúncio em Fortaleza', 'R$ 117.990', RED, 'E estava')], src='O Petróleo, dez./2026 (preço anunciado); fotos ilustrativas')
s14 = frase(14, [('−R$ 38 mil', 0, R, 220), ('abaixo da tabela', 'abaixo', CREAM, 90), ('por quê?', 'E por', Y, 110)])
s15 = compara(15, 'Usado x zero, no mesmo mês', [(COMP2, 'Série S 2025 usado, 47 mil km', 'R$ 117.990', CREAM, 0), (COMP, 'Sport 2026 ZERO', 'R$ 137.990', GREEN, 'por 137.990')], src='O Petróleo, dez./2026; oferta sujeita a estoque; versões diferentes; fotos ilustrativas',
              extra=('zero, e com garantia', 'mas é'))
s16 = foto(16, CO, [('o zero custa R$ 138 mil', None, Y), ('ninguém paga R$ 150 mil no usado', 'ninguém', WH), ('a promoção derruba o SEU carro', 'É assim', R)], size=84)
s17 = foto(17, BYD, [('Os outros dois motivos', None, WH), ('1. marcas chinesas', 'O primeiro', Y), ('2. crédito caro', 'O segundo', Y)], size=92)
s18 = barras(18, 'Vendidos ACIMA da Fipe', [('ago./2025', 33, '1 em cada 3', GD, 'um em'), ('ago./2026', .8, '0,8%', R, 'Um ano')], sub='entre os usados mais procurados', src=AA, extra=('o ágio acabou', 'isso quase', R), x0=520, mx=40)
s19 = mosaico(19, [EQX, HAN, BLZ, CAM, BLZ, CAM, EQX, HAN], [('E os mais caros?', None, WH, 120), ('o tombo é em DINHEIRO', 'Aí', Y, 120), ('Fipe, de janeiro a outubro', 'O portal', CREAM, 70)], src='BHAZ, com base na tabela Fipe: 1.544 versões, 2022 em diante')
s20 = trio(20, 'As maiores perdas em reais (jan. a out.)', [('', ['−R$ 65 mil', '−R$ 61 mil', '−R$ 61 mil'], ['65', 'com 61', 'também'], [R] * 3, 92)], src='BHAZ, com base na tabela Fipe, modelos 2024',
           fotos=(EQX, HAN, BLZ), ordem=('Equinox EV', 'BYD Han', 'Blazer EV'), extra=('em só dez meses', 'em dez'))
s21 = foto(21, CAM, [('Toyota Camry híbrido 2023', 'Foi', WH), ('−23%', '23%', Y)], size=116, src='BHAZ, com base na tabela Fipe, jan. a out./2026')
s22 = foto(22, COR, [('“O Corolla não perdeu nada”', 'Você', WH), ('será?', 'em 2026', Y)], size=108)
s23 = barras(23, 'Toyota Corolla: 0%', [('Corolla', .3, '0%', GD, 'ele'), ('média', 12, '12%', NAVY, 'A conta')], sub='Melhor Revenda, Quatro Rodas: jan./2025 a jan./2026', src='Quatro Rodas e Suiv; Correio Braziliense',
             extra=('faltava carro novo: a fábrica de motores parou', 'e faltava'), mx=14)
s24 = trio(24, 'Entre lojistas, 1º semestre de 2026', [('modelo 2025', ['−21,2%', '−20,9%', '−20%'], ['caiu', 'O T-Cross', 'E o HR-V'], [R] * 3, 120)], src='Auto Avaliar, repasse entre lojistas, jan. a jun./2026', fotos=(COR, TCR, HRV), ordem=('Corolla', 'T-Cross', 'HR-V'), extra=('em seis meses', 'nas negociações'))
s25 = frase(25, [('As duas contas estão certas', None, GREEN, 100), ('medem momentos diferentes', 'Elas', CREAM, 80), ('“nunca desvaloriza”? desconfie', 'Por isso', Y, 96)])
s26 = foto(26, TCR, [('Quem mais sofreu:', None, WH), ('o seminovo de 1 ano', 'o seminovo', Y), ('ele briga com o zero em promoção', 'Ele', WH)], size=92)
s27 = barras(27, 'Os que menos caíram', [('HB20S', 8.5, '−8,5%', NAVY, 'O HB20'), ('Yaris', 7.9, '−7,9%', NAVY, 'O Toyota'), ('Argo', 7.2, '−7,2%', GD, 'O Fiat'), ('HB20', 7, '−7%', GD, 'O Hyundai')], sub='entre os 25 usados mais procurados', src=AA, mx=15.7)
s28 = foto(28, KW, [('Renault Kwid', 'foi', WH), ('−6,8%, o que menos caiu', '6,8%', GREEN)], size=120, src=AA)
s29 = barras(29, 'Carro barato caiu menos', [('Kwid', 6.8, '−6,8%', GD, 0), ('HB20', 7, '−7%', GD, 0), ('Compass', 15.7, '−15,7%', R, 0)], src=AA, extra=('muita gente desce de categoria', 'muita'))
s30 = foto(30, KW2, [('Kwid ZERO: perde muito na saída da loja', 'eu', R), ('Kwid USADO: segura melhor', 'Usado', GREEN)], size=80)
s31 = frase(31, [('E quem financiou?', None, Y, 170)])
s32 = trio(32, 'R$ 100 mil, sem entrada, 60 vezes', [('', ['R$ 2.856', '12 pagas', 'R$ 88 mil'], ['por mês', 'Depois', '88'], [CREAM, CREAM, R], 104)], src=FIN, fotos=(CO, PAT, COMP), ordem=('parcela', '1 ano depois', 'ainda deve'))
s33 = barras(33, 'Um ano depois', [('você deve', 88138, 'R$ 88 mil', R, 0), ('ele vale', 84300, 'R$ 84 mil', NAVY, 'ele vale')], sub='carro de R$ 100 mil que caiu 15,7%', src=FIN, extra=('vendeu, pagou, e faltam R$ 3.800', 'e ainda', R), mx=100000, x0=560)
s34 = barras(34, 'Com 20% de entrada', [('você deve', 70510, 'R$ 70 mil', GD, 'a dívida'), ('ele vale', 84300, 'R$ 84 mil', NAVY, 0)], src=FIN, extra=('sobram R$ 14 mil: a entrada protege', 'e ainda', GD), mx=100000, x0=560)
s35 = foto(35, REN, [('Não vai vender?', None, WH), ('não faça nada', 'não faz', GREEN), ('o prejuízo só acontece na venda', 'O prejuízo', Y)], size=94)
s36 = foto(36, NIV1, [('Vai trocar?', None, WH), ('o outro também caiu', 'O outro', Y), ('compare a DIFERENÇA que vai pagar', 'O que importa', GREEN)], size=88)
s37 = foto(37, TRK2, [('Vai vender?', None, WH), ('olhe o preço do ZERO em promoção', 'Olha', Y), ('é o que o comprador tem na cabeça', 'É esse', WH)], size=84)
s38 = foto(38, RAN4, [('Vai comprar?', None, WH), ('1 a 3 anos de uso, abaixo da Fipe', 'Procura', GREEN), ('só com laudo cautelar', 'e só', Y)], size=88)
s39 = foto(39, HB, [('A opinião do canal', None, Y), ('ruim pra vender, bom pra comprar usado', '2026 foi', WH), ('financiar sem entrada: não', 'E não financiaria', R)], size=80)
s40 = foto(40, PUL4, [('São médias', 'E lembra', Y), ('versão, km e cidade mudam o preço', 'Versão', WH)], size=88)


def s41(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 180), 'Qual é o seu carro?', 110, YELLOW, 1, DARK)
    big(d, (W / 2, 295), 'e quanto ele perdeu? conta nos comentários', 54, CREAM, ease(t, .3, .7), DARK, w='ExtraBold')
    a = A(41, t, D, 'Se você')
    rrect(d, (560, 390, 1360, 840), 28, outline=mix(DARK, YELLOW, a), width=6)
    text(d, (W / 2, 615), 'Mobi, Kwid ou C3?', font(64, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    big(d, (W / 2, 930), 'inscreva-se no Brasil em Parcelas', 54, GREEN, A(41, t, D, 'Se inscreve'), DARK)
    return im


SCENES = [globals()[f's{i:02d}'] for i in range(42)]
