"""NIST WebBook table lookups (methane, oxygen). Bilinear in T on stored isobars, log-P between isobars."""
import os,math,bisect
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'nist')
PS=[1.5,2,3,4,5,6,8,10,15,20,25,30,40,50,60,80]
def f(x):
    try: return float(x)
    except: return None
class Fluid:
    def __init__(s,n):
        s.iso={}; s.cache={}
        for P in PS:
            r=[]
            for l in open(f'{D}/{n}_{P}.tsv').read().split('\n')[1:]:
                c=l.split('\t')
                if len(c)<14: continue
                r.append((f(c[0]),f(c[2]),f(c[5]),f(c[6]),f(c[8]),f(c[11]),f(c[12]),c[13]))
            s.iso[P]=r
        s.sat=[]
        seen=set()
        for l in open(f'{D}/{n}_sat.tsv').read().split('\n')[1:]:
            c=l.split('\t')
            if len(c)<20: continue
            T=f(c[0])
            if T is None or f(c[1]) is None or T in seen: continue
            seen.add(T); s.sat.append((T,f(c[1]),f(c[2]),f(c[5]),f(c[6]),f(c[14]),f(c[17]),f(c[18])))
        s.sat.sort()
    def Tsat(s,P):
        a=s.sat
        for i in range(len(a)-1):
            if a[i][1]<=P<=a[i+1][1]:
                w=(math.log(P)-math.log(a[i][1]))/(math.log(a[i+1][1])-math.log(a[i][1])); return a[i][0]+w*(a[i+1][0]-a[i][0])
        return None
    def satT(s,T):
        a=s.sat
        for i in range(len(a)-1):
            if a[i][0]<=T<=a[i+1][0]:
                w=(T-a[i][0])/(a[i+1][0]-a[i][0]); return [a[i][k]+w*(a[i+1][k]-a[i][k]) for k in range(8)]
    def _iso(s,P,x,kx,phase=None):
        key=(P,kx)
        if key not in s.cache:
            r=[q for q in s.iso[P] if q[kx] is not None]; s.cache[key]=(r,[q[kx] for q in r])
        r,xs=s.cache[key]
        i=max(1,min(len(xs)-1,bisect.bisect_left(xs,x)))
        a,b=r[i-1],r[i]; d=b[kx]-a[kx]; w=0 if d==0 else (x-a[kx])/d
        return [a[k]+w*(b[k]-a[k]) for k in range(7)]
    def _P(s,P):
        for i in range(len(PS)-1):
            if PS[i]<=P<=PS[i+1]: return PS[i],PS[i+1],(math.log(P/PS[i])/math.log(PS[i+1]/PS[i]))
        raise ValueError(P)
    def PT(s,P,T):
        a,b,w=s._P(P); x=s._iso(a,T,0); y=s._iso(b,T,0); 
        r=[x[k]+w*(y[k]-x[k]) for k in range(7)]; r[1]=math.exp(math.log(x[1])*(1-w)+math.log(y[1])*w); return r
    def Ps(s,P,S):
        a,b,w=s._P(P); x=s._iso(a,S,3); y=s._iso(b,S,3); return [x[k]+w*(y[k]-x[k]) for k in range(7)]
    def Ph(s,P,h):
        a,b,w=s._P(P); x=s._iso(a,h,2); y=s._iso(b,h,2); return [x[k]+w*(y[k]-x[k]) for k in range(7)]
CH4=Fluid('ch4'); O2=Fluid('o2'); C3H8=Fluid('c3h8')
if __name__=='__main__':
    for F,T in((CH4,95),(CH4,300),(O2,66),(O2,300)): print(F.PT(30,T))
    print(C3H8.PT(30,90),C3H8.PT(30,450),C3H8.satT(300))
    print(CH4.Tsat(4),O2.Tsat(4),CH4.satT(120),O2.satT(100))
