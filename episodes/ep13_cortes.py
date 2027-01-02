"""Dois Shorts do ep13."""
from episodes.ep02_cortes import VW, VH
from engine.base import YELLOW, RED, GREEN, CREAM
from episodes.ep09_cortes import cena, tw
from episodes.ep13_scenes import HB, HBC, HBT, ON, AR, CO, cred
W = lambda i, s: tw('ep13c', i, s)
c = lambda *p: cred(*p).replace('Fotos:', 'Foto:')
A = ('meihb20', '', [
    ('ep13c', 0, cena([(0, HBC)], [(0, 'Tem MEI?', 150, YELLOW), (0, 'HB20 zero, na tabela', 84, CREAM), (0, '− R$ 12.500', 150, GREEN)], c(HBC))),
    ('ep13c', 1, cena([(0, HBC)], [(0, 'HB20 Comfort', 92, CREAM), (0, 'tabela: R$ 96.140', 92, RED), (W(1, 'cnpj'), 'CNPJ: R$ 83.642', 104, GREEN)], c(HBC))),
    ('ep13c', 2, cena([(0, HBT)], [(0, 'sem CNPJ: R$ 91.140', 86, CREAM), (W(2, 'são'), '+ R$ 7.500', 160, RED)], c(HBT))),
    ('ep13c', 3, cena([(0, CO)], [(0, 'pergunte antes:', 96, YELLOW), (W(3, 'prazo'), 'prazo pra revender', 88, CREAM), (W(3, 'seguro'), 'seguro na empresa', 88, CREAM)])),
    ('ep13c', 4, cena([(0, HBC)], [(0, 'oferta de dezembro', 88, CREAM), (0, 'confirme na loja', 104, YELLOW)], c(HBC)))])
B = ('hb20onixargo', '', [
    ('ep13c', 5, cena([(0, HB), (W(5, 'onix'), ON), (W(5, 'argo'), AR), (W(5, 'qual'), HB)], [(0, 'HB20, Onix ou Argo?', 92, CREAM), (0, 'qual perde menos?', 100, YELLOW)], c(HB, ON, AR))),
    ('ep13c', 6, cena([(0, CO)], [(0, 'na oferta, quase iguais', 82, CREAM), (0, 'R$ 87 a 90 mil', 132, YELLOW)])),
    ('ep13c', 7, cena([(0, ON), (W(7, 'argo'), AR), (W(7, 'hb20'), HB)], [(0, 'modelo 2024 na Fipe', 74, CREAM), (W(7, 'onix'), 'Onix: R$ 66 mil', 88, CREAM), (W(7, 'argo'), 'Argo: R$ 66,6 mil', 88, CREAM), (W(7, 'hb20'), 'HB20: R$ 73,6 mil', 94, GREEN)], c(ON, AR, HB))),
    ('ep13c', 8, cena([(0, AR), (W(8, 'hb20'), HB)], [(0, 'perda em 3 anos', 80, CREAM), (W(8, 'perdem'), 'Onix e Argo: −R$ 21 mil', 76, RED), (W(8, 'hb20'), 'HB20: −R$ 16 mil', 104, GREEN)], c(AR, HB))),
    ('ep13c', 9, cena([(0, ON)], [(0, 'troca todo ano?', 104, CREAM), (W(9, 'ganha'), 'aí ganha o Onix', 108, YELLOW)], c(ON))),
    ('ep13c', 10, cena([(0, HB)], [(0, 'Qual você', 120, CREAM), (0, 'compraria?', 150, YELLOW)], c(HB)))])
CORTES = [A, B]
