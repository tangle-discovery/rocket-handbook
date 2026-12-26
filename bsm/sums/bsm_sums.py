#!/usr/bin/env python3
"""BSM hand sums. Plain Python. Inputs are public: NTRS 19950018020 (traces, figs 5.2-1..4),
19850008633 (table 1, 2), 20020016724 (throat 3.13 in), 19820014433 (fig 2-4 drawing).
Traces were read by eye from the printed plots: +-1.5 % of full scale. Simulation of history only."""
import math,random
IN=0.0254; LBF=4.4482216; LBM=0.45359237; PSI=6894.757; G0=9.80665
At_in=math.pi/4*3.13**2; At=At_in*IN**2
hot=[(0,15),(.02,30),(.04,1000),(.05,1650),(.07,1860),(.10,1930),(.13,1905),(.2,1925),(.25,1945),(.35,1950),(.5,1935),(.6,1915),(.65,1875),(.68,1840),(.70,1700),(.725,1500),(.75,1230),(.78,980),(.81,740),(.85,560),(.9,370),(.95,285),(1.0,225),(1.1,150),(1.19,105),(1.35,65),(1.5,48),(1.77,35),(2.0,25)]
cold=[(0,15),(.03,30),(.05,700),(.06,1400),(.07,1550),(.10,1620),(.15,1595),(.2,1600),(.3,1640),(.4,1655),(.6,1663),(.7,1660),(.75,1650),(.80,1600),(.83,1500),(.86,1250),(.9,1000),(.95,740),(1.0,500),(1.05,360),(1.1,270),(1.18,185),(1.35,100),(1.5,65),(1.77,45),(2.0,35)]
def lin(tr,t):
    if t<=tr[0][0]: return tr[0][1]
    for (a,b),(c,d) in zip(tr,tr[1:]):
        if t<=c: return b+(d-b)*(t-a)/(c-a)
    return tr[-1][1]
def integ(tr): return sum((b+d)/2*(c-a) for (a,b),(c,d) in zip(tr,tr[1:]))
def line(*a): print(*a)
line("== 1 throat",f"At={At_in:.3f} in2 = {At*1e4:.2f} cm2")
M={'hot':dict(tr=hot,m=76.7,wat=.612,Iw=14600,Ia=18455,F=23874,T=129.5,tt=.781,pe=1886),'cold':dict(tr=cold,m=77.3,wat=.736,Iw=14866,Ia=18415,F=20211,T=22.2,tt=.937,pe=1617)}
for k,d in M.items():
    I=integ(d['tr']); d['int']=I
    cs=I*PSI*At/(d['m']*LBM); d['cs']=cs
    pw=(1932 if k=='hot' else 1645)
    line(f"== 2 {k}: int P dt={I:.0f} psia.s, c*={cs:.0f} m/s ({cs/.3048:.0f} ft/s), Isp(action)={d['Ia']/d['m']:.1f} s, Cf(web, mean P {pw})={d['F']/(pw*At_in):.3f}, Cf(action)={d['Ia']/(I*At_in):.3f}, F*WAT/Iw={d['F']*d['wat']/d['Iw']:.4f}, after-web impulse={(d['Ia']-d['Iw'])/d['Ia']*100:.1f} %")
nr=math.log(M['hot']['wat']/M['cold']['wat'])
line("== 3 temperature: d ln P/dT (1932/1645) =",f"{math.log(1932/1645)/(129.5-22.2)*100:.3f} %/F = {math.log(1932/1645)/(129.5-22.2)*180:.3f} %/K; d ln t/dT = {nr/(107.3)*100:.3f} %/F; pi_K->sigma_p=(1-n)*pi_K with n=.45: {.55*math.log(1932/1645)/107.3*100:.4f} %/F")
def noz(g,eps,sup=True):
    f=lambda m:(1/m)*((2/(g+1))*(1+(g-1)/2*m*m))**((g+1)/(2*(g-1)))-eps
    a,b=(1.0001,12) if sup else (1e-5,.9999)
    for _ in range(200):
        c=(a+b)/2
        if (f(c)>0)==(not sup): a=c
        else: b=c
    return (a+b)/2
