"""Ep13 — HB20, Onix ou Argo: a conta de 3 anos. Uma cena por fala."""
import json
from engine.base import *
from episodes.ep02_scenes import chip
from episodes.ep03_scenes import card, title, brl, WHITE
from episodes.ep06_scenes import shade, count, lower, big, hbar, BLK
from episodes.ep07_scenes import at, pill

I = 'media/ep13/img/'
HB, HBT, HBI, HBR, ON, ON2, ONT, ONB, AR, AR2, AR3, AX, AIR, BAG = [I + f + '.jpg' for f in ('hb_1', 'hb_2', 'hb_4', 'hb_0', 'onixn_3', 'onixn_4', 'onixb_0', 'onixb_3', 'argo_1', 'argo_0', 'argo_3', 'argox_1', 'airbag_2', 'bagageiro_0')]
HBC, ONC, CO, PAT = 'media/ep10/img/hb20_2.jpg', 'media/ep12/img/onix_4.jpg', 'media/ep06/img/concessionaria.jpg', 'media/ep08/img/patio_0.jpg'
POSTO = 'media/ep10/img/posto_1.jpg'
FALAS = json.load(open('episodes/ep13/falas.json'))
NAVY = (38, 58, 104)
CB, CA, CO_ = (34, 92, 190), (196, 52, 58), (176, 120, 0)
COL = {'HB20': (130, 170, 255), 'Onix': YELLOW, 'Argo': (255, 120, 120), 'HB20 Limited': (130, 170, 255)}
T3 = ('Onix', 'Argo', 'HB20')
FIPE = 'Tabela Fipe, dezembro de 2026'
CT = 'conta do canal: 1.000 km/mês, São Paulo, à vista; detalhes na descrição'
_cr, _W = {}, {}
for _e in ('ep01', 'ep06', 'ep08', 'ep10', 'ep11', 'ep12', 'ep13'):
    for _k, _v in json.load(open(f'media/{_e}/img/credits.json')).items():
        _cr[f'media/{_e}/img/{_k}'] = _v


def cred(*ps):
    ps = [p for p in ps if p in _cr and p != CO]
    s = '; '.join(dict.fromkeys(f"{_cr[p]['autor'].split(' (')[0].split(' from ')[0]} ({_cr[p]['licenca']})" for p in ps))
    return 'Fotos: ' + s + ' · Wikimedia Commons' if s else ''


