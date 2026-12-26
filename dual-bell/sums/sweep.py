"""Which kink angle and length pay on the Ariane 5 core: inviscid thrust, 35 kg/m2, 249 kg payload per 1 % thrust, 0.35 kg per kg."""
import math,sys; sys.path.insert(0,'.')
from moc import *; from dlr import base
from engine import arcwall,atx
G=Gas(1.14); Rt=.1368; REF=1.9950
for eb,Lb in ((40,11.8),(50,14.0)):
    MD,K,last,wall,w,line,m,pts=base(G,Lb,eb)
    cfb=cfvac(G,pts,arcwall(K),m)
    for al in (8,10,12,14,16):
        Me=G.M(w[3]+math.radians(al)); pe=G.p(Me); _,ext=extend(G,line,alpha=math.radians(al),ds=.5,nf=14); out=[]
        for Le in (10,13,16,18.9 if eb==50 else 21):
            if Le>ext[-1][0]-w[0]: continue
            e=atx(ext,w[0],Le); c=[q for q in ext if q[0]-w[0]<Le]+[tuple(e)]; cf=cfvac(G,pts+c,arcwall(K),m)
            A=sum(math.pi*(p[1]+q[1])*math.hypot(q[0]-p[0],q[1]-p[1]) for p,q in zip(c[:-1],c[1:]))*Rt**2
            A0=math.pi*(math.sqrt(eb)+7.63)*Rt**2*(18.3-Lb); gain=100*(cf/REF-1); pay=249*gain-.35*35*(A-A0)
            out.append('Le %.1f eps %.0f th %.0f gain %.2f%% A %.1f pay %.0f'%(Le,e[1]**2,math.degrees(e[2]),gain,A,pay))
        print('eb %.0f a %.0f rule %.0f (%.1f km) pe %.0f Pa |'%(eb,al,1/Me/pe,0 if 0 else 8*math.log(101325/(115.5e5*Me*pe)) if 0 else 0,pe*115.5e5),' ; '.join(out))