def cf(g,eps,pc,pa):
    m=noz(g,eps); pr=(1+(g-1)/2*m*m)**(-g/(g-1))
    c=math.sqrt(2*g*g/(g-1)*(2/(g+1))**((g+1)/(g-1))*(1-pr**((g-1)/g)))+(pr-pa/pc)*eps
    return c,m,pr
for g in (1.18,1.22):
  for eps in (5.0,6.0,7.0):
    c,m,pr=cf(g,eps,1932,14.6); cv,_,_=cf(g,eps,1932,.03)
    line(f"== 4 Cf ideal g={g} eps={eps}: sea level {c:.3f}, 140 kft {cv:.3f}, Me={m:.2f}, pe={pr*1932:.1f} psia, vac gain {(cv/c-1)*100:.1f} %")
def nu(g,m): k=math.sqrt((g+1)/(g-1)); return math.degrees(k*math.atan(math.sqrt((g-1)/(g+1)*(m*m-1)))-math.atan(math.sqrt(m*m-1)))
for g in (1.18,1.22,1.30):
    m=noz(g,6.0); numax=90*(math.sqrt((g+1)/(g-1))-1)
    pr=(1+(g-1)/2*m*m)**(-g/(g-1)); mj=math.sqrt(2/(g-1)*((1932/.03)**((g-1)/g)-1))
    line(f"== 5 plume g={g}: lip turn to vacuum {numax-nu(g,m):.0f} deg; to 0.03 psia {nu(g,mj)-nu(g,m):.0f} deg; add the wall angle; pe/pa={pr*1932/.03:.0f}")
# grain burnback, half sector of a slotted grain, minimum distance method
def table(Rb,s,Rt,Rc,N,L,nd=150,ncell=110):
    half=math.pi/N; rf=min(s*.95,.2)
    cells=[];dr=(Rc-Rb)/ncell
    for i in range(ncell):
        r=Rb+(i+.5)*dr; na=max(4,int(half*r/dr)); da=half/na
        for j in range(na):
            th=(j+.5)*da; x=r*math.cos(th); y=r*math.sin(th)   # slot axis along x
            if y<s and x<Rt-s: continue
            if x>=Rt-s and math.hypot(x-(Rt-s),y)<s: continue
            dist=r-Rb if th>math.asin(min(1,s/Rb)) else 9
            xc=min(max(x,math.sqrt(max(Rb*Rb-s*s,0))),Rt-s)
            dist=min(dist,math.hypot(x-xc,y-s) if y>=s else 9)
            if x>=Rt-s: dist=min(dist,math.hypot(x-(Rt-s),y)-s)
            cells.append((dist,r*dr*da))
    A0=sum(a for _,a in cells)*2*N; ym=max(c[0] for c in cells)+1e-6
    h=ym/nd; bins=[0]*nd
    for dd,a in cells: bins[min(nd-1,int(max(dd,0)/h))]+=a*2*N
    A=[A0]
    for b in bins: A.append(A[-1]-b)
    per=[b/h for b in bins]
    for _ in range(2): per=[(per[max(i-1,0)]+per[i]*2+per[min(i+1,nd-1)])/4 for i in range(nd)]
    return A0,ym,h,A,per
rho=.0614*LBM/IN**3; n=.45
def run(tab,L,a,cs,V0,tend=1.6,dt=5e-4,tig=.045,er=0):
    A0,ym,h,A,per=tab; Gam2=.42
    y=0;P=15*PSI;t=0;out=[];burn=0
    while t<tend:
        if t>tig and y<ym:
            i=min(len(per)-1,int(y/h)); Ab=per[i]*max(L-y,0)+A[i]
            r=a*(max(P,1e5)/PSI/1500)**n
        else: Ab=0;r=0
        mg=rho*Ab*IN**2*r*IN
        V=V0+(A0*L-(A[min(len(A)-1,int(y/h))]*max(L-y,0)))*IN**3
        RT=cs*cs*Gam2
        Pq=P
        if t<tig: P=15*PSI
        else:
            k=RT/V*dt; P=(P+k*mg)/(1+k*At/cs)
        y+=r*dt; burn+=mg*dt; t+=dt; out.append((t,P/PSI))
    return out,burn
