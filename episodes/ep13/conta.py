"""HB20 Limited 1.0, Onix 1.0 MT e Argo Drive 1.0: 3 anos com a Fipe de dez/2026 (ano-modelo 2024 = 3 anos)."""
G = 6.38  # ANP, cidade de SP, 13 a 19/12/2026
# p oferta publico geral; t tabela; f Fipe dez/26 dos anos-modelo 2026, 2025, 2024; c Inmetro gasolina cidade/estrada; s seguro medio linha 2026; r 3 primeiras revisoes
C = {'hb20': dict(p=89790, t=100290, f=[80772, 77280, 73661], z=91521, c=(13.3, 15.4), s=3296, r=415 + 771 + 768),
     'onix': dict(p=87790, t=103990, f=[80457, 68331, 66041], z=90581, c=(13.5, 16.3), s=3138, r=456 + 808 + 732),
     'argo': dict(p=87990, t=98990, f=[75811, 69631, 66628], z=95328, c=(13.6, 14.5), s=3107, r=588 + 833 + 605),
     'hb20cnpj': dict(p=83642, t=96140, f=[79064, 72728, 69453], z=90151, c=(13.3, 15.4), s=3296, r=415 + 771 + 768)}
def conta(k, km=1000, preco=None):
    d = C[k]; p = preco or d['p']; cons = 1 / (.55 / d['c'][0] + .45 / d['c'][1])
    o = dict(perda=p - d['f'][2], comb=km * 36 / cons * G, ipva=.04 * (p + d['f'][0] + d['f'][1]), seg=d['s'] * 3, rev=d['r'])
    o['total'] = sum(o.values()); o['mes'] = o['total'] / 36
    return {a: round(b) for a, b in o.items()}
if __name__ == '__main__':
    for km in (1000, 2000):
        for k in C: print(km, k, conta(k, km))
    for k in C: print('tabela', k, conta(k, preco=C[k]['t']), 'perda 1 ano', C[k]['p'] - C[k]['f'][0], 'comb/mes', round(conta(k)['comb'] / 36), 'tabela-fipe zero', C[k]['t'] - C[k]['z'], 'usado 2024', C[k]['f'][2])
    print('onix taxa zero', 46980 + 36 * 1199.05, 46980 + 36 * 1199.05 - 87790)
    j = .0197; v = 89790 * .8; pm = v * j / (1 - (1 + j) ** -48); print('hb20 20% + 48x', round(pm), 'juros', round(pm * 48 - v))
