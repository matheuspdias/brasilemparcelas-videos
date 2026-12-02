"""Cortes verticais (1080x1920) do ep02 para TikTok e Shorts.
As cenas do vídeo longo entram inteiras num quadro 16:9 no meio da tela, com título fixo em cima e legenda embaixo;
ganchos e CTA são cenas verticais próprias."""
from PIL import Image, ImageDraw
from engine.base import font, ease, text, rrect, wrap, draw_ring, DARK, DARK2, CREAM, YELLOW, RED, GREEN, MUTED
from episodes import ep02_scenes as S

VW, VH = 1080, 1920
FW, FH = 1080, 608
FY = 640


def vcanvas(bg=DARK):
    im = Image.new('RGB', (VW, VH), bg)
    return im, ImageDraw.Draw(im)


def vbrand(d):
    draw_ring(d, (110, 150), 26)
    d.text((150, 150), 'Brasil em Parcelas', font=font(32, 'Bold'), fill=MUTED, anchor='lm')


def framed(scene, head, col=YELLOW):
    """Cena horizontal do vídeo longo dentro do vertical."""
    def f(t, D):
        im, d = vcanvas(DARK)
        vbrand(d)
        for k, ln in enumerate(wrap(head, font(68, 'DBlack'), 940)):
            text(d, (VW / 2, 330 + k * 82), ln, font(68, 'DBlack'), col if k == 0 else CREAM, anchor='mm', bg=DARK)
        fr = scene(t, D).resize((FW, FH), Image.LANCZOS)
        im.paste(fr, (0, FY))
        return im
    return f


def hook(lines_, col=YELLOW):
    def f(t, D):
        im, d = vcanvas(DARK)
        vbrand(d)
        for k, ln in enumerate(lines_):
            a = ease(t, .1 + k * .3, .5 + k * .3)
            text(d, (VW / 2, 620 + k * 125), ln, font(100, 'DBlack'), col if k == len(lines_) - 1 else CREAM,
                 anchor='mm', a=a, bg=DARK)
        return im
    return f


def cta(t, D):
    im, d = vcanvas(DARK)
    draw_ring(d, (VW / 2, 620), 190, prog=ease(t, 0, 1.0))
    a = ease(t, .4, .9)
    text(d, (VW / 2, 920), 'Brasil em Parcelas', font(92, 'DBlack'), CREAM, anchor='mm', a=a, bg=DARK)
    text(d, (VW / 2, 1020), 'vídeo completo no YouTube', font(50, 'Bold'), YELLOW, anchor='mm', a=a, bg=DARK)
    return im


H1 = 'Serviços podem ficar mais caros em janeiro'
H2 = 'Cashback: imposto de volta em 2027'
H3 = 'Imposto do pecado começa em fevereiro'

A = ('servicos', H1,
     [('ep02c', 0, hook(['Salão, academia,', 'contador...', 'mais caros?'], RED)),
      ('ep02', 12, framed(S.s12, H1)), ('ep02', 13, framed(S.s13, H1)), ('ep02', 14, framed(S.s14, H1)),
      ('ep02', 15, framed(S.s15, H1)), ('ep02', 16, framed(S.s16, H1)), ('ep02c', 3, cta)])
B = ('cashback', H2,
     [('ep02c', 1, hook(['28 milhões', 'de famílias', 'com imposto', 'de volta'], YELLOW)),
      ('ep02', 19, framed(S.s19, H2)), ('ep02', 20, framed(S.s20, H2)), ('ep02', 21, framed(S.s21, H2)),
      ('ep02c', 4, hook(['Anota aí:', 'um detalhe bobo', 'tira o seu direito'], YELLOW)),
      ('ep02', 22, framed(S.s22, H2)), ('ep02c', 3, cta)])
C = ('pecado', H3,
     [('ep02c', 2, hook(['Cerveja, refri,', 'cigarro e carro:', 'imposto novo'], RED)),
      ('ep02', 17, framed(S.s17, H3)), ('ep02', 18, framed(S.s18, H3)), ('ep02c', 3, cta)])
CORTES = [A, B, C]