def metrics(out,tr):
    e=0;c=0
    for t in [.12+.02*i for i in range(55)]:
        p=out[min(len(out)-1,int(t/5e-4))][1]; q=lin(tr,t); e+=(p-q)**2;c+=1
    return math.sqrt(e/c)
random.seed(4)
Rc=5.88; L=19.6
best=None
def evalg(v,full=False):
    Rb,s,Rt,ah,ac=v
    if not(2.6<Rb<3.8 and .1<s<.4 and Rb+1<Rt<Rc-.3 and s<Rb*math.sin(math.pi/16)*.9): return 1e9
    tab=table(Rb,s,Rt,Rc,16,L,nd=70,ncell=36 if not full else 110)
    m=tab[0]*L*.0614
    V0=(math.pi*Rc*Rc*L-tab[0]*L+250)*IN**3
    e=0;res=[]
    for k,a in (('hot',ah),('cold',ac)):
        o,b=run(tab,L,a,M[k]['cs'],V0,dt=5e-4); r=metrics(o,M[k]['tr']); e+=r; res.append((r,o))
    cost=e+40*abs(m-77.0)
    return (cost,m,tab,res,V0) if full else cost
v=[3.15,.22,5.35,.90,.80]; c0=evalg(v); step=[.12,.03,.12,.03,.03]
for it in range(150):
    w=[x+random.gauss(0,s) for x,s in zip(v,step)]; c=evalg(w)
    if c<c0: v,c0=w,c
    if it%40==39: step=[s*.6 for s in step]
cost,m,tab,res,V0=evalg(v,True)
A0,ym,h,A,per=tab
port=math.pi*Rc**2-A0; ig=math.pi*.75**2
Ab0=per[2]*L+A0
line(f"== 6 fitted grain (N=16 slots, L={L} in assumed, case bore radius {Rc}): bore radius {v[0]:.2f} in, slot width {2*v[1]:.2f} in, slot tip radius {v[2]:.2f} in, outer web {Rc-v[2]:.2f} in; r at 1500 psia hot {v[3]:.3f} cold {v[4]:.3f} in/s; mass {m:.1f} lbm; max burn distance {ym:.2f} in")
line(f"   rms error hot {res[0][0]:.0f} psi, cold {res[1][0]:.0f} psi; burning area start {Ab0:.0f} in2; Kn={Ab0/At_in:.0f}; wetted perimeter {per[2]:.0f} in")
line("   Ab(y)/Ab0:",[round((per[min(len(per)-1,int(f*len(per)))]*(L-f*ym)+A[int(f*(len(A)-1))])/Ab0,2) for f in [0.03,.1,.2,.3,.4,.5,.6,.7,.8,.9,.98]])
for k,(r,o) in zip(('hot','cold'),res): line("  ",k,"model P at t:",[(round(t,2),int(o[int(t/5e-4)][1]),int(lin(M[k]['tr'],t))) for t in (.12,.2,.35,.5,.6,.7,.75,.8,.9,1.0,1.2)])
Ap=port-ig; md=23874/240.6
g=1.2
mp=noz(g,Ap/At_in,False)
line(f"== 7 port area {Ap:.1f} in2, port/throat {Ap/At_in:.2f}, throat/port J={At_in/Ap:.3f}, aft port Mach {mp:.3f}, mass flow {md:.0f} lbm/s, flux G={md/Ap:.2f} lbm/s/in2 = {md*LBM/(Ap*IN**2):.0f} kg/m2/s; head-to-aft static drop about {g*mp*mp*100:.1f} % of P; dynamic head {g/2*mp*mp*1932:.0f} psi")
G=md*LBM/(Ap*IN**2); Dh=4*Ap/per[2]*IN; r0=.98*IN
for beta in (53,70):
    re=2.86e-5*G**.8/Dh**.2*math.exp(-beta*r0*rho/G); line(f"== 8 Lenoir-Robillard at the aft end t=0: alpha 2.86e-5, beta {beta}: added rate {re*1000:.2f} mm/s on {r0*1000:.1f} mm/s = {re/r0*100:.1f} %; Dh={Dh*1000:.0f} mm")
