"""Cortes verticais (1080x1920) do ep04 para TikTok e Shorts."""
from episodes.ep02_cortes import VW, VH, framed, hook, cta
from engine.base import RED, YELLOW, GREEN
from episodes import ep04_scenes as S

H1 = 'PIS esquecido: prazo até 28/12'
H2 = 'Dinheiro esquecido no banco'
H3 = 'Golpe do PIS e do dinheiro esquecido'

A = ('pis', H1,
     [('ep04c', 0, hook(['R$ 304 milhões', 'do PIS parados', 'até dia 28'], YELLOW)),
      ('ep04', 4, framed(S.s04, H1)), ('ep04', 5, framed(S.s05, H1)), ('ep04', 8, framed(S.s08, H1)),
      ('ep04', 13, framed(S.s13, H1)), ('ep04', 14, framed(S.s14, H1)), ('ep04', 15, framed(S.s15, H1)),
      ('ep04c', 3, cta)])
B = ('valores', H2,
     [('ep04c', 1, hook(['R$ 6 bilhões', 'esquecidos', 'em bancos'], GREEN)),
      ('ep04', 17, framed(S.s17, H2)), ('ep04', 18, framed(S.s18, H2)), ('ep04', 19, framed(S.s19, H2)),
      ('ep04', 20, framed(S.s20, H2)), ('ep04c', 3, cta)])
C = ('golpe', H3,
     [('ep04c', 2, hook(['Recebeu', 'mensagem do', 'PIS? Cuidado'], RED)),
      ('ep04', 20, framed(S.s20, H3)), ('ep04', 21, framed(S.s21, H3)), ('ep04', 12, framed(S.s12, H3)),
      ('ep04', 13, framed(S.s13, H3)), ('ep04', 15, framed(S.s15, H3)), ('ep04c', 3, cta)])
CORTES = [A, B, C]
