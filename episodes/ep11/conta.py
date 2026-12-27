"""Mobi Like, Kwid (Zen/Evolution), C3 Live/Live Go: 3 anos com a Fipe real de dez/2026 (ano-modelo 2024 = 3 anos)."""
G=6.59
C={'mobi':dict(p=69990,t=86490,f=[67031,60509,55514],c=(14.5,15.8),s=2250,r=655+773+689),
   'kwid':dict(p=69990,t=82990,f=[62630,54471,49790],c=(14.4,15.4),s=2200,r=605+674+674),
   'c3':dict(p=77990,t=88990,f=[70346,66816,62596],c=(13.2,14.5),s=2510,r=810+1213+810)}
def conta(k,km=1000,preco=None):
    d=C[k];p=preco or d['p'];cons=1/(.55/d['c'][0]+.45/d['c'][1])
    o=dict(perda=p-d['f'][2],comb=km*36/cons*G,ipva=.04*(p+d['f'][0]+d['f'][1]),seg=d['s']*3,rev=d['r'])
    o['total']=sum(o.values());o['mes']=o['total']/36;return {a:round(b) for a,b in o.items()}
if __name__=='__main__':
    for km in(1000,600,2000):
        for k in C:print(km,k,conta(k,km))
    for k in C:print('tabela',k,conta(k,preco=C[k]['t']))
    for k in C:print(k,'perda da tabela p/ 1 ano',C[k]['t']-C[k]['f'][0],'promo',C[k]['p']-C[k]['f'][0])
    j=.0197
    for p in(69990,77990):
        v=p*.8;print('fin 80% 48x',round(v*j/(1-(1+j)**-48)),round(v*j/(1-(1+j)**-48)*48-v))
