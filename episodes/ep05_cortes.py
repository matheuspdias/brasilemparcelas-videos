"""Cortes verticais (1080x1920) do ep05 para TikTok e Shorts."""
from episodes.ep02_cortes import VW, VH, framed, hook, cta
from engine.base import RED, YELLOW, GREEN
from episodes import ep05_scenes as S

H1 = 'Salário mínimo de 2027: R$ 1.743'
H2 = 'MEI: a guia muda em janeiro'
H3 = 'INSS acima do mínimo: fica de fora'

A = ('minimo', H1,
     [('ep05c', 0, hook(['R$ 1.743:', 'o que muda', 'de verdade'], GREEN)),
      ('ep05', 3, framed(S.s03, H1)), ('ep05', 5, framed(S.s05, H1)), ('ep05', 7, framed(S.s07, H1)),
      ('ep05', 8, framed(S.s08, H1)), ('ep05', 10, framed(S.s10, H1)), ('ep05', 11, framed(S.s11, H1)),
      ('ep05c', 3, cta)])
B = ('mei', H2,
     [('ep05c', 1, hook(['MEI:', 'sua guia muda', 'em janeiro'], YELLOW)),
      ('ep05', 12, framed(S.s12, H2)), ('ep05', 13, framed(S.s13, H2)), ('ep05', 14, framed(S.s14, H2)),
      ('ep05', 3, framed(S.s03, H2)), ('ep05c', 3, cta)])
C = ('inss', H3,
     [('ep05c', 2, hook(['Aposentado', 'acima do mínimo?', 'Presta atenção'], RED)),
      ('ep05', 7, framed(S.s07, H3)), ('ep05', 9, framed(S.s09, H3)), ('ep05', 8, framed(S.s08, H3)),
      ('ep05', 18, framed(S.s18, H3)), ('ep05c', 3, cta)])
CORTES = [A, B, C]