def F(i, s, lead=.15):
    if i not in _W:
        dur = next(float(r.split('\t')[3]) for r in open('episodes/ep13/tts.tsv') if r.split('\t')[0] == str(i))
        _W[i] = json.load(open(f'media/ep13/audio/{i:03d}.words.json')), dur + .35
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
        lower(d, [(s, c) for s, _, c in linhas], t, D, starts=[0 if not k else D * F(i, k) for _, k, _ in linhas], size=size,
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




F3 = (ON, AR, HB)
IL = '; fotos ilustrativas'
s00 = trio(0, 'Quase o mesmo preço na loja', [('oferta de dezembro', ['R$ 87.790', 'R$ 87.990', 'R$ 89.790'], [0, 0, 0], [CREAM] * 3, 92)], src='Chevrolet, Fiat e Hyundai, dez./2026' + IL, extra=('em 3 anos, um custa R$ 4 mil a menos', 'um deles'), fotos=F3, ordem=T3)
s01 = mosaico(1, [HB, ON, AR, HBT, ONT, AR2, HBC, ON2], [('a conta INTEIRA', None, WH, 140), ('o vencedor muda com o tempo', 'O vencedor', Y, 100)])
s02 = foto(2, CO, [('Com CNPJ, até MEI:', None, WH), ('R$ 6 mil a menos em um deles', 'paga', Y)], size=104)
s03 = foto(3, ON, [('Chevrolet Onix 1.0 manual', None, WH), ('de R$ 103.990', 0, CREAM), ('por R$ 87.790', 'e 87.790', Y)], size=101, src='Chevrolet, oferta até 5/1/2027, via O Petróleo; foto do Onix Plus')
s04 = compara(4, 'Argo e HB20: tabela e oferta', [(AR, 'Argo Drive 1.0, de R$ 98.990', 'R$ 87.990', CREAM, 'por 87.990'), (HB, 'HB20 Limited 1.0, de R$ 100.290', 'R$ 89.790', CREAM, 'por 89.790')], src='Fiat e Hyundai, dez./2026' + IL)
s05 = foto(5, PAT, [('ofertas até 5 e 6 de janeiro', 0, WH), ('estoque limitado: confirme na loja', 'Então', Y)], size=92)
s06 = barras(6, 'HB20: a versão melhor custava menos', [('Comfort', 91140, 'R$ 91.140', NAVY, 'estava'), ('Limited', 89790, 'R$ 89.790', GD, 'Mais caro')], sub='oferta para pessoa física, dez./2026', src='Hyundai, via O Petróleo', extra=('compare as versões, não só os carros', 'Às vezes'), mx=100000, x0=520)
s07 = frase(7, [('1.000 km por mês', None, Y, 150), ('em São Paulo, à vista', 'em São', CREAM, 90)])
s08 = trio(8, 'Gasolina: consumo no Inmetro', [('estrada, km por litro', ['16,3', '14,5', '15,4'], ['o Onix', 'E o', 'O HB20'], None, 120), ('cidade', ['13,5', '13,6', '13,3'], ['Na cidade'] * 3, None, 70)], src='Inmetro, PBEV 2026, gasolina' + IL, fotos=F3, ordem=T3)
s09 = barras(9, 'Gasolina por mês', [('Onix', 436, 'R$ 436', CO_, 'dá uns'), ('HB20', 450, 'R$ 450', CB, '450'), ('Argo', 456, 'R$ 456', CA, 'e 456')], src='gasolina a R$ 6,38 (ANP, São Paulo, 13 a 19/12/2026)', extra=('3 anos: só R$ 700 de diferença', 'Em três'), mx=520)
s10 = barras(10, 'Seguro por ano', [('Argo', 3107, 'R$ 3.107', CA, 'o Argo'), ('Onix', 3138, 'R$ 3.138', CO_, 'O Onix'), ('HB20', 3296, 'R$ 3.296', CB, 'E o')], sub='média de cotações, linha 2026', src='meuseguromaisbarato, via AEM Corretora', mx=3700)
s11 = foto(11, AR2, [('ponto pro Argo', 0, WH), ('mas o SEU perfil pesa mais', 'o seu', Y), ('idade, bairro e garagem', 'Idade', WH)], size=100)
s12 = barras(12, '3 primeiras revisões', [('HB20', 1954, 'R$ 1.954', CB, 0), ('Onix', 1996, 'R$ 1.996', CO_, '1.996'), ('Argo', 2026, 'R$ 2.026', CA, 'e 2.026')], src='Hyundai via AutoCidade; Chevrolet via Trocando Marcha; concessionária Azzurra Fiat; valores de 2026', extra=('R$ 72 em 3 anos: empate', 'Setenta'), mx=2300)
s13 = frase(13, [('IPVA: 4% ao ano', 0, CREAM, 110), ('R$ 9.300 a R$ 9.900', 'Dá entre', Y, 150), ('em 3 anos, nos três', 'em três', CREAM, 80)], src='São Paulo, sobre a oferta no 1º ano e a Fipe nos seguintes')
s14 = barras(14, 'Placar até aqui', [('Onix', 36571, 'R$ 36.600', CO_, 'o Onix'), ('Argo', 37101, 'R$ 37.100', CA, 'o Onix'), ('HB20', 37965, 'R$ 38.000', CB, 'o HB20')], sub='gasolina + seguro + revisão + IPVA, 3 anos', src=CT, extra=('Onix na frente, por R$ 1.400', 'A diferença'), mx=43000)
s15 = foto(15, ON2, [('a resposta seria Onix…', 0, WH), ('mas falta o maior gasto', 'E é', Y)], size=112)
s16 = foto(16, PAT, [('O maior gasto', 0, WH), ('não chega em boleto', 'E ele', WH), ('DESVALORIZAÇÃO', 'é o', R)], size=112)
s17 = frase(17, [('Tabela Fipe de dezembro', 0, CREAM, 100), ('modelo 2024 de cada um', 'um modelo', Y, 120)], src=FIPE)
s18 = trio(18, 'Quanto vale hoje um modelo 2024', [('', ['R$ 66 mil', 'R$ 66,6 mil', 'R$ 73,6 mil'], ['O Onix', 'O Argo', 'E o'], [CREAM, CREAM, GREEN], 88)], src=FIPE + ': Onix 1.0, Argo Drive 1.0, HB20 Limited 1.0' + IL, fotos=F3, ordem=T3)
s19 = frase(19, [('na loja: + R$ 2 mil', 'num carro', CREAM, 90), ('na revenda: + R$ 7 mil', 0, GREEN, 140)], src='HB20 Limited comparado ao Onix e ao Argo; ' + FIPE)
s20 = barras(20, 'Perda de valor em 3 anos', [('HB20', 16129, '−R$ 16.100', CB, 'perde 16'), ('Argo', 21362, '−R$ 21.400', CA, 'No Argo'), ('Onix', 21749, '−R$ 21.700', CO_, 'E no')], sub='preço da oferta menos a Fipe do modelo 2024', src=FIPE, extra=('R$ 5 mil de diferença', 'E no', R), mx=24000)
s21 = compara(21, 'O Onix mudou de cara', [(ONT, 'como era até 2024', 'R$ 66 mil', CREAM, 0), (ON, 'visual novo', '?', YELLOW, 'Então')], src=FIPE + '; foto do novo: Onix Plus', extra=('pode segurar melhor: ninguém sabe', 'pode segurar'))
s22 = compara(22, 'O Argo virou o antigo da loja', [(AR, 'Argo atual', 'continua', CREAM, 'O Argo'), (AX, 'Argo X', 'nova geração', YELLOW, 'uma geração')], src='Fiat; foto do Grande Panda europeu, que inspirou o Argo X', extra=('isso costuma pesar na revenda', 'Isso'))
s23 = foto(23, CO, [('E se você troca', None, WH), ('de carro TODO ANO?', 'e se', Y)], size=124)
s24 = barras(24, 'Perda em 1 ano', [('Onix', 7333, '−R$ 7.300', CO_, 'O Onix'), ('HB20', 9018, '−R$ 9.000', CB, 'O HB20'), ('Argo', 12179, '−R$ 12.200', CA, 'E o')], sub='preço da oferta menos a Fipe do modelo 2026', src=FIPE, mx=14000)
s25 = compara(25, 'A ordem vira', [(ON, 'troca todo ano', 'ONIX', YELLOW, 'Pra quem troca'), (HB, 'fica 3 anos', 'HB20', (130, 170, 255), 'Pra quem fica')])
s26 = foto(26, CO, [('O erro mais caro:', 0, WH), ('pagar a TABELA CHEIA', 'pagar', R)], size=120)
s27 = barras(27, 'Onix 1.0 zero', [('tabela', 103990, 'R$ 103.990', CA, 0), ('Fipe', 90581, 'R$ 90.600', NAVY, 'A Fipe'), ('oferta', 87790, 'R$ 87.790', GD, 0)], src=FIPE + '; Chevrolet', extra=('pela tabela: + R$ 17 mil em 3 anos', 'sobe', R), mx=115000)
s28 = foto(28, CO, [('A regra:', None, WH), ('olhe a Fipe do ZERO', 'olha', Y), ('acima dela, não feche', 'Acima', R)], size=112)
s29 = foto(29, ON2, [('Taxa zero do Onix', 0, Y), ('entrada de R$ 46.980', 'entrada', WH), ('+ 36x de R$ 1.199', 'mais 36', WH)], size=108, src='oferta Chevrolet até 5/1/2027, via O Petróleo')
s30 = barras(30, 'A “taxa zero” na ponta do lápis', [('à vista', 87790, 'R$ 87.790', GD, 0), ('somando', 90146, 'R$ 90.146', CA, 'dá 90.146')], src='entrada + 36 parcelas; CET de 3,74% ao ano', extra=('+ R$ 2.350: barato, mas não é zero', 'São 2.350'), mx=100000, x0=520)
s31 = trio(31, 'Sem essa taxa: 20% + 48 vezes', [('', ['R$ 90 mil', 'R$ 2.300', 'R$ 40 mil'], [0, '2.300', 'E quase'], [CREAM, CREAM, RED], 108)], src='conta do canal: 1,97% ao mês (Banco Central, out./2026), sem IOF e seguros', fotos=(HB, CO, PAT), ordem=('o carro', 'por mês', 'só de juros'))
s32 = barras(32, 'Juros x desvalorização', [('juros', 39900, 'R$ 40 mil', CA, 0), ('maior perda', 21749, 'R$ 21.700', NAVY, 'É mais')], src='conta do canal; ' + FIPE, extra=('a taxa importa mais que o modelo', 'a taxa'), mx=44000, x0=560)
s33 = trio(33, 'Segurança: airbags de fábrica', [('', ['6', '2', '6'], ['O HB20', 'O Argo', 'O HB20'], [GREEN, RED, GREEN], 190)], src='fichas 2026/2027 das três marcas' + IL, fotos=F3, ordem=T3)
s34 = trio(34, 'Latin NCAP', [('estrelas, de 5', ['5', '0', '3'], ['O Onix', 'O Argo', 'o HB20'], [CREAM] * 3, 104), ('ano e regra', ['2019, antiga', '2021, nova', '6 airbags, nova'], ['O Onix', 'O Argo', 'o HB20'], None, 46)], src='Latin NCAP' + IL, extra=('não dá pra comparar direto', 'Não dá'), fotos=F3, ordem=T3)
s35 = foto(35, AIR, [('Criança no banco de trás?', 0, WH), ('o Argo sai da lista', 'já tira', R)], size=112)
s36 = trio(36, 'Porta-malas', [('litros', ['303', '300', '300'], ['e de', '300', '300'], None, 130)], src='fabricantes' + IL, extra=('empate', 'Empate'), fotos=(ONT, AR2, HBT), ordem=T3)
s37 = foto(37, ONT, [('Onix: correia banhada a óleo', 'a correia', WH), ('óleo certo e revisão em dia', 'Ela exige', Y), ('cobertura: 15 anos ou 240 mil km', 'A Chevrolet', GREEN)], size=92, src='Chevrolet, cobertura estendida só da correia, via O Petróleo')
s38 = foto(38, HBC, [('HB20 Comfort com CNPJ ou MEI', 0, WH), ('R$ 83.642', 'por 83.642', Y)], size=102, src='Hyundai, venda direta, oferta até 6/1/2027')
s39 = barras(39, 'HB20 Comfort', [('tabela', 96140, 'R$ 96.140', NAVY, 0), ('com CNPJ', 83642, 'R$ 83.642', GD, 0)], src='Hyundai; ' + FIPE, extra=('perda em 3 anos: R$ 14 mil', 'a perda', GD), mx=105000, x0=560)
s40 = frase(40, [('pergunte antes:', 0, Y, 120), ('1. prazo mínimo pra revender', 'qual é', CREAM, 90), ('2. o seguro aceita a empresa?', 'e se', CREAM, 90)])
s41 = foto(41, ONT, [('Onix 2024: R$ 66 mil', 0, WH), ('uns R$ 20 mil mais barato que o zero', 'o usado', GREEN), ('com laudo e revisão carimbada', 'Com laudo', Y)], size=88, src=FIPE)
s42 = mosaico(42, [HB, ON, AR, HBT, ONT, AR2, HBC, ON2], [('O RESULTADO', None, Y, 170), ('3 anos, somando tudo', 'somando', WH, 90)])
s43 = barras(43, 'Custo total em 3 anos', [('3º Argo', 58463, 'R$ 58.500', CA, 'o Argo'), ('2º Onix', 58320, 'R$ 58.300', CO_, 'o Onix')], sub='gasolina, seguro, IPVA, revisão e desvalorização', src=CT, extra=('R$ 1.620 por mês: empate', 'Uns 1.620'), mx=66000, x0=520)
s44 = foto(44, HB, [('1º HB20 Limited', 'o HB20', WH), ('R$ 54.100', '54.100', Y), ('uns R$ 1.500 por mês', 'Uns', GREEN)], size=124, src=CT)
s45 = barras(45, 'Custo total em 3 anos', [('HB20 CNPJ', 51658, 'R$ 51.700', GD, 'cai'), ('HB20', 54094, 'R$ 54.100', CB, 0), ('Onix', 58320, 'R$ 58.300', CO_, 0), ('Argo', 58463, 'R$ 58.500', CA, 0)], src=CT, mx=66000, x0=560)
s46 = compara(46, 'Qual é o seu caso?', [(HB, '3 anos ou mais', 'HB20', (130, 170, 255), 'Vai ficar'), (ON, 'troca todo ano', 'ONIX', YELLOW, 'Troca de')])
s47 = foto(47, AR, [('Argo: só com desconto bem maior', 0, WH), ('perde na revenda e nos airbags', 'porque', R)], size=96)
s48 = foto(48, HB, [('A opinião do canal', None, Y), ('HB20 Limited, na oferta', 'Eu iria', WH), ('só tabela? um HB20 2024, com laudo', 'Se só', GREEN)], size=92)
s49 = foto(49, HBI, [('a Fipe é média', 0, WH), ('o passado não garante o futuro', 'e o passado', Y)], size=100)


def s50(t, D):
    im, d = canvas(DARK)
    big(d, (W / 2, 180), 'HB20, Onix ou Argo?', 110, YELLOW, 1, DARK)
    big(d, (W / 2, 295), 'comenta, e diz por quê', 54, CREAM, ease(t, .3, .7), DARK, w='ExtraBold')
    a = A(50, t, D, 'Se quiser')
    rrect(d, (560, 390, 1360, 840), 28, outline=mix(DARK, YELLOW, a), width=6)
    text(d, (W / 2, 615), 'Mobi, Kwid ou C3?', font(64, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    big(d, (W / 2, 930), 'inscreva-se no Brasil em Parcelas', 54, GREEN, A(50, t, D, 'Se inscreve'), DARK)
    return im


SCENES = [globals()[f's{i:02d}'] for i in range(51)]
