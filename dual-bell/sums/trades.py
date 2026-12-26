"""Trades with the inviscid tool: DB3 base point, Rocketdyne check, kink loss, rising against constant wall pressure."""
import math,sys; sys.path.insert(0,'.')
from moc import *; from dlr import base
from engine import arcwall,atx
G=Gas(1.4)
b=base(G,6.2,11.3,lo=5.2)
w,i=cut(b[3],5.2); a=math.radians(7.2); Me=G.M(w[3]+a)
print('DB3 base = same ideal contour cut at 5.2: eps %.2f M %.3f ; 1/M rule at the kink %.1f, at 7.2 deg %.1f'%(w[1]**2,w[4],1/w[4]/G.p(w[4]),1/Me/G.p(Me)))
from dlr import solve
R=solve(G,b[0]); w=cut(R[2],5.2)[0]; line=cminus_from_field(G,R[3],w)
_,ext=extend(G,line,alpha=a,ds=.2)
for Lp in (.41,.49,.56,.61):
    L=5.2*Lp/(1-Lp); e=atx(ext,w[0],L); print('   DB3 L\' %.2f: Le %.2f eps %.1f'%(Lp,L,e[1]**2))
w,line=b[4],b[5]
for al,Ls in ((7.2,(.41,.49,.53,.57)),(5.0,(.39,.48,.57))):
    _,ext=extend(G,line,alpha=math.radians(al),ds=.2)
    print('   base 6.2, %.1f deg:'%al,[(Lp,round(6.2*Lp/(1-Lp),2),round(atx(ext,w[0],6.2*Lp/(1-Lp))[1]**2,1)) for Lp in Ls])
def CF1(e,G):
    a,b=1.01,20
    for _ in range(60):
        m=.5*(a+b)
        if G.eps(m)<e:a=m
        else:b=m
    return (G.g*a*a+1)*G.p(a)*e
print('16:1 and 40:1, gamma 1.4, one-dimensional vacuum CF %.3f %.3f'%(CF1(16,G),CF1(40,G)))
G=Gas(1.14)
b=base(G,14.0,50); MD,K,last,wall,w,line,m,pts=b
def run(al,pf=None,X=16.99):
    Me=G.M(w[3]+math.radians(al)); pe=G.p(Me)
    _,ext=extend(G,line,alpha=math.radians(al),ds=.5,nf=14,pfun=(lambda s:pe*pf(s)) if pf else None)
    e=atx(ext,w[0],X); c=[q for q in ext if q[0]-w[0]<X]+[tuple(e)]
    return e[1]**2,math.degrees(e[2]),cfvac(G,pts+c,arcwall(K),m),pe,1/Me/pe
r0=run(11.46); print('constant pressure 11.46 deg: eps %.1f exit angle %.1f CF %.4f pe %.6f rule %.0f'%r0)
for g in (-.15,-.05,.05,.15,.30):
    # pressure changes linearly by the fraction g over the 17 Rt extension; angle re-solved for the same exit area
    lo,hi=8.,17.
    for _ in range(9):
        a=.5*(lo+hi); r=run(a,lambda s:1+g*s/17.5)
        if r[0]<r0[0]: lo=a
        else: hi=a
    print(' wall pressure change %+.0f %% over the extension: angle %.2f, exit angle %.1f, CF change %+.3f %%, rule NPR %.0f'%(100*g,a,r[1],100*(r[2]/r0[2]-1),r[4]))
s=base(G,30.99,139.2); cf=cfvac(G,s[7],arcwall(s[1]),s[6]); print('single ideal bell through the same exit (31 Rt, 139:1): MD %.2f CF %.4f ; kink loss %.2f %%'%(s[0],cf,100*(1-r0[2]/cf)))
