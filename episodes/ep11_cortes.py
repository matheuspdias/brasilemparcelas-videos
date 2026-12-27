"""Dois Shorts do ep11."""
from engine.base import YELLOW, RED, GREEN, CREAM
from episodes.ep02_cortes import VW, VH
from episodes.ep09_cortes import cena, tw
from episodes.ep11_scenes import MO, MO2, MO3, KW, KW2, CO, cred
W = lambda i, s: tw('ep11c', i, s)
c = lambda *p: cred(*p).replace('Fotos:', 'Foto:')
A = ('kwid20mil', '', [
    ('ep11c', 0, cena([(0, MO), (1.6, KW)], [(0, 'Mobi e Kwid', 100, CREAM), (0, 'R$ 69.990', 170, GREEN), (W(0, 'três'), '3 anos depois…', 100, RED)], c(MO, KW))),
    ('ep11c', 1, cena([(0, MO2), (W(1, 'kwid'), KW2)], [(0, 'Fipe do modelo 2024', 70, CREAM), (W(1, 'mobi'), 'Mobi: R$ 55.500', 106, GREEN), (W(1, 'kwid'), 'Kwid: R$ 49.800', 106, RED)], c(MO2, KW2))),
    ('ep11c', 2, cena([(0, KW)], [(0, 'Kwid: − seguro, − revisão', 74, GREEN), (W(2, 'mas'), 'nem R$ 1 mil em 3 anos', 82, YELLOW)], c(KW))),
    ('ep11c', 3, cena([(0, MO), (W(3, 'kwid'), KW)], [(0, 'total em 3 anos', 80, CREAM), (W(3, 'mobi'), 'Mobi: R$ 47 mil', 116, GREEN), (W(3, 'kwid'), 'Kwid: R$ 52 mil', 116, RED)], c(MO, KW))),
    ('ep11c', 4, cena([(0, KW2)], [(0, 'barato de manter', 100, GREEN), (W(4, 'saiu'), 'R$ 5 mil mais caro', 108, RED)], c(KW2))),
    ('ep11c', 5, cena([(0, MO), (1.2, KW)], [(0, 'Mobi', 150, GREEN), (0, 'ou Kwid?', 150, YELLOW)], c(MO, KW)))])
B = ('fipezero', '', [
    ('ep11c', 6, cena([(0, CO)], [(0, 'Carro zero?', 130, CREAM), (0, 'olhe ESTE número', 108, YELLOW)])),
    ('ep11c', 7, cena([(0, MO3)], [(0, 'Mobi zero', 90, CREAM), (W(7, 'tabela'), 'loja: R$ 86.490', 112, RED), (W(7, 'fipe'), 'Fipe: R$ 74.820', 112, GREEN)], c(MO3))),
    ('ep11c', 8, cena([(0, MO3)], [(0, '− R$ 12 mil', 170, RED), (W(8, 'antes'), 'antes de ligar o carro', 80, CREAM)], c(MO3))),
    ('ep11c', 9, cena([(0, MO)], [(0, 'oferta: R$ 69.990', 108, GREEN), (W(9, 'abaixo'), 'abaixo da Fipe', 100, YELLOW)], c(MO))),
    ('ep11c', 10, cena([(0, CO)], [(0, 'a regra', 80, CREAM), (0, 'Fipe do ZERO', 140, YELLOW), (W(10, 'negocia'), 'acima disso? negocie', 86, RED)])),
    ('ep11c', 11, cena([(0, MO2)], [(0, 'Já pagou', 140, CREAM), (0, 'tabela cheia?', 130, YELLOW)], c(MO2)))])
CORTES = [A, B]
