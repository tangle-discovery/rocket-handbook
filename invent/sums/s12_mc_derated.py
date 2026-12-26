"""As s07, but the pressure recovered after the mixing cone is multiplied by a factor f drawn from 0.55 to 1.0: the 1910 steam injector delivered at least 13.8 bar where the model says 22.7 (factor 0.61, a lower bound)."""
import random
from s01b_coldsteam_c3h8 import discharge
from props import C3H8,O2
random.seed(7)
def closed(F,TL,L,drop,pt,Tjs,ms,pms,f):
    for Pj in (45,40,36,32,28,25,22,19,17,15,13,11,9.5,8,7,6,5.2):
        Ts=F.Tsat(Pj)
        for Tj in Tjs:
            if Ts and Tj<Ts+3: continue
            for pm in pms:
                for m in ms:
                    r=discharge(F,pt,TL,pm,Pj,Tj,m,L)
                    if not r: continue
                    p3=pm+f*(r['p3']-pm)
                    if p3*(1-drop)>=Pj and (F.Tsat(p3) or 999)-r['T3']>5: return p3
    return 0
def draw():
    return dict(gs=random.uniform(.10,.40),gw=random.uniform(.08,.32),gn=random.uniform(.02,.12),gt=random.uniform(.04,.14),gd=random.uniform(.08,.22)),random.uniform(.12,.22),random.uniform(.55,1.0)
for nm,F,TO,Tjs,ms,pms in (('oxygen 58 K',O2,58,(130,150,170,210,280),(2.5,3,3.5,4,4.5,5,6,7),(1.5,2,2.5,3,4)),('oxygen 62 K',O2,62,(130,150,170,210,280),(2.5,3,3.5,4,4.5,5,6,7),(1.5,2,2.5,3,4)),('oxygen 66 K',O2,66,(130,150,170,210,280),(2.5,3,3.5,4,4.5,5,6,7),(1.5,2,2.5,3,4)),('propane 100 K',C3H8,100,(340,380,430),(2,2.5,3,4,5),(1.5,2,3))):
    for pt in (5,8):
        r=[]
        for i in range(30):
            L,d,f=draw(); r.append(closed(F,TO+random.uniform(-1,1),L,d,pt,Tjs,ms,pms,f)/1.40)
        r.sort(); print(nm,'tank',pt,'bar: closed chamber pressure p5 %.1f p50 %.1f p95 %.1f bar; does not close in %d of 30'%(r[1],r[15],r[28],sum(x==0 for x in r)),flush=True)
