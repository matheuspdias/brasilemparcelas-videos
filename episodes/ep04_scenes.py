"""Ep04 — Dinheiro esquecido: abono do PIS (prazo 28/12) e Valores a Receber. Uma cena por fala."""
import os
from engine.base import *
from episodes.ep02_scenes import chip, up
from episodes.ep03_scenes import card, title, brl, WHITE

CAIXA = (0, 92, 169)
BB = (250, 214, 0)


def phone(d, x, y, w, h, c, bg, screen=WHITE):
    rrect(d, (x, y, x + w, y + h), 40, fill=mix(bg, (30, 30, 34), c))
    rrect(d, (x + 18, y + 50, x + w - 18, y + h - 40), 18, fill=mix(bg, screen, c))
    rrect(d, (x + w / 2 - 40, y + 20, x + w / 2 + 40, y + 32), 6, fill=mix(bg, (70, 70, 74), c))


def cal28(d, x, y, c, bg):
    rrect(d, (x, y, x + 360, y + 400), 32, fill=mix(bg, CREAM, c))
    rrect(d, (x, y, x + 360, y + 100), 32, fill=mix(bg, RED, c))
    d.rectangle((x, y + 70, x + 360, y + 100), fill=mix(bg, RED, c))
    text(d, (x + 180, y + 52), 'DEZEMBRO', font(40, 'DBlack'), CREAM, anchor='mm', a=c, bg=RED)
    text(d, (x + 180, y + 250), '28', font(190, 'DBlack'), INK, anchor='mm', a=c, bg=CREAM)


# ---------------- 1. gancho ----------------

