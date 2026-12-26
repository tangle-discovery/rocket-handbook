"""Blind-ish check of the contour tool: rebuild the DLR 2007 cold-flow dual bell from its published inputs
(gamma 1.4, base length 6.2 Rt, base area ratio 11.3, inflection 9 deg, extension 8.3 Rt) and compare the exit area ratio 27.1."""
import math,sys,json; sys.path.insert(0,'.')
from moc import *
def solve(G,MD,Rd=.5):
    """ideal contour, accepted only if the exit area agrees with the one-dimensional value within 2.5 % after the mass error is removed"""
    for n,dphi,nd in ((20,1.0,40),(20,.9,40),(24,1.0,40),(20,1.1,40),(26,.6,45),(24,.8,40),(18,1.2,36)):
        try: K,last,wall,cols,m=ideal(G,MD,Rd=Rd,n=n,dphi=dphi,nd=nd)
        except Exception: continue
        mf=m/(math.pi*G.rv(1.0))
        if abs(wall[-1][1]**2/G.eps(MD)/mf-1)<.025 and abs(mf-1)<.02 and all(p[0]<q[0] for p,q in zip(wall[:-1],wall[1:])): return K,last,wall,cols,m
    return None
def base(G,Lb,epsb,Rd=.5,lo=4.0,hi=6.4,step=.1):
    """truncated ideal contour through (Lb, epsb)"""
    prev=None; MD=lo
    while MD<=hi+1e-9:
        r=solve(G,MD,Rd)
        if r:
            e=cut(r[2],Lb)[0][1]**2
            if prev and prev[1]<=epsb<=e: MD=prev[0]+(epsb-prev[1])/(e-prev[1])*(MD-prev[0]); break
            prev=(MD,e)
        MD+=step
    else: raise RuntimeError('no bracket')
    r=None; k=0
    while r is None: r=solve(G,MD+.004*k*(-1)**k,Rd); k+=1
    K,last,wall,cols,m=r; w,i=cut(wall,Lb); pts=wall[1:i+1]+[w]
    return MD,K,last,wall,w,cminus_from_field(G,cols,w),m,pts
if __name__=='__main__':
    G=Gas(1.4)
    MD,K,last,wall,w,line,m,pts=base(G,6.2,11.3,lo=5.2)
    print('DLR 2007: design Mach %.2f, thmax %.1f, wall M at inflection %.3f, wall angle %.2f, pw/p0 %.5f'%(MD,math.degrees(last[0][2]),w[4],math.degrees(w[2]),G.p(w[4])))
    print('  Mach on C- from inflection: wall %.2f ... axis %.2f'%(line[0][4],line[-1][4]))
    for a in (5,7.2,9):
        Me,ext=extend(G,line,alpha=math.radians(a))
        L=[(q[0]-6.2,q[1]**2,math.degrees(q[2])) for q in ext]
        def at(X):
            for p,q in zip(L[:-1],L[1:]):
                if p[0]<=X<=q[0]:
                    f=(X-p[0])/(q[0]-p[0]); return p[1]+f*(q[1]-p[1]),p[2]+f*(q[2]-p[2])
            return L[-1][1:]
        crit=(1/Me)*(1/G.p(Me))
        print(' alpha %4.1f: Me %.3f pe/p0 %.5f full length %.2f Rt, full eps %.1f, exit angle %.1f | at 8.3 Rt: eps %.1f th %.1f | 1/M criterion NPR %.1f, base-end NPR %.1f'%((a,Me,G.p(Me),L[-1][0],L[-1][1],L[-1][2])+at(8.3)+(crit,(1/w[4])/G.p(w[4]))))
    MD,K,last,wall,w,line,m,pts=base(G,5.2,9.4,lo=5.2)
    print('DB3-like base length 5.2, eps 9.0 assumed: MD %.2f M %.3f'%(MD,w[4]))
