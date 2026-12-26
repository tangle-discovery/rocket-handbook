"""Every [C] number in lead.md that is not from engine.py or dlr.py. Hand formulas. python3 sums.py"""
import math,sys; sys.path.insert(0,'.')
from moc import Gas
g0=9.80665
def atm(h):
    if h<11000: T=288.15-.0065*h; p=101325*(T/288.15)**5.25588
    elif h<20000: T=216.65; p=22632*math.exp(-(h-11000)*g0/(287.05*T))
    else:
        T=216.65+.001*(h-20000); p=5474.9*(T/216.65)**(-34.1632)
        if h>32000: p=868*math.exp(-(h-32000)/7000)
    return p
def h_of(p):
    a,b=-500,60000
    for _ in range(60):
        m=.5*(a+b)
        if atm(m)>p:a=m
        else:b=m
    return a
def sec(t): print('\n== '+t)
pc=115.5e5; Ae=3.42; eps58=58.2
sec('1 THROAT of the reference engine, two routes')
At1=Ae/eps58; md=1359e3/(429*g0)
print(' area route: At %.4f m2, Rt %.4f m ; total flow %.1f kg/s ; pc At/mdot = %.0f m/s ; CF = F/(pc At) %.3f'%(At1,math.sqrt(At1/math.pi),md,pc*At1/md,1359e3/pc/At1))
for cs,x in ((2230,.97),(2290,.97)): 
    A=md*x*cs/pc; print(' flow route: c* %d m/s, chamber share %.2f: At %.4f, Rt %.4f, Ae/At %.1f'%(cs,x,A,math.sqrt(A/math.pi),Ae/A))
Rt=math.sqrt(At1/math.pi); At=At1
G=Gas(1.14)
# from engine.py, gamma 1.14
REF=1.9950
N={'reference bell 61':dict(eb=61,ee=61,CFb=REF,CF=REF,Le=0,Lb=19.0),
   'DLR ext 1':dict(eb=47.5,ee=149.7,CFb=1.9463,CF=2.0332,Le=12.2,Lb=13.2,pe=8.4356e-4,pb=3.5304e-3,Me=4.448),
   'DLR ext 2':dict(eb=61,ee=98.9,CFb=1.9950,CF=2.0252,Le=6.0,Lb=19.0,pe=7.9515e-4,pb=2.3989e-3,Me=4.476),
   'Turin optimum':dict(eb=50,ee=135.8,CFb=1.9552,CF=2.0628,Le=17.0,Lb=14.0,pe=1.2531e-3,pb=3.2410e-3,Me=4.263)}
sec('2 MODES, CROSSOVER, JUMP (inviscid CF, extension pressure k*pa in low mode)')
def modes(n,k,NPR):
    lo=n['CFb']-(n['eb']+(n['ee']-n['eb'])*(1-k))/NPR; hi=n['CF']-n['ee']/NPR; return lo,hi
for name,n in N.items():
    if n['Le']==0: continue
    for k in (1.0,.95,.85,.75):
        X=(n['ee']-n['eb'])*k/(n['CF']-n['CFb']); lo,hi=modes(n,k,pc/atm(0)); 
        print(' %-14s k=%.2f crossover NPR %.0f = %.1f km ; ground CF %.3f, aspiration loss %.2f %% of ground thrust'%(name,k,X,h_of(pc/X)/1e3,lo,100*(n['ee']-n['eb'])*(1-k)/(pc/atm(0))/lo))
    for NPRt in ((172,200) if name=='Turin optimum' else ()) + (1/n['Me']/n['pe'],):
        lo,hi=modes(n,.95,NPRt); print('    jump at NPR %.0f = %.2f km: CF %.3f -> %.3f = %.1f %%, %.0f kN'%(NPRt,h_of(pc/NPRt)/1e3,lo,hi,100*(hi/lo-1),(hi-lo)*pc*At/1e3))
