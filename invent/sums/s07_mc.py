"""How sure is the closed loop? Random losses, suction temperature and drop; find closed chamber pressure of A set by the weaker loop."""
import random
from s01b_coldsteam_c3h8 import discharge
from props import C3H8,O2
random.seed(4)
def closed(F,TL,L,drop,pt,Tjs,ms,pms):
    for Pj in (45,40,36,32,28,25,22,19,17,15,13,11,9,7,5.5):
        Ts=F.Tsat(Pj)
        for Tj in Tjs:
            if Ts and Tj<Ts+3: continue
            for pm in pms:
                for m in ms:
                    r=discharge(F,pt,TL,pm,Pj,Tj,m,L)
                    if r and r['p3']*(1-drop)>=Pj and r['sub']>5: return r['p3']
    return 0
for TO in (62,66,72):
    res=[];rf=[]
    for i in range(24):
        L=dict(gs=random.uniform(.10,.40),gw=random.uniform(.08,.32),gn=random.uniform(.02,.12),gt=random.uniform(.04,.14),gd=random.uniform(.08,.22)); d=random.uniform(.12,.22)
        o=closed(O2,TO+random.uniform(-1,1),L,d,5,(140,170,210,280),(3,3.5,4,4.5,5,6,7),(2,2.5,3,4)); f=closed(C3H8,100+random.uniform(-6,10),L,d,5,(340,380,430),(2,2.5,3,4,5),(1.5,2,3)) if TO==66 else 0
        res.append(o/1.40); rf.append(f/1.40)
    res.sort();rf.sort(); print('oxygen at',TO,'K: closed chamber pressure bar p5 %.1f p50 %.1f p95 %.1f'%(res[1],res[12],res[22]), 'fuel loop alone p5 %.1f p50 %.1f p95 %.1f'%(rf[1],rf[12],rf[22]) if TO==66 else '',flush=True)
