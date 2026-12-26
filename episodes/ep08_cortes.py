"""Cortes verticais (1080x1920) do ep08 para YouTube Shorts."""
from episodes.ep02_cortes import VW, VH, framed, hook, cta
from engine.base import YELLOW, GREEN
from episodes import ep08_scenes as S

H1 = 'Zero ou usado?'
H2 = 'Comprar agora ou esperar?'
F = lambda i, h: ('ep08', i, framed(S.SCENES[i], h))

A = ('zerousado', H1, [('ep08c', 0, hook(['Zero: R$ 147 mil', 'Usado: R$ 159 mil', 'Qual é melhor?'], YELLOW))]
     + [F(i, H1) for i in (5, 6, 7, 8)] + [('ep08c', 2, cta)])
B = ('esperar', H2, [('ep08c', 1, hook(['Comprar agora', 'ou esperar?', 'R$ 20 mil'], GREEN))]
     + [F(i, H2) for i in (16, 17, 21, 22, 24, 25)] + [('ep08c', 2, cta)])
CORTES = [A, B]
