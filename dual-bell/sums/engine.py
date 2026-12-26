"""Flight-size dual bell: inviscid, constant-gamma contours and vacuum thrust coefficients."""
import math,sys,json; sys.path.insert(0,'.')
from moc import *; from dlr import base
def arcwall(K): return [l[0] for l in K]
def atx(ext,x0,X):
    for p,q in zip(ext[:-1],ext[1:]):
        if p[0]-x0<=X<=q[0]-x0:
            f=(X-p[0]+x0)/(q[0]-p[0]); return [p[k]+f*(q[k]-p[k]) for k in range(5)]
    return ext[-1]
def dualbell(G,b,alpha,LeX=None,lam=None):
    MD,K,last,wall,w,line,m,pts=b
    Me,ext=extend(G,line,alpha=math.radians(alpha),ds=.5,nf=14)
    Lf=ext[-1][0]-w[0]; X=LeX if LeX else lam*Lf
    e=atx(ext,w[0],X); cutx=[q for q in ext if q[0]-w[0]<X]+[tuple(e)]
    cf0=cfvac(G,pts,arcwall(K),m); cf=cfvac(G,pts+cutx,arcwall(K),m)
    return dict(epsb=round(w[1]**2,1),MD=round(MD,2),Mb=round(w[4],3),thb=round(math.degrees(w[2]),2),Lb=round(w[0],2),pb=G.p(w[4]),Me=round(Me,3),pe=G.p(Me),Lfull=round(Lf,2),epsfull=round(ext[-1][1]**2,1),
      Le=round(X,2),eps=round(e[1]**2,1),the=round(math.degrees(e[2]),1),Ltot=round(w[0]+X,2),Lp=round(X/(w[0]+X),3),CFb=round(cf0,4),CF=round(cf,4),gain=round(100*(cf/cf0-1),2),
      crit=round(1/Me/G.p(Me),1),critb=round(1/w[4]/G.p(w[4]),1)),cutx
if __name__=='__main__':
    for g in [float(a) for a in sys.argv[1:]] or (1.14,):
        G=Gas(g)
        print('gamma',g)
        # reference single bell through the published extension-2 start: 19 Rt, area ratio 61
        r=base(G,19.0,61); print(' reference bell 61:1 L19: MD %.2f thmax %.1f thb %.1f Mwall %.3f p/p0 %.5f CFvac %.4f'%(r[0],math.degrees(r[2][0][2]),math.degrees(r[4][2]),r[4][4],G.p(r[4][4]),cfvac(G,r[7],arcwall(r[1]),r[6])))
        ref=cfvac(G,r[7],arcwall(r[1]),r[6])
        w58,i=cut(r[3],[q for q in r[3] if q[1]**2>58.2][0][0]); 
        d,_=dualbell(G,r,12.8,LeX=6.0); print(' DLR extension 2 (61->92, 12.8 deg):',d,'vs ref %.2f %%'%(100*(d['CF']/ref-1)))
        b=base(G,13.2,47.5); d,_=dualbell(G,b,17,LeX=12.2); print(' DLR extension 1 (47.5->147, 17 deg):',d,'vs ref %.2f %%'%(100*(d['CF']/ref-1)))
        for Lb in (14.0,):
            b=base(G,Lb,50); d,_=dualbell(G,b,11.46,lam=.6552); print(' Turin (50, 11.46 deg, 65.5 %%), base length %.1f:'%Lb,d,'vs ref %.2f %%'%(100*(d['CF']/ref-1)))
