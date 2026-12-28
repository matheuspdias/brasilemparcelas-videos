"""Dois Shorts do ep12."""
from engine.base import YELLOW, RED, GREEN, CREAM
from episodes.ep02_cortes import VW, VH
from episodes.ep09_cortes import cena, tw
from episodes.ep12_scenes import COMP, COMP2, CO, REN, TRK, NIV, cred
W = lambda i, s: tw('ep12c', i, s)
c = lambda *p: cred(*p).replace('Fotos:', 'Foto:')
A = ('compass38mil', '', [
    ('ep12c', 0, cena([(0, COMP)], [(0, 'Compass 2025', 116, CREAM), (0, '− R$ 38 mil', 168, RED), (W(0, 'abaixo'), 'abaixo da Fipe', 100, YELLOW)], c(COMP))),
    ('ep12c', 1, cena([(0, COMP), (W(1, 'anúncio'), COMP2)], [(0, 'Série S, 47 mil km', 76, CREAM), (W(1, 'valia'), 'Fipe: R$ 156.246', 104, GREEN), (W(1, 'anúncio'), 'pediam: R$ 117.990', 98, RED)], c(COMP))),
    ('ep12c', 2, cena([(0, CO)], [(0, 'Compass Sport ZERO', 88, CREAM), (W(2, 'promoção'), 'R$ 137.990', 160, GREEN)])),
    ('ep12c', 3, cena([(0, CO)], [(0, 'zero, com garantia', 96, GREEN), (W(3, 'ninguém'), 'R$ 150 mil no usado?', 88, RED)])),
    ('ep12c', 4, cena([(0, COMP2)], [(0, 'em 12 meses', 80, CREAM), (W(4, 'caiu'), '−15,7%', 200, RED), (W(4, 'maior'), 'a maior queda entre 25', 80, YELLOW)], c(COMP2))),
    ('ep12c', 5, cena([(0, COMP)], [(0, 'Você pagaria', 120, CREAM), (0, 'R$ 118 mil?', 150, YELLOW)], c(COMP)))])
B = ('devemais', '', [
    ('ep12c', 6, cena([(0, CO)], [(0, 'Você deve MAIS', 118, RED), (0, 'do que o carro vale?', 90, YELLOW)])),
    ('ep12c', 7, cena([(0, NIV)], [(0, 'R$ 100 mil, sem entrada, 60x', 62, CREAM), (W(7, 'deve'), '1 ano depois, você deve', 74, YELLOW), (W(7, '88'), 'R$ 88 mil', 180, RED)], c(NIV))),
    ('ep12c', 8, cena([(0, REN)], [(0, 'caiu quase 16%', 104, CREAM), (W(8, 'viraram'), 'ele vale R$ 84 mil', 100, YELLOW)], c(REN))),
    ('ep12c', 9, cena([(0, REN)], [(0, 'vendeu, pagou o banco…', 78, CREAM), (W(9, 'faltam'), 'faltam R$ 3.800', 116, RED)], c(REN))),
    ('ep12c', 10, cena([(0, TRK)], [(0, 'com 20% de entrada', 88, CREAM), (W(10, 'sobravam'), 'sobram R$ 14 mil', 112, GREEN)], c(TRK))),
    ('ep12c', 11, cena([(0, CO)], [(0, 'pergunte antes de assinar:', 70, CREAM), (W(11, 'quanto'), 'quanto ainda devo', 98, YELLOW), (W(11, 'quanto'), 'daqui a 1 ano?', 98, YELLOW)]))])
CORTES = [A, B]