lo,hi=modes(N['reference bell 61'],1,pc/atm(0)); print(' reference bell ground CF %.3f'%lo)
sec('3 PAYLOAD PARTIALS, Ariane 5 ECA-like stack (Turin Table 1), ideal velocity, no gravity change')
def dv(dI=0,dPL=0,dm=0,PL=10000.,I=429.,start=0):
    mb,db,tb=480400.,80600.,129.; tc=532.+7; mc=1359e3/(429*g0)*tc; mdc=mc/tc
    mu_=14540.;du=3420.;fr=3030.;dc=16000.+dm
    m=mb+db+mc-7*mdc+dc+mu_+du+fr+PL+dPL; v=0;t=0;dt=.5
    while t<tc-7:
        F=mdc*(I+dI)*g0; w=mdc
        if t<tb: F+=mb/tb*274*g0; w+=mb/tb
        v+=F/m*dt; m-=w*dt; t+=dt
        if abs(t-tb)<dt/2: m-=db
        if abs(t-200)<dt/2: m-=fr
    m-=dc
    return v+445.5*g0*math.log(m/(m-mu_))
v0=dv(); dI=(dv(dI=4.29)-v0); dp=(dv(dPL=100)-v0)/100; dm=(dv(dm=100)-v0)/100
S1=-dI/dp; Sm=-dm/dp
print(' 1 %% of core Isp = %.0f m/s ; payload %.3f m/s per kg ; so %.0f kg payload per 1 %% ; engine mass exchange %.2f kg per kg (published 0.35-0.40)'%(dI,-dp,S1,abs(Sm)))
print(' published slope: 145 kg/1.35 %% = %.0f ; 240/2.19 = %.0f kg per 1 %%'%(145/1.35,240/2.19))
for n_ in ('DLR ext 1','Turin optimum'):
    n=N[n_]; print(' %s: each 0.01 of extension pressure k is %.2f %% of ground thrust'%(n_,(n['ee']-n['eb'])*.01/(pc/atm(0))/modes(n,.95,pc/atm(0))[0]*100))
sec('4 PAYLOAD of each contour by these partials')
def area(r1,r2,L): return math.pi*(r1+r2)*Rt*math.hypot(L*Rt,(r2-r1)*Rt)
lower=area(math.sqrt(50),math.sqrt(58.2),4.3)
for name,n in N.items():
    if n['Le']==0: continue
    gain=100*(n['CF']/REF-1); A=area(math.sqrt(n['eb']),math.sqrt(n['ee']),n['Le']); A0=area(math.sqrt(n['eb']),math.sqrt(58.2),4.3) if n['eb']<58 else 0
    dmass=35*(A-A0); X=abs(Sm); print(' %-14s vac gain %.2f %% ; exit dia %.2f m ; ext length %.2f m ; ext area %.1f m2 ; extra mass %.0f kg ; payload %.0f - %.0f = %.0f kg'%(name,gain,2*Rt*math.sqrt(n['ee']),n['Le']*Rt,A,dmass,gain*S1,X*dmass,gain*S1-X*dmass))
print(' Turin claims 1,556 kg after 500 kg of control mass: gross %.0f kg = %.1f %% of Isp at our slope, against %.2f %% of thrust in the contour'%(1556+.4*500,(1556+.4*500)/S1,100*(2.0628/REF-1)))
# cost of early jump: thrust deficit integrated
def early(n,NPR1,k=.95,rate=200.):
    X=(n['ee']-n['eb'])*k/(n['CF']-n['CFb']); h1,h2=h_of(pc/NPR1),h_of(pc/X); J=0;h=h1
    while h<h2:
        lo,hi=modes(n,k,pc/atm(h)); m=779000-(3724+323)*(h/rate); J+=(lo-hi)*pc*At/m*(50/rate); h+=50
    return h1,h2,J