def s00(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    v = 304.8 * ease(t, .2, D * .45)
    text(d, (180, 250), 'parados no abono do PIS/Pasep', font(46, 'Bold'), MUTED, a=a, bg=DARK)
    text(d, (170, 400), 'R$ ' + number(v) + ' mi', font(170, 'DBlack'), YELLOW, anchor='lm', a=a, bg=DARK)
    c = ease(t, D * .5, D * .5 + .5)
    cal28(d, 1380, 360, c, DARK)
    text(d, (1560, 820), 'prazo final', font(44, 'Bold'), CREAM, anchor='mm', a=c, bg=DARK)
    e = ease(t, D * .78, D * .78 + .4)
    text(d, (180, 640), 'depois disso, sem data pra voltar', font(52, 'ExtraBold'), RED, a=e, bg=DARK)
    source(d, 'Ministério do Trabalho, 16/11/2026')
    brand(d)
    return im


def s01(t, D):
    im, d = canvas(CREAM)
    title(d, 'Dois dinheiros esquecidos', CREAM, ease(t, 0, .4))
    items = [('Abono do PIS/Pasep', 'R$ 304,8 milhões', 'prazo: 28/12', RED, .05),
             ('Valores a Receber (BC)', 'R$ 6 bilhões', 'em bancos e consórcios', GREEN_D, .3)]
    for i, (h, big, sub, col, f0) in enumerate(items):
        c = ease(t, D * f0, D * f0 + .45)
        x0 = 160 + i * 820
        card(d, (x0, 260, x0 + 780, 760), CREAM, c)
        text(d, (x0 + 390, 340), h, font(48, 'ExtraBold'), INK, anchor='mm', a=c, bg=WHITE)
        text(d, (x0 + 390, 500), big, font(74, 'DBlack'), col, anchor='mm', a=c, bg=WHITE)
        text(d, (x0 + 390, 640), sub, font(40, 'Bold'), MUTED_L, anchor='mm', a=c, bg=WHITE)
    e = ease(t, D * .7, D * .7 + .4)
    rrect(d, (560, 840, 1360, 940), 50, fill=mix(CREAM, DARK, e))
    text(d, (W / 2, 890), 'como descobrir em 2 minutos', font(48, 'DBlack'), YELLOW, anchor='mm', a=e, bg=DARK)
    return im


# ---------------- 2. o que é ----------------

def s02(t, D):
    im, d = canvas(DARK)
    title(d, 'O que é o abono salarial', DARK, ease(t, 0, .4), sub='até 1 salário mínimo por ano, pra quem ganhou pouco com carteira assinada')
    cards = [('PIS', 'empresa privada', 'paga pela Caixa', CAIXA, .35), ('Pasep', 'servidor público', 'paga pelo Banco do Brasil', BB, .65)]
    for i, (h, s1, s2, col, f0) in enumerate(cards):
        c = ease(t, D * f0, D * f0 + .45)
        x0 = 200 + i * 800
        card(d, (x0, 330, x0 + 720, 860), DARK, c, fill=DARK2, outline=False)
        rrect(d, (x0, 330 + 20 * (1 - c), x0 + 720, 480 + 20 * (1 - c)), 32, fill=mix(DARK, col, c))
        d.rectangle((x0, 440 + 20 * (1 - c), x0 + 720, 480 + 20 * (1 - c)), fill=mix(DARK, col, c))
        text(d, (x0 + 360, 405), h, font(90, 'DBlack'), CREAM if col == CAIXA else INK, anchor='mm', a=c, bg=col)
        text(d, (x0 + 360, 600), s1, font(56, 'ExtraBold'), CREAM, anchor='mm', a=c, bg=DARK2)
        text(d, (x0 + 360, 720), s2, font(44, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK2)
    return im


def s03(t, D):
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    for i, (yr, lab, col, f0) in enumerate([('2024', 'você trabalhou', INK, .05), ('2026', 'você recebe', GREEN_D, .3)]):
        c = ease(t, D * f0, D * f0 + .45)
        x0 = 260 + i * 820
        card(d, (x0, 260, x0 + 580, 700), CREAM, c)
        text(d, (x0 + 290, 420), yr, font(180, 'DBlack'), col, anchor='mm', a=c, bg=WHITE)
        text(d, (x0 + 290, 600), lab, font(52, 'ExtraBold'), INK, anchor='mm', a=c, bg=WHITE)
    arrow(d, (880, 480), (1060, 480), GREEN_D, width=16, head=44, prog=ease(t, D * .25, D * .25 + .5))
    e = ease(t, D * .55, D * .55 + .4)
    text(d, (W / 2, 830), 'a pergunta certa: trabalhou de carteira assinada em 2024?', font(48, 'ExtraBold'), RED, anchor='mm', a=e, bg=CREAM)
    return im


# ---------------- 3. quem tem direito ----------------

RULES = [('Inscrito no PIS/Pasep há 5 anos ou mais', ''), ('Trabalhou 30 dias ou mais em 2024', 'com carteira assinada'),
         ('Ganhou até R$ 2.765,93 por mês', 'em média, em 2024'), ('Dados informados certo pela empresa', 'na Rais ou no eSocial')]


def rules(t, D, upto, f0s, hl=None):
    im, d = canvas(DARK)
    title(d, 'Quem tem direito: as 4 regras', DARK, ease(t, 0, .4), sub='precisa cumprir todas ao mesmo tempo')
    for i, (s, sub) in enumerate(RULES):
        if i >= upto:
            break
        c = ease(t, f0s[i], f0s[i] + .4)
        y = 270 + i * 185
        on = hl is None or hl == i
        fill = DARK2 if on else (22, 50, 38)
        card(d, (140, y, 1780, y + 160), DARK, c, fill=fill, outline=False)
        d.ellipse((180, y + 35, 270, y + 125), fill=mix(fill, GREEN if on else MUTED, c))
        text(d, (225, y + 80), str(i + 1), font(50, 'DBlack'), DARK, anchor='mm', a=c, bg=GREEN if on else MUTED)
        text(d, (320, y + (60 if sub else 80)), s, font(52, 'ExtraBold'), CREAM if on else MUTED, anchor='lm', a=c, bg=fill)
        if sub:
            text(d, (320, y + 118), sub, font(36, 'Medium'), MUTED, anchor='lm', a=c, bg=fill)
    return im, d


def s04(t, D):
    im, d = rules(t, D, 0, [])
    c = ease(t, .2, .6)
    for i in range(4):
        d.ellipse((610 + i * 190, 520, 760 + i * 190, 670), fill=mix(DARK, GREEN, ease(t, .2 + i * .15, .5 + i * .15)))
        text(d, (685 + i * 190, 595), str(i + 1), font(70, 'DBlack'), DARK, anchor='mm', a=c, bg=GREEN)
    return im


def s05(t, D):
    im, d = rules(t, D, 4, [D * f for f in (.02, .2, .42, .68)])
    source(d, 'MTE; teto de renda via NSC Total')
    return im


def s06(t, D):
    im, d = rules(t, D, 4, [0, 0, 0, 0], hl=3)
    e = ease(t, D * .45, D * .45 + .4)
    rrect(d, (1100, 120, 1780, 220), 40, fill=mix(DARK, YELLOW, e))
    text(d, (1440, 170), 'erro da empresa: ela que corrige', font(38, 'DBlack'), DARK, anchor='mm', a=e, bg=YELLOW)
    return im


# ---------------- 4. quanto ----------------

def s07(t, D):
    im, d = canvas(CREAM)
    title(d, 'Quanto você recebe', CREAM, ease(t, 0, .4), sub='cada mês trabalhado em 2024 = 1/12 do salário mínimo')
    for m in range(12):
        c = ease(t, .4 + m * D * .04, .7 + m * D * .04)
        x = 160 + m * 135
        rrect(d, (x, 420, x + 115, 720), 18, fill=mix(CREAM, GREEN_D, c))
        text(d, (x + 57, 760), f'{m + 1}', font(36, 'Bold'), MUTED_L, anchor='mm', a=c, bg=CREAM)
    text(d, (W / 2, 850), 'meses trabalhados em 2024', font(40, 'Bold'), INK, anchor='mm', a=ease(t, .6, 1), bg=CREAM)
    return im


def s08(t, D):
    im, d = canvas(DARK)
    title(d, 'Valor do abono 2026', DARK, ease(t, 0, .4))
    base = 860
    for i, (m, v, f0) in enumerate([(1, 136, .05), (6, 810, .3), (12, 1621, .6)]):
        c = ease(t, D * f0, D * f0 + .6)
        x0 = 300 + i * 480
        h = 520 * v / 1621 * c
        rrect(d, (x0, base - h, x0 + 340, base), 24, fill=GREEN if i == 2 else (60, 150, 100))
        text(d, (x0 + 170, base - h - 60), brl(v * c), font(70, 'DBlack'), CREAM, anchor='mm', a=ease(t, D * f0, D * f0 + .3), bg=DARK)
        text(d, (x0 + 170, base + 50), f'{m} {"mês" if m == 1 else "meses"}', font(42, 'Bold'), MUTED, anchor='mm', a=ease(t, D * f0, D * f0 + .3), bg=DARK)
    source(d, 'Salário mínimo de 2026: R$ 1.621')
    return im


# ---------------- 5. quanto está parado ----------------

def s09(t, D):
    im, d = canvas(CREAM)
    title(d, 'Abono 2026 já pago (até 9/11)', CREAM, ease(t, 0, .4))
    c = ease(t, .3, 1.5)
    rrect(d, (160, 360, 1760, 480), 30, fill=LINE)
    rrect(d, (160, 360, 160 + 1600 * .9897 * c, 480), 30, fill=GREEN_D)
    text(d, (W / 2, 420), f'{98.97 * c:.2f}%'.replace('.', ','), font(64, 'DBlack'), CREAM, anchor='mm', a=c, bg=GREEN_D)
    for i, (big, lab, f0) in enumerate([('26,5 mi', 'benefícios pagos', .3), ('R$ 33,1 bi', 'em pagamentos', .5)]):
        b = ease(t, D * f0, D * f0 + .4)
        cx = 560 + i * 800
        text(d, (cx, 640), big, font(110, 'DBlack'), INK, anchor='mm', a=b, bg=CREAM)
        text(d, (cx, 750), lab, font(44, 'Bold'), MUTED_L, anchor='mm', a=b, bg=CREAM)
    source(d, 'Ministério do Trabalho, via Agência Gov', bg=CREAM)
    return im


def s10(t, D):
    im, d = canvas(DARK)
    text(d, (W / 2, 180), 'ainda não sacaram', font(52, 'Bold'), MUTED, anchor='mm', a=ease(t, 0, .4), bg=DARK)
    for i, (big, lab, col, f0) in enumerate([('276.831', 'trabalhadores', CREAM, .05), ('R$ 304,8 mi', 'parados', YELLOW, .35)]):
        c = ease(t, D * f0, D * f0 + .5)
        cx = 520 + i * 880
        text(d, (cx, 470), big, font(140, 'DBlack'), col, anchor='mm', a=c, bg=DARK)
        text(d, (cx, 600), lab, font(48, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK)
    e = ease(t, D * .7, D * .7 + .4)
    rrect(d, (560, 760, 1360, 870), 50, fill=mix(DARK, GREEN, e))
    text(d, (W / 2, 815), 'média: mais de R$ 1.000 por pessoa', font(46, 'DBlack'), DARK, anchor='mm', a=e, bg=GREEN)
    source(d, 'Ministério do Trabalho, 16/11/2026')
    return im


def s11(t, D):
    im, d = canvas(CREAM)
    title(d, 'Por que tanta gente não saca?', CREAM, ease(t, 0, .4))
    rows = ['Não sabe que tem direito', 'Trocou de banco', 'Perdeu o acesso ao aplicativo', 'Trabalhou poucos meses em 2024']
    for i, s in enumerate(rows):
        c = ease(t, D * (.08 + i * .18), D * (.08 + i * .18) + .4)
        y = 290 + i * 165
        card(d, (160, y, 1760, y + 135), CREAM, c)
        text(d, (230, y + 68), '?', font(70, 'DBlack'), RED, anchor='mm', a=c, bg=WHITE)
        text(d, (300, y + 68), s, font(54, 'ExtraBold'), INK, anchor='lm', a=c, bg=WHITE)
    return im


# ---------------- 6. consultar e sacar ----------------

def ways(t, D, hl):
    im, d = canvas(DARK)
    title(d, 'Como consultar: 3 caminhos grátis', DARK, ease(t, 0, .4))
    w = [('Carteira de Trabalho Digital', 'Benefícios → Abono Salarial'), ('Portal gov.br', 'com a sua conta gov.br'), ('Telefone 158', 'Alô Trabalho')]
    for i, (h, s) in enumerate(w):
        c = ease(t, .2 + i * D * .12, .6 + i * D * .12) if hl is None else 1
        x0 = 140 + i * 560
        on = hl is None or hl == i
        fill = DARK2 if on else (22, 50, 38)
        card(d, (x0, 260, x0 + 520, 880), DARK, c, fill=fill, outline=False)
        if i == 0:
            phone(d, x0 + 170, 300, 180, 320, c, fill)
            rrect(d, (x0 + 200, 400, x0 + 320, 460), 12, fill=mix(WHITE, GREEN_D, c))
            text(d, (x0 + 260, 430), 'ABONO', font(24, 'DBlack'), CREAM, anchor='mm', a=c, bg=GREEN_D)
        elif i == 1:
            text(d, (x0 + 260, 460), 'gov.br', font(110, 'DBlack'), (90, 150, 230), anchor='mm', a=c, bg=fill)
        else:
            text(d, (x0 + 260, 460), '158', font(170, 'DBlack'), YELLOW, anchor='mm', a=c, bg=fill)
        text(d, (x0 + 260, 700), h, font(38 if len(h) > 20 else 46, 'ExtraBold'), CREAM if on else MUTED, anchor='mm', a=c, bg=fill)
        text(d, (x0 + 260, 770), s, font(32, 'Medium'), MUTED, anchor='mm', a=c, bg=fill)
    return im, d


def s12(t, D):
    im, d = ways(t, D, None)
    return im


def s13(t, D):
    seg = D / 3
    hl = 0 if t < seg * 1.4 else (1 if t < seg * 2.1 else 2)
    im, d = ways(t, D, hl)
    return im


def s14(t, D):
    im, d = canvas(CREAM)
    title(d, 'Onde o dinheiro cai', CREAM, ease(t, 0, .4))
    rows = [('Tem conta na Caixa', 'cai direto na conta', CAIXA, .05), ('Não tem conta na Caixa', 'poupança digital no Caixa Tem', CAIXA, .35),
            ('Servidor público (Pasep)', 'Banco do Brasil', BB, .65)]
    for i, (h, s, col, f0) in enumerate(rows):
        c = ease(t, D * f0, D * f0 + .45)
        y = 270 + i * 220
        card(d, (160, y, 1760, y + 190), CREAM, c)
        rrect(d, (160, y + 20 * (1 - c), 190, y + 190 + 20 * (1 - c)), 10, fill=mix(CREAM, col, c))
        text(d, (240, y + 70), h, font(50, 'ExtraBold'), INK, anchor='lm', a=c, bg=WHITE)
        text(d, (240, y + 135), s, font(40, 'Bold'), MUTED_L, anchor='lm', a=c, bg=WHITE)
    source(d, 'MTE e Caixa, via O Povo', bg=CREAM)
    return im


def s15(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .4)
    text(d, (140, 150), 'Tem direito, mas o dinheiro não aparece?', font(60, 'DBlack'), CREAM, a=a, bg=DARK)
    c = ease(t, D * .25, D * .25 + .5)
    rrect(d, (200, 320, 900, 760), 40, fill=mix(DARK, YELLOW, c))
    text(d, (550, 450), 'ligue no', font(56, 'Bold'), DARK, anchor='mm', a=c, bg=YELLOW)
    text(d, (550, 600), '158', font(200, 'DBlack'), DARK, anchor='mm', a=c, bg=YELLOW)
    e = ease(t, D * .5, D * .5 + .5)
    cal28(d, 1180, 320, e, DARK)
    text(d, (1360, 800), 'depois: só com nova convocação', font(38, 'Bold'), RED, anchor='mm', a=ease(t, D * .7, D * .7 + .4), bg=DARK)
    return im


# ---------------- 7. valores a receber ----------------

def s16(t, D):
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    text(d, (W / 2, 380), 'O outro dinheiro esquecido', font(60, 'Bold'), MUTED_L, anchor='mm', a=a, bg=CREAM)
    text(d, (W / 2, 520), 'Valores a Receber', font(130, 'DBlack'), GREEN_D, anchor='mm', a=ease(t, .3, .7), bg=CREAM)
    text(d, (W / 2, 650), 'Banco Central', font(56, 'ExtraBold'), INK, anchor='mm', a=ease(t, .5, .9), bg=CREAM)
    return im


def s17(t, D):
    im, d = canvas(DARK)
    title(d, 'O que fica esquecido', DARK, ease(t, 0, .4))
    rows = ['Conta encerrada com saldo', 'Tarifa cobrada a mais', 'Cota de consórcio']
    for i, s in enumerate(rows):
        c = ease(t, .3 + i * D * .1, .6 + i * D * .1)
        chip(d, (160, 270 + i * 130), s, font(48, 'ExtraBold'), CREAM, DARK2, c, DARK, pad=(40, 22))
    e = ease(t, D * .6, D * .6 + .5)
    card(d, (1100, 260, 1780, 760), DARK, e, fill=DARK2, outline=False)
    text(d, (1440, 400), 'R$ 6 bi', font(140, 'DBlack'), YELLOW, anchor='mm', a=e, bg=DARK2)
    text(d, (1440, 540), 'esperando resgate', font(42, 'Bold'), CREAM, anchor='mm', a=e, bg=DARK2)
    text(d, (1440, 640), '+ de 24 milhões de pessoas', font(38, 'SemiBold'), MUTED, anchor='mm', a=e, bg=DARK2)
    source(d, 'Banco Central, via TNH1')
    return im


def s18(t, D):
    im, d = canvas(CREAM)
    title(d, 'Quanto costuma ser', CREAM, ease(t, 0, .4))
    c = ease(t, .3, 1.5)
    box = (240, 260, 820, 840)
    d.ellipse(box, fill=LINE)
    d.pieslice(box, -90, -90 + 360 * .70 * c, fill=MUTED_L)
    text(d, (530, 550), '70%', font(110, 'DBlack'), CREAM, anchor='mm', a=c, bg=MUTED_L)
    text(d, (530, 900), 'até R$ 10', font(48, 'ExtraBold'), INK, anchor='mm', a=c, bg=CREAM)
    e = ease(t, D * .45, D * .45 + .5)
    card(d, (1000, 360, 1720, 740), CREAM, e)
    text(d, (1360, 470), '~3 milhões', font(100, 'DBlack'), GREEN_D, anchor='mm', a=e, bg=WHITE)
    text(d, (1360, 590), 'de pessoas têm', font(42, 'Bold'), INK, anchor='mm', a=e, bg=WHITE)
    text(d, (1360, 650), 'mais de R$ 100', font(52, 'DBlack'), INK, anchor='mm', a=e, bg=WHITE)
    source(d, 'Banco Central, via Agência Brasil', bg=CREAM)
    return im


def s19(t, D):
    im, d = canvas(DARK)
    title(d, 'Como consultar', DARK, ease(t, 0, .4))
    c = ease(t, .2, .7)
    phone(d, 220, 200, 420, 760, c, DARK)
    text(d, (430, 340), 'Valores a Receber', font(34, 'DBlack'), INK, anchor='mm', a=c, bg=WHITE)
    rrect(d, (270, 420, 590, 500), 14, fill=mix(WHITE, LINE, c))
    text(d, (290, 460), 'CPF: 000.000.000-00', font(26, 'Bold'), MUTED_L, anchor='lm', a=c, bg=LINE)
    b = ease(t, D * .7, D * .7 + .4)
    rrect(d, (270, 560, 590, 650), 45, fill=mix(WHITE, GREEN_D, b))
    text(d, (430, 605), 'Pedir por Pix', font(34, 'DBlack'), CREAM, anchor='mm', a=b, bg=GREEN_D)
    steps = [('1', 'valoresareceber.bcb.gov.br', .1), ('2', 'entrar com a conta gov.br', .35), ('3', 'conferir o CPF', .5), ('4', 'pedir a devolução por Pix', .7)]
    for i, (n, s, f0) in enumerate(steps):
        e = ease(t, D * f0, D * f0 + .4)
        y = 280 + i * 160
        d.ellipse((780, y, 870, y + 90), fill=mix(DARK, GREEN, e))
        text(d, (825, y + 45), n, font(48, 'DBlack'), DARK, anchor='mm', a=e, bg=GREEN)
        text(d, (910, y + 45), s, font(46 if i else 42, 'ExtraBold'), CREAM, anchor='lm', a=e, bg=DARK)
    return im


# ---------------- 8. golpe ----------------

def s20(t, D):
    im, d = canvas(DARK)
    title(d, 'Cuidado: é alvo de golpe', DARK, ease(t, 0, .4), col=RED)
    c = ease(t, .2, .7)
    phone(d, 220, 230, 420, 740, c, DARK)
    rrect(d, (260, 340, 600, 560), 20, fill=mix(WHITE, (230, 234, 238), c))
    text(d, (280, 380), 'SMS', font(26, 'Bold'), MUTED_L, anchor='lm', a=c, bg=(230, 234, 238))
    for k, ln in enumerate(['Seu PIS foi liberado!', 'Saque agora:', 'bit.ly/pis-agora']):
        text(d, (280, 430 + k * 40), ln, font(28, 'Bold'), INK if k < 2 else (40, 90, 200), anchor='lm', a=c, bg=(230, 234, 238))
    x = ease(t, D * .3, D * .3 + .4)
    if x > 0:
        cross(d, (430, 680), 90 * x, RED, width=24)
    rows = ['BC não manda SMS nem WhatsApp com link', 'O governo não cobra taxa pra liberar abono', 'Pediu pagamento, senha ou código? É golpe']
    for i, s in enumerate(rows):
        e = ease(t, D * (.25 + i * .2), D * (.25 + i * .2) + .4)
        y = 300 + i * 200
        card(d, (760, y, 1780, y + 160), DARK, e, fill=DARK2, outline=False)
        text(d, (800, y + 80), s, font(42, 'ExtraBold'), CREAM if i < 2 else YELLOW, anchor='lm', a=e, bg=DARK2)
    source(d, 'Orientação do Banco Central, via Band')
    return im


def s21(t, D):
    im, d = canvas(CREAM)
    title(d, 'Só pelos canais oficiais', CREAM, ease(t, 0, .4))
    chans = ['Carteira de Trabalho Digital', 'gov.br', 'Telefone 158', 'Site do Banco Central', 'App do seu banco']
    for i, s in enumerate(chans):
        c = ease(t, .3 + i * D * .12, .6 + i * D * .12)
        y = 270 + i * 140
        if c > .3:
            check(d, (220, y + 50), 30, GREEN_D, width=10)
        text(d, (290, y + 50), s, font(56, 'ExtraBold'), INK, anchor='lm', a=c, bg=CREAM)
    return im


# ---------------- 9. abono encolhendo ----------------

def s22(t, D):
    im, d = canvas(DARK)
    title(d, 'O abono está encolhendo', DARK, ease(t, 0, .4), sub='limite de renda pra ter direito')
    pts = [('até 2025', '2 salários mínimos', 2.0, .1), ('2026', 'corrigido só pela inflação', 1.75, .4), ('2035', '1,5 salário mínimo', 1.5, .7)]
    base = 860
    for i, (yr, lab, v, f0) in enumerate(pts):
        c = ease(t, D * f0, D * f0 + .5)
        x0 = 260 + i * 520
        h = 460 * v / 2 * c
        rrect(d, (x0, base - h, x0 + 360, base), 24, fill=(GREEN, YELLOW, RED)[i])
        text(d, (x0 + 180, base - h - 50), yr, font(56, 'DBlack'), CREAM, anchor='mm', a=c, bg=DARK)
        text(d, (x0 + 180, base + 50), lab, font(34, 'Bold'), MUTED, anchor='mm', a=c, bg=DARK)
    source(d, 'IstoÉ e O Povo')
    return im


def s23(t, D):
    im, d = canvas(CREAM)
    a = ease(t, 0, .4)
    text(d, (W / 2, 420), 'a cada ano, menos gente recebe', font(78, 'DBlack'), INK, anchor='mm', a=a, bg=CREAM)
    c = ease(t, D * .4, D * .4 + .5)
    rrect(d, (460, 540, 1460, 680), 50, fill=mix(CREAM, GREEN_D, c))
    text(d, (W / 2, 610), 'tem direito agora? garanta', font(64, 'DBlack'), CREAM, anchor='mm', a=c, bg=GREEN_D)
    return im


# ---------------- 10. resumo, opinião, CTA ----------------

def s24(t, D):
    im, d = canvas(DARK)
    text(d, (W / 2, 110), 'Resumindo', font(70, 'DBlack'), CREAM, anchor='mm', a=ease(t, 0, .4), bg=DARK)
    cards = [('Até R$ 1.621', 'abono do PIS/Pasep 2026', GREEN), ('Trabalhou em 2024', 'com carteira, até R$ 2.765/mês', CREAM),
             ('Prazo: 28/12', 'depois, só com convocação', RED), ('Valores a Receber', 'consulte no site do BC', YELLOW)]
    for i, (h, s, col) in enumerate(cards):
        t0 = D * (.05 + i * .2)
        c = ease(t, t0, t0 + .45)
        x0, y0 = 140 + (i % 2) * 830, 220 + (i // 2) * 380
        card(d, (x0, y0, x0 + 790, y0 + 340), DARK, c, fill=DARK2, outline=False)
        text(d, (x0 + 60, y0 + 120), h, font(64, 'DBlack'), col, anchor='lm', a=c, bg=DARK2)
        text(d, (x0 + 60, y0 + 230), s, font(40, 'SemiBold'), CREAM, anchor='lm', a=c, bg=DARK2)
    return im


def s25(t, D):
    im, d = canvas(CREAM)
    text(d, (140, 120), 'A opinião do canal', font(44, 'Bold'), MUTED_L, a=ease(t, 0, .4), bg=CREAM)
    text(d, (140, 200), 'R$ 304 milhões parados não são falta de dinheiro.', font(56, 'DBlack'), INK, a=ease(t, .2, .6), bg=CREAM)
    text(d, (140, 280), 'São falta de informação.', font(56, 'DBlack'), RED, a=ease(t, D * .12, D * .12 + .5), bg=CREAM)
    c = ease(t, D * .45, D * .45 + .5)
    card(d, (140, 400, 1780, 760), CREAM, c)
    text(d, (W / 2, 490), 'Manda esse vídeo pra quem trabalhou', font(54, 'DBlack'), INK, anchor='mm', a=c, bg=WHITE)
    text(d, (W / 2, 560), 'de carteira assinada em 2024', font(54, 'DBlack'), INK, anchor='mm', a=c, bg=WHITE)
    f = font(42, 'Bold')
    x = 520
    for i, s in enumerate(['pai', 'mãe', 'amigo que trocou de emprego']):
        b = ease(t, D * (.55 + i * .08), D * (.55 + i * .08) + .3)
        x = chip(d, (x, 640), s, f, CREAM, GREEN_D, b, WHITE, pad=(28, 14)) + 20
    e = ease(t, D * .82, D * .82 + .4)
    text(d, (W / 2, 880), '2 minutos de consulta podem valer um salário mínimo', font(50, 'DBlack'), GREEN_D, anchor='mm', a=e, bg=CREAM)
    return im


def s26(t, D):
    im, d = canvas(DARK)
    a = ease(t, 0, .5)
    text(d, (560, 200), 'Vídeo anterior', font(44, 'Bold'), MUTED, anchor='mm', a=a, bg=DARK)
    th = 'build/ep03/thumb_cena.jpg'
    if os.path.exists(th):
        photo(im, th, (160, 260, 960, 710), radius=26, a=a, bg=DARK)
    text(d, (560, 780), 'Janeiro vai levar seu 13º', font(44, 'ExtraBold'), CREAM, anchor='mm', a=a, bg=DARK)
    draw_ring(d, (1440, 300), 70, bg=DARK)
    text(d, (1440, 440), 'Brasil em Parcelas', font(64, 'DBlack'), CREAM, anchor='mm', a=ease(t, .3, .7), bg=DARK)
    c = ease(t, .5, .9)
    rrect(d, (1240, 510, 1640, 600), 45, fill=mix(DARK, RED, c))
    text(d, (1440, 555), 'INSCREVA-SE', font(44, 'DBlack'), CREAM, anchor='mm', a=c, bg=RED)
    b = ease(t, D * .55, D * .55 + .5)
    text(d, (1440, 730), 'Você já conferiu', font(48, 'ExtraBold'), YELLOW, anchor='mm', a=b, bg=DARK)
    text(d, (1440, 795), 'o seu abono?', font(48, 'ExtraBold'), YELLOW, anchor='mm', a=b, bg=DARK)
    text(d, (1440, 870), 'responde nos comentários', font(36, 'Medium'), MUTED, anchor='mm', a=b, bg=DARK)
    return im


SCENES = [s00, s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20,
          s21, s22, s23, s24, s25, s26]