VF=(math.pi*Rc**2*L+250)*IN**3; cs=M['hot']['cs']
line(f"== 9 free volume at burnout {VF*1000:.1f} L, L*={VF/At:.2f} m, blowdown time constant {VF/(At*cs*.42)*1000:.1f} ms; start {V0*1000:.1f} L, {V0/(At*cs*.42)*1000:.1f} ms")
a=cs*math.sqrt(1.2)*math.sqrt(.42)
line(f"== 10 sound speed {a:.0f} m/s; 1L (0.55 m closed) {a/2/.55:.0f} Hz; 1T at bore 80 mm {1.8412*a/(2*math.pi*.080):.0f} Hz; 1T at full case bore {1.8412*a/(2*math.pi*Rc*IN):.0f} Hz")
line(f"== 11 blow-off at MEOP 2220 psi on {Rc} in radius: {2220*math.pi*Rc**2:.0f} lbf; hoop stress t=.35/.45/.50 in:",[round(2220*(6.425-t)/t/1000,1) for t in (.35,.45,.50)],"ksi; nozzle side load F*sin20 =",round(24199*math.sin(math.radians(20))),"lbf")
line(f"== 12 alumina: 2 % Al -> {2*101.96/53.96:.2f} % Al2O3; {77*.0378:.2f} lbm per motor, {16*77*.0378:.0f} lbm for sixteen")
# throat conduction: graphite, explicit 1D
k_=95.;rc=1760*1700.;h_=None
D=3.13*IN;mu=9e-5;cp=2000.;Pr=.5;Tr=2900.
h_=.026/D**.2*(mu**.2*cp/Pr**.6)*(1932*PSI/cs)**.8
for hh in (h_,h_*.6):
    for kk in (95.,55.):
        N=100;dx=.02/N;T=[322.]*N;al=kk/rc;dt=.4*dx*dx/al;t=0
        while t<.9:
            f=hh*(Tr-T[0]) if t<.7 else 0
            q=[f]+[kk*(T[i]-T[i+1])/dx for i in range(N-1)]+[0]
            T=[T[i]+dt/(rc*dx)*(q[i]-q[i+1]) for i in range(N)]; t+=dt
            if abs(t-.7)<dt/2+1e-12: T7=T[0]
        line(f"== 13 throat wall: h={hh/1000:.1f} kW/m2K k={kk}: at 0.7 s {T7:.0f} K ({T7*1.8-459.67:.0f} F), at 0.9 s {T[0]:.0f} K ({T[0]*1.8-459.67:.0f} F), 10 mm deep {T[50]:.0f} K")
ms=79406.;Ls=45.4;Iy=ms*Ls**2/12; J1=18415*LBF; c40=math.cos(math.radians(40))
line(f"== 14 booster: mass {ms} kg, slender yaw inertia {Iy:.2e} kg m2; 8 motors: lateral dv={8*J1*c40/ms:.2f} m/s, lateral accel while burning={8*20211*LBF*c40/ms:.2f} m/s2, lateral move at 1.0 s about {.5*8*20211*LBF*c40/ms*(1-.05)**2*0.95:.1f} m")
for cg in (1100,1200,1300):
    af=(cg-293.5)*IN;aa=(1884.5-cg)*IN;F=20211*LBF*c40
    line(f"   cg station {cg}: yaw rate at web end all eight {math.degrees((4*af-4*aa)*F*.736/Iy):+.1f} deg/s, one forward out {math.degrees((3*af-4*aa)*F*.736/Iy):+.1f}, one aft out {math.degrees((4*af-3*aa)*F*.736/Iy):+.1f}")