h1,h2,J=early(N['Turin optimum'],172); print(' early jump at %.1f km instead of %.1f km costs %.1f m/s = %.0f kg payload'%(h1/1e3,h2/1e3,J,J/-dp))
sec('5 FLIGHT TIME IN SNEAK TRANSITION')
for rate in (150,200,250):
    r=rate/8000.; print(' climb %d m/s: NPR grows %.1f %% a second ; 14-22 %% of NPR (planar models) lasts %.1f to %.1f s ; jump itself: see 6'%(rate,100*r,math.log(1.14)/r,math.log(1.22)/r))
sec('6 TIME SCALE of the jump: length over sound speed')
for nm,R,a in (('cold model',.01,349.),('flight',Rt,math.sqrt(1.14*8314/13.5*3600))): print(' %s Rt/a0 = %.2e s'%(nm,R/a))
print(' front between 0.02 and 0.2 a0 over 8.2 Rt (cold) and 17 Rt (flight): cold %.1f to %.1f ms, flight %.1f to %.1f ms'%(8.2/.2*2.87e-2,8.2/.02*2.87e-2,17/.2*8.6e-2,17/.02*8.6e-2))
sec('7 SIDE LOAD bound: half of the extension full, half empty')
def worst(R1,R2,L,dp): return dp*(R1+R2)*L   # 2*mean r*L*dp
dpm=1e5*(.95-49.5*.00476); print(' cold model 27.1:1 at the criterion NPR 49.5: bound %.0f N'%worst(.0336,.0521,.083,dpm))
for name,NPRt in (('Turin optimum',172),('DLR ext 1',266.5)):
    n=N[name]; pa=pc/NPRt; dpf=.95*pa-n['pe']*pc; F=worst(Rt*math.sqrt(n['eb']),Rt*math.sqrt(n['ee']),n['Le']*Rt,dpf); arm=(n['Lb']+.55*n['Le'])*Rt
    print(' flight %s at NPR %.0f: pa %.0f Pa, wall drop %.0f Pa, bound %.0f kN, at %.2f m from throat: %.0f kN m ; at 0.1/0.25 of bound %.0f/%.0f kN'%(name,NPRt,pa,dpf,F/1e3,arm,F*arm/1e3,.1*F/1e3,.25*F/1e3))
sec('8 HEAT at the kink: Bartz scaling and radiating skin')
T0=3600.;cst=2230.;Pr=.55;cp=3.9e3;mu=1.05e-4;Dt=2*Rt
hth=.026/Dt**.2*(mu**.2*cp/Pr**.6)*(pc/cst)**.8*(Dt/(1.0*Dt))**.1
for nm,e,M in (('before the kink, 50:1',50,3.82),('after the kink, same radius',50*0+0,4.263)):
    rv=(1/50)**.9 if e else None
    if e: h=hth*rv
    else:
        # mass flux falls with the fan: rho V ratio
        h=hth*(1/50)**.9*(G.rv(4.263)/G.rv(3.832))**.8
    Taw=T0*(1+Pr**(1/3)*.07*M*M)/(1+.07*M*M)
    q=h*(Taw-1100); print(' %s: h %.0f W/m2K, Taw %.0f K, q to an 1,100 K wall %.2f MW/m2'%(nm,h,Taw,q/1e6))
    for eta in (0,.5,.7,.85):
        Tf=700.;Ta=Taw-eta*(Taw-Tf); a,b=300,3500
        for _ in range(60):
            m=.5*(a+b)
            if h*(Ta-m)>2*.85*5.67e-8*m**4*1: a=m
            else:b=m
        print('    film effectiveness %.2f: drives %.0f K ; skin radiating both sides (0.85) settles at %.0f K'%(eta,Ta,a))
sec('9 SKIN BUCKLING, NASA SP-8007 rev 2 eq 25, sqrt(gamma)=0.75')
def pcr(E,t,r,L): return .926*E*.75/((r/t)**2.5*(L/r))
E9=150e9
for t in (1.0,1.5,2.0,3.0):
    print(' Haynes 230 at 900 C, r 1.3 m, t %.1f mm: free length for 2x a 15 kPa / 5 kPa crush: %.0f / %.0f mm ; mass %.1f kg/m2'%(t,1e3*1.3*.926*E9*.75/((1.3/(t*1e-3))**2.5*2*15e3),1e3*1.3*.926*E9*.75/((1.3/(t*1e-3))**2.5*2*5e3),8970*t*1e-3))
