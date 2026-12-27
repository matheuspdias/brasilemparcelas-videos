"""Shorts só de carro: foto e número grande desde o primeiro quadro (sem tela vazia na abertura)."""
import json
from PIL import Image
from engine.base import font, ease, text, photo, YELLOW, RED, GREEN, CREAM, MUTED, DARK
from episodes.ep02_cortes import VW, VH, vcanvas, framed, cta
from episodes import ep06_scenes as S6, ep08_scenes as S8

PH = 780
A93 = 'Foto: Alexander-93 (CC BY-SA 4.0) · Wikimedia Commons'
MM = 'Foto: Mateusmatsuda (CC BY 4.0) · Wikimedia Commons'


def tw(ep, i, trecho):
    """Segundo em que a palavra começa."""
    for w, a, b in json.load(open(f'media/{ep}/audio/{i:03d}.words.json')):
        if w.lower().strip('.,:;?!').startswith(trecho.lower()):
            return max(a - .05, 0)
    raise SystemExit(f'sem "{trecho}" em {ep} {i}')


def cena(fotos, linhas, cred=''):
    """fotos: [(t0, caminho)]; linhas: [(t0, texto, tamanho, cor)]. t0=0 já aparece no quadro 0."""
    def f(t, D):
        im, d = vcanvas(DARK)
        p = [q for q in fotos if t >= q[0]][-1][1]
        photo(im, p, (0, 0, VW, PH), radius=0, zoom=1.10 - .10 * ease(t, 0, .45))
        d.rectangle((0, PH, VW, PH + 10), fill=YELLOW)
        if cred:
            d.text((24, PH + 24), cred, font=font(20, 'Medium'), fill=MUTED)
        tot = sum(l[2] * 1.18 for l in linhas)
        y = 1115 - tot / 2
        for t0, s, sz, col in linhas:
            a = 1 if t0 <= 0 else ease(t, t0, t0 + .22)
            fz = sz
            while font(fz, 'DBlack').getlength(s) > 1000:
                fz -= 2
            if a > 0:
                text(d, (VW / 2, y + sz * .59), s, font(fz, 'DBlack'), col, anchor='mm', a=a, bg=DARK)
            y += sz * 1.18
        return im
    return f


D1, D3 = 'media/ep01/img/dolphin_mini_1.jpg', 'media/ep01/img/dolphin_mini_3.jpg'
D0 = 'media/ep01/img/dolphin_mini_0.jpg'
SP, CO, MO = 'media/ep01/img/songplus_1.jpg', 'media/ep01/img/corolla_1.jpg', 'media/ep08/img/mobi_1.jpg'
CON = 'media/ep06/img/concessionaria.jpg'
CENA = 'media/ep08/img/cena.jpg'
_c1 = json.load(open('media/ep01/img/credits.json'))
_c8 = json.load(open('media/ep08/img/credits.json'))


def cr(c, n):
    return f"Foto: {c[n]['autor']} ({c[n]['licenca']}) · Wikimedia Commons"


W = lambda i, s: tw('ep09c', i, s)

ELETRICO = ('eletrico', '', [
    ('ep09c', 0, cena([(0, D1)], [(0, '1.000 km', 90, CREAM), (0, 'elétrico R$ 113', 125, GREEN),
                                  (0, 'gasolina R$ 659', 125, RED)], A93)),
    ('ep09c', 1, cena([(0, D3)], [(0, 'Dolphin Mini, em casa', 84, GREEN), (W(1, 'compacto'), 'x compacto a gasolina', 84, RED),
                                  (W(1, '10'), '10 km por litro, a R$ 6,59', 62, CREAM)], A93)),
    ('ep09c', 2, cena([(0, D0)], [(0, '1.000 km por mês', 80, CREAM), (W(2, '546'), '− R$ 546/mês', 140, YELLOW),
                                  (W(2, 'ano'), '+ de R$ 6.500/ano', 110, GREEN)], A93)),
    ('ep09c', 3, cena([(0, D3)], [(0, 'em casa: R$ 113', 100, GREEN), (W(3, '130'), 'com a perda: R$ 130', 100, YELLOW),
                                  (W(3, '270'), 'na rua: R$ 270', 100, RED)], A93)),
    ('ep09c', 4, cena([(0, D1)], [(0, 'E o preço do carro?', 84, CREAM), (W(4, '30'), 'R$ 30 mil a mais', 120, RED),
                                  (W(4, 'quatro'), '4 anos e meio p/ empatar', 90, YELLOW)], A93)),
    ('ep09c', 5, cena([(0, D0)], [(0, 'Você trocaria?', 140, YELLOW), (0, 'comenta aqui', 80, CREAM)], A93))])

CHINES = ('chines', '', [
    ('ep09c', 6, cena([(0, SP)], [(0, 'Quase 1 em 4', 150, YELLOW), (0, 'já é chinês', 130, CREAM)], cr(_c1, 'songplus_1.jpg'))),
    ('ep09c', 7, cena([(0, D1)], [(0, 'nov. 2025: 9,9%', 105, CREAM), (W(7, '23'), 'nov. 2026: 23,8%', 120, YELLOW),
                                  (W(7, '23'), 'carros leves novos (2026: 1ª quinzena)', 44, MUTED)], A93)),
    ('ep09c', 8, cena([(0, CON), (W(8, 'seu'), CON)], [(0, 'Zero mais barato', 115, GREEN),
                                  (W(8, 'usado'), 'usado mais barato', 115, RED)])),
    ('ep09c', 9, cena([(0, CO)], [(0, 'seminovos até 3 anos', 72, CREAM), (W(9, '9'), '− 9,3%', 150, RED),
                                  (W(9, 'corolla'), 'Corolla 2025: − 21%', 100, YELLOW)], cr(_c1, 'corolla_1.jpg'))),
    ('ep09c', 10, cena([(0, CON)], [(0, 'Comprar: negocie', 105, GREEN), (W(10, 'vender'), 'Vender: 3 propostas', 105, YELLOW)])),
    ('ep09c', 11, cena([(0, D3)], [(0, 'Compraria', 140, CREAM), (0, 'um chinês?', 150, YELLOW)], A93))])

H2, H6 = 'Comprar agora ou esperar?', 'O carro de R$ 125 mil'
ESPERAR = ('esperar', H2, [
    ('ep08c', 1, cena([(0, CENA)], [(0, 'Comprar AGORA', 115, CREAM), (0, 'ou ESPERAR?', 125, YELLOW),
                                   (0, '+ de R$ 20 mil', 130, GREEN)]))]
    + [('ep08', i, framed(S8.SCENES[i], H2)) for i in (16, 17, 21, 22, 24, 25)] + [('ep08c', 2, cta)])
CARRO = ('carro', H6, [
    ('ep06c', 1, cena([(0, CON)], [(0, 'R$ 75 mil', 140, GREEN), (0, 'vira', 70, CREAM), (0, 'R$ 125 mil', 160, RED)]))]
    + [('ep06', i, framed(getattr(S6, f's{i}'), H6)) for i in (10, 11, 13, 14, 17)] + [('ep06c', 2, cta)])
CORTES = [ESPERAR, CARRO, ELETRICO, CHINES]
