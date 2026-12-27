"""Dois Shorts do ep10, no formato foto + número grande."""
from engine.base import YELLOW, RED, GREEN, CREAM, MUTED
from episodes.ep02_cortes import VW, VH
from episodes.ep09_cortes import cena, tw, D0, D1, D3, A93
HB, HB2 = 'media/ep10/img/hb20_2.jpg', 'media/ep10/img/hb20_3.jpg'
BYD, PO = 'media/ep10/img/byd_1.jpg', 'media/ep10/img/posto_1.jpg'
JM = 'Foto: Just a Man (CC BY 4.0) · Wikimedia Commons'
W = lambda i, s: tw('ep10c', i, s)
A = ('quantoskm', '', [
    ('ep10c', 0, cena([(0, D1)], [(0, 'menos de', 80, CREAM), (0, '780 km/mês?', 150, YELLOW), (0, 'o flex ganha', 120, RED)], A93)),
    ('ep10c', 1, cena([(0, D3), (W(1, 'hb20'), HB)], [(0, 'Dolphin Mini', 110, GREEN), (W(1, 'hb20'), 'x HB20, em 5 anos', 90, CREAM), (W(1, '23'), '+ R$ 23 mil na loja', 100, RED)], 'Fotos: Alexander-93 (CC BY-SA 4.0) e Just a Man (CC BY 4.0) · Wikimedia Commons')),
    ('ep10c', 2, cena([(0, D0)], [(0, 'a cada 1.000 km', 80, CREAM), (W(2, '344'), '− R$ 344', 190, GREEN)], A93)),
    ('ep10c', 3, cena([(0, HB2)], [(0, '+ seguro', 80, RED), (W(3, 'ipva'), '+ IPVA + desvalorização', 76, RED), (W(3, '780'), 'empate: 780 km/mês', 104, YELLOW)], JM)),
    ('ep10c', 4, cena([(0, HB)], [(0, 'R$ 23 mil rendendo', 100, GREEN), (W(4, '1.200'), 'empate: 1.200 km', 124, YELLOW)], JM)),
    ('ep10c', 5, cena([(0, D1)], [(0, 'Quantos km', 140, CREAM), (0, 'você roda?', 150, YELLOW)], A93))])
B = ('imposto35', '', [
    ('ep10c', 6, cena([(0, D3)], [(0, 'imposto das peças', 86, CREAM), (0, '14% → 35%', 190, RED), (0, 'em 1º de janeiro', 80, YELLOW)], A93)),
    ('ep10c', 7, cena([(0, D1)], [(0, 'o carro sobe 21%?', 105, CREAM), (W(7, 'não'), 'NÃO', 230, RED)], A93)),
    ('ep10c', 8, cena([(0, D0)], [(0, 'imposto sobre o kit', 92, YELLOW), (W(8, 'preço'), 'não sobre o preço da loja', 74, CREAM), (W(8, 'achei'), 'sem aumento anunciado', 78, GREEN)], A93)),
    ('ep10c', 9, cena([(0, BYD)], [(0, 'menos promoção?', 90, CREAM), (W(9, '109'), 'dezembro: R$ 109.990', 90, GREEN), (W(9, '118'), 'tabela: R$ 118.990', 90, RED)], 'Foto: WCPCLM 2002258 (CC0) · Wikimedia Commons')),
    ('ep10c', 10, cena([(0, D3)], [(0, 'pergunte ao vendedor:', 80, CREAM), (0, 'já estava no estoque?', 94, YELLOW)], A93)),
    ('ep10c', 11, cena([(0, D1)], [(0, 'Comprar agora', 120, CREAM), (0, 'ou esperar?', 140, YELLOW)], A93))])
CORTES = [A, B]