pa0=101325; print(' low-mode crush at the ground for k 0.95/0.75: %.1f / %.1f kPa ; high-mode crush at the jump (inside pe, outside pa at NPR 172): %.0f kPa'%(.05*pa0/1e3,.25*pa0/1e3,(pc/172-1.2531e-3*pc)/1e3))
sec('10 QUARTER-WAVE TONE, a/(4(L+e)), e = 0 to 0.5 L')
for nm,L,a in (('cold model',.083,345),('flight, 1.67 m',1.67,340),('flight, 2.32 m',2.32,340)): print(' %s: %.0f to %.0f Hz'%(nm,a/4/(1.5*L),a/4/L))
sec('11 ANGLE SENSITIVITY of the 1/M rule')
def crit(Mb,al,G): M=G.M(G.nu(Mb)+math.radians(al)); return 1/M/G.p(M)
for nm,Gx,Mb,al in (('cold, 7.2 deg',Gas(1.4),3.709,7.2),('flight, 11.46 deg',G,3.82,11.46)):
    c=crit(Mb,al,Gx); print(' %s: NPR %.1f, %.2f %% per 0.1 deg'%(nm,c,100*(crit(Mb,al+.1,Gx)/c-1)))
for g in (1.14,1.18,1.22): 
    Gx=Gas(g); a,b=1.5,8
    for _ in range(50):
        m=.5*(a+b)
        if Gx.eps(m)<44: a=m
        else: b=m
    print('  gamma %.2f, same area at wall start (1-D 44:1, M %.2f), 11.46 deg: NPR %.0f'%(g,a,crit(a,11.46,Gx)))
print(' frost: 1 % of wall pressure is about 1 % of NPR; a 1 deg smaller effective angle lowers the cold NPR by %.1f %%'.replace('1 % of wall','1 %% of wall').replace('about 1 % of','about 1 %% of')%(100*(1-crit(3.709,6.2,Gas(1.4))/crit(3.709,7.2,Gas(1.4)))))
sec('12 RIVAL: higher chamber pressure at the same exit diameter and exit wall pressure')
def CF1(e,G):
    a,b=1.01,20
    for _ in range(60):
        m=.5*(a+b)
        if G.eps(m)<e:a=m
        else:b=m
    return G.p(1)*2.14*1/(1) if 0 else (G.g*a*a+1)*G.p(a)*e
for p in (115.5,150,200,250):
    e=58.2*p/115.5; print(' %.0f bar: area ratio %.0f, vac CF %+.2f %% ; gas-generator share at 3 %% x pc/115.5 = %.1f %% , costs %.2f %% Isp if that gas gives half'%(p,e,100*(CF1(e,G)/CF1(58.2,G)-1),3*p/115.5,.5*3*(p/115.5-1)))
sec('13 COMPUTE')
for nm,c,st,us in (('axisymmetric point, 180k cells x 12k its x 4 us',180e3,12e3,4e-6),('fine 720k x 30k x 4 us',720e3,30e3,4e-6),('time-accurate jump 180k, 200k steps x 4 us',180e3,2e5,4e-6)): print(' %s = %.2f core-h'%(nm,c*st*us/3600))
for nm,c,T,d in (('DDES jump, 30M cells, 12 ms at 0.10 us',30e6,12e-3,1e-7),('DDES low mode, 60M, 15 ms at 0.06 us',60e6,15e-3,6e-8),('196M reference, 17.2 ms at 46.5 ns',196e6,17.2e-3,46.5e-9)): print(' %s: %.2e cell-steps ; card-hours at 1e8 cell-steps/s %.1f'%(nm,c*T/d,c*T/d/1e8/3600))
