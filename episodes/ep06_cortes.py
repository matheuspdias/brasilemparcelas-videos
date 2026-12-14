"""Cortes verticais (1080x1920) do ep06 para YouTube Shorts."""
from episodes.ep02_cortes import VW, VH, framed, hook, cta
from engine.base import RED, YELLOW, GREEN
from episodes import ep06_scenes as S

H1 = 'O "sem juros" que tem juros'
H2 = 'Carro de R$ 75 mil por R$ 125 mil'

A = ('semjuros', H1,
     [('ep06c', 0, hook(['12x sem juros', 'tem juros,', 'sim'], YELLOW)),
      ('ep06', 6, framed(S.s06, H1)), ('ep06', 7, framed(S.s07, H1)), ('ep06', 8, framed(S.s08, H1)),
      ('ep06', 9, framed(S.s09, H1)), ('ep06c', 2, cta)])
B = ('carro', H2,
     [('ep06c', 1, hook(['R$ 75 mil', 'que viram', 'R$ 125 mil'], RED)),
      ('ep06', 10, framed(S.s10, H2)), ('ep06', 11, framed(S.s11, H2)), ('ep06', 13, framed(S.s13, H2)),
      ('ep06', 14, framed(S.s14, H2)), ('ep06', 17, framed(S.s17, H2)), ('ep06c', 2, cta)])
CORTES = [A, B]
