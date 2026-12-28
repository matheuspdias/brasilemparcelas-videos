"""Contas do ep12."""
q = {'Compass': 15.7, 'Renegade': 13.8, 'Tracker': 13.5, 'Media25': 10.2, 'Kwid': 6.8}
for k, v in q.items(): print(k, 'perda em cada R$ 100 mil:', round(100000 * v / 100))
i = .0197  # Banco Central, taxa media veiculos PF, out/2026
def saldo(pv, n, k):
    p = pv * i / (1 - (1 + i) ** -n)
    return p, pv * (1 + i) ** k - p * ((1 + i) ** k - 1) / i
for ent in (0, 20):
    for n in (48, 60):
        p, s = saldo(100000 * (1 - ent / 100), n, 12)
        print(f'entrada {ent}% {n}x: parcela {p:.0f} saldo apos 12 meses {s:.0f} carro vale (-15,7%) 84300 dif {84300 - s:.0f}')
# Fipe dez/2026 (O Tempo), modelos 2025: valor hoje e queda em 12 meses
for n, v, d in (('Renegade T270', 102153, 7.92), ('Tracker 1.0T', 102385, 6.35), ('Ranger Black', 189211, 9.07), ('Corolla Cross XRV', 166554, 8.87), ('Pulse Audace hib', 102473, 10.65), ('Hilux CS', 206564, 10.68), ('Onix 1.0', 68331, 6.81), ('Kwid Zen', 54471, 2.42)):
    print(n, 'perdeu na Fipe R$', round(v / (1 - d / 100) - v))
print('Compass: Fipe 156246 - anuncio 117990 =', 156246 - 117990, '; zero Sport 137990')
