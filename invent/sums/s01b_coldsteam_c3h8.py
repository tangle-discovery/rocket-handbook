"""Closed loop of a condensing injector fed by its own jacket vapour. 1-D, equilibrium at the mixing pressure, then a
constant-area condensation shock, then a diffuser. Loss coefficients: Hokkaido steam injector (steam nozzle .37, water nozzle .30,
mixing .05, throat .10, diffuser .14) and a 'good' set. NIST WebBook properties."""
from props import CH4,O2,C3H8
import math
LOSS={'hokkaido':dict(gs=.37,gw=.30,gn=.05,gt=.10,gd=.14),'good':dict(gs=.12,gw=.10,gn=.03,gt=.05,gd=.10)}
def discharge(F,pt,TL,pm,Pj,Tj,m,L):
    a=F.PT(Pj,Tj); sj=a[3]; hj=a[2]
    if pm>=Pj: return None
    Ts=F.Tsat(pm); st=F.satT(Ts); hl,sl,hv,sv=st[3],st[4],st[6],st[7]
    if sj<=sv: x=(sj-sl)/(sv-sl); h1=hl+x*(hv-hl)
    else: h1=F.Ps(pm,sj)[2]
    dh=hj-h1
    if dh<=0: return None
    vV=math.sqrt(2e3*dh*(1-L['gs']))
    lq=F.PT(max(pt,1.5),TL); rho=lq[1]; hL=lq[2]
    vL=math.sqrt(max(0,2*(pt-pm)*1e5/rho/(1+L['gw'])))
    v=(vV+m*vL)/(1+m)*(1-L['gn'])
    h=(hj+m*hL)/(1+m)-v*v/2e3
    # state after mixing at pm
    if h<hl:
        # liquid: temperature from the saturated-liquid enthalpy line (never interpolate across the two-phase gap)
        a=F.sat; k=next((i for i in range(1,len(a)) if a[i][3]>=h),1); w=(h-a[k-1][3])/(a[k][3]-a[k-1][3])
        T=min(Ts,max(a[0][0],a[k-1][0]+w*(a[k][0]-a[k-1][0]))); r1=F.satT(T)[2]; x=0.
    else:
        x=(h-hl)/(hv-hl)
        if x>=.5: return None
        r1=1/(x/st[5]+(1-x)/st[2]); T=Ts
    # shock to liquid of density r2 then diffuser
    ht=(hj+m*hL)/(1+m)
    p=30
    for _ in range(12):
        try: r2=F.Ph(min(max(p,1.6),79),ht)[1]
        except Exception: return None
        q=r1/r2 if r1<r2 else 1.
        dp=r1*v*v*(1-q)+.5*r2*(q*v)**2*(1-L['gt']-L['gd'])
        p=pm+dp/1e5
        if p<1.6: return None
    Ts3=F.Tsat(p) if p<45 else 999
    T3=F.Ph(min(p,79),ht)[0]
    return dict(p3=p,T3=T3,sub=(Ts3 or 999)-T3,x=x,v=v,vV=vV,q=(hj-ht)/m,r1=r1)
def close(F,pt,TL,L,drop=.15,Tjs=(135,150,165,180,200,230,270,320,400,500)):
    best=None
    for pm in [1.5,2,2.5,3,4,5,6,8]:
        if pm>pt: continue
        for Tj in Tjs:
            for m in (1,1.25,1.5,1.75,2,2.5,3,3.5,4,4.5,5,6,7,8,10,14):
                # highest Pj for which p3*(1-drop)>=Pj : march downward
                for Pj in [60,50,40,32,26,21,17,14,11,9,7,5]:
                    Ts=F.Tsat(Pj) if Pj<45 else 0
                    if Ts and Tj<Ts+3: continue
                    if Pj>=45 and Tj<(195 if F is CH4 else 160 if F is O2 else 375): continue
                    r=discharge(F,pt,TL,pm,Pj,Tj,m,L)
                    if r and r['p3']*(1-drop)>=Pj and r['sub']>5:
                        if best is None or r['p3']>best['p3']: best=dict(r,pm=pm,Tj=Tj,m=m,Pj=Pj)
                        break
    return best
if __name__=='__main__':
    import sys
    for name,F,TL,Tjs in(('C3H8',C3H8,92,(300,340,380,420,460,520,580)),('C3H8',C3H8,231,(300,340,380,420,460,520)),('O2',O2,78,(135,165,200,270,350)),('O2',O2,90,(135,165,200,270,350))):
        for pt in (3,5):
            for k,L in LOSS.items():
                b=close(F,pt,TL,L,Tjs=Tjs)
                print(name,'tank',pt,'bar',TL,'K',k,{a:round(c,3) for a,c in b.items()} if b else 'does not close',flush=True)
