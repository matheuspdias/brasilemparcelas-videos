"""Cortes verticais (1080x1920) do ep03 para TikTok e Shorts, no mesmo formato do ep02."""
from episodes.ep02_cortes import VW, VH, framed, hook, cta
from engine.base import RED, YELLOW, GREEN
from episodes import ep03_scenes as S

H1 = 'IPVA: à vista ou parcelado?'
H2 = 'Pagar só o mínimo da fatura?'
H3 = 'A ordem certa pra usar o 13º'

A = ('avista', H1,
     [('ep03c', 0, hook(['IPVA à vista', 'ou parcelado?', 'Fiz a conta'], YELLOW)),
      ('ep03', 8, framed(S.s08, H1)), ('ep03', 9, framed(S.s09, H1)), ('ep03', 12, framed(S.s12, H1)),
      ('ep03', 13, framed(S.s13, H1)), ('ep03', 14, framed(S.s14, H1)), ('ep03c', 3, cta)])
B = ('rotativo', H2,
     [('ep03c', 1, hook(['Vai pagar', 'só o mínimo', 'da fatura?'], RED)),
      ('ep03', 18, framed(S.s18, H2)), ('ep03', 20, framed(S.s20, H2)), ('ep03', 21, framed(S.s21, H2)),
      ('ep03', 22, framed(S.s22, H2)), ('ep03', 19, framed(S.s19, H2)), ('ep03', 23, framed(S.s23, H2)),
      ('ep03c', 3, cta)])
C = ('ordem13', H3,
     [('ep03c', 2, hook(['Seu 13º', 'cai até', 'sexta, dia 18'], GREEN)),
      ('ep03', 24, framed(S.s24, H3)), ('ep03', 25, framed(S.s25, H3)), ('ep03', 26, framed(S.s26, H3)),
      ('ep03', 27, framed(S.s27, H3)), ('ep03', 28, framed(S.s28, H3)), ('ep03', 29, framed(S.s29, H3)),
      ('ep03c', 3, cta)])
CORTES = [A, B, C]
