"""Cortes verticais (1080x1920) do ep07 para YouTube Shorts."""
from episodes.ep02_cortes import VW, VH, framed, hook, cta
from engine.base import YELLOW, GREEN
from episodes import ep07_scenes as S

H1 = 'Quem volta pro MEI em 2027'
H2 = 'MEI ou microempresa?'
F = lambda i, h: ('ep07', i, framed(S.SCENES[i], h))

A = ('quemvolta', H1, [('ep07c', 0, hook(['Saiu do MEI', 'em 2026?', 'Dá pra voltar'], YELLOW))]
     + [F(i, H1) for i in (8, 9, 11, 12)] + [('ep07c', 2, cta)])
B = ('conta', H2, [('ep07c', 1, hook(['MEI ou ME?', 'a diferença é', 'R$ 8.800'], GREEN))]
     + [F(i, H2) for i in (26, 27, 28, 29)] + [('ep07c', 2, cta)])
CORTES = [A, B]
