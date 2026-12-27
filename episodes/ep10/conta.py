"""Dolphin Mini GL x HB20 Comfort 1.0 em 5 anos."""
P={'dm':118990,'hb':96140}
KM={'dm':9524/75000,'hb':35304/75000}      # Inmetro 55% urbano; R$0,839/kWh c/ 12% perda; R$6,59/l
SEG={'dm':(2095+2492.29)/2,'hb':(1359.01+1487.74)/2}
REV={'dm':3856,'hb':4000}
def ipva(c,al=.04): return sum(P[c]*(1-.07*k)*al for k in range(5))
def total(c,kmm,al=.04,rev=.65,km=None,seg=None):
    e=(km or KM[c])*kmm*60
    return dict(perda=P[c]*(1-rev),energia=e,ipva=ipva(c,al),seguro=(seg or SEG[c])*5,rev=REV[c],tot=P[c]*(1-rev)+e+ipva(c,al)+(seg or SEG[c])*5+REV[c])
def inv(kmm,ano=.10,al=.04,rdm=.65,rhb=.65,km=None,sdm=None):
    """quem compra o HB20 investe a diferença e tira dali o que gasta a mais. Devolve vantagem do HB20 no fim."""
    j=(1+ano)**(1/12)-1; s=P['dm']-P['hb']
    for m in range(60):
        k=m//12
        ip=((P['hb'])*.04-P['dm']*al)*(1-.07*k)/12
        fix=(SEG['hb']-(sdm or SEG['dm']))/12+(REV['hb']-REV['dm'])/60
        s=s*(1+j)-((KM['hb']-(km or KM['dm']))*kmm+ip+fix)
    return s+P['hb']*rhb-P['dm']*rdm
def be(**k):
    a,b=0,6000
    for _ in range(60):
        c=(a+b)/2
        if inv(c,**k)>0:a=c
        else:b=c
    return a
def be0(al=.04,km=None):
    a,b=0,6000
    for _ in range(60):
        c=(a+b)/2
        if total('dm',c,al,km=km)['tot']>total('hb',c)['tot']:a=c
        else:b=c
    return a
if __name__=='__main__':
    print({c:round(KM[c],4) for c in KM},SEG)
    for kmm in(600,1000,1250,1500,2000):
        d,h=total('dm',kmm),total('hb',kmm)
        print(kmm,{k:round(v) for k,v in d.items()},{k:round(v) for k,v in h.items()},'dif',round(h['tot']-d['tot']),'inv',round(inv(kmm)))
    pub=2.0/7.4*1.0
    print('empate simples',be0(),'IPVA0',be0(0),'rua',be0(km=pub),pub)
    print('empate c/ invest 10%',be(),'8%',be(ano=.08),'12%',be(ano=.12),'IPVA0',be(al=0),'revenda55',be(rdm=.55),'rev70',be(rdm=.70),'rua',be(km=pub),'seg marco',be(sdm=4100))
