#!/usr/bin/env python3
"""Hand sums behind flow-and-fire.md. Plain Python, one process, under a minute.
Usage: python3 -I flow_sums.py <dir with thermo30.dat Methane.json Oxygen.json ParaHydrogen.json>
Thermo: GRI-Mech 3.0 NASA-7 polynomials (fit range 200-3500 K; hotter states are extrapolated).
Fluids: reference Helmholtz equations with coefficients from the open CoolProp fluid files."""
import sys, json, math
D = sys.argv[1]; R = 8.314462618; ATM = 101325.0
W = {'C':12.011,'H':1.008,'O':15.999}
def load():
    L = open(D+'/thermo30.dat').read().split('\n'); sp = {}
    for i,l in enumerate(L):
        if len(l) > 79 and l[79] == '1':
            n = l[:18].split()[0]; el = {}
            for k in (24,29,34,39):
                s = l[k:k+2].strip()
                if s and s != '0': el[s] = int(float(l[k+2:k+5] or 0))
            t = ''.join(x[:75].ljust(75) for x in L[i+1:i+4]); a = [float(t[j:j+15]) for j in range(0,210,15)]
            sp[n] = (el, a[:7], a[7:14])
    return sp
SP = load()
def hs(n,T):
    a = SP[n][1] if T > 1000 else SP[n][2]
    h = a[0]+a[1]*T/2+a[2]*T*T/3+a[3]*T**3/4+a[4]*T**4/5+a[5]/T
    s = a[0]*math.log(T)+a[1]*T+a[2]*T*T/2+a[3]*T**3/3+a[4]*T**4/4+a[6]
    c = a[0]+a[1]*T+a[2]*T*T+a[3]*T**3+a[4]*T**4
    return h*R*T, s*R, c*R
def solve(A,b):
    n=len(b); M=[r[:]+[b[i]] for i,r in enumerate(A)]
    for i in range(n):
        p=max(range(i,n),key=lambda k:abs(M[k][i])); M[i],M[p]=M[p],M[i]
        for k in range(i+1,n):
            f=M[k][i]/M[i][i]
            for j in range(i,n+1): M[k][j]-=f*M[i][j]
    x=[0]*n
    for i in reversed(range(n)): x[i]=(M[i][n]-sum(M[i][j]*x[j] for j in range(i+1,n)))/M[i][i]
    return x
class Mix:
    """Equilibrium of an ideal-gas mixture: element potentials, 1 kg basis."""
    def __init__(s, names, b):   # b: kmol... mol of each element per kg
        s.n=names; s.b=b; s.E=list(b)
        s.a=[[SP[k][0].get(e,0) for e in s.E] for k in names]
        s.x0=[math.log(sum(b.values())/2/len(names))]*len(names); s.N0=math.log(sum(b.values())/2)
    def tp(s,T,p):
        g=[]
        for k in s.n:
            h,S,_=hs(k,T); g.append((h-T*S)/(R*T))
        x=s.x0[:]; LN=s.N0; m=len(s.E)
        for it in range(400):
            n=[math.exp(v) for v in x]; N=math.exp(LN)
            mu=[g[i]+x[i]-LN+math.log(p/ATM) for i in range(len(n))]
            A=[[sum(s.a[i][j]*s.a[i][k]*n[i] for i in range(len(n))) for k in range(m)]+[sum(s.a[i][j]*n[i] for i in range(len(n)))] for j in range(m)]
            r=[s.b[s.E[j]]-sum(s.a[i][j]*n[i] for i in range(len(n)))+sum(s.a[i][j]*n[i]*mu[i] for i in range(len(n))) for j in range(m)]
            A.append([sum(s.a[i][k]*n[i] for i in range(len(n))) for k in range(m)]+[sum(n)-N])
            r.append(N-sum(n)+sum(n[i]*mu[i] for i in range(len(n))))
            y=solve(A,r); dN=y[-1]
            d=[sum(s.a[i][k]*y[k] for k in range(m))+dN-mu[i] for i in range(len(n))]
            big=max([5*abs(dN)]+[abs(v) for i,v in enumerate(d) if x[i]-LN>-18.4]); f=min(1,2/big if big>0 else 1)
            for i,v in enumerate(d):
                if x[i]-LN<=-18.4 and v>0: f=min(f,abs((-x[i]+LN-9.2103)/(v-dN)) if v!=dN else f)
            x=[x[i]+f*d[i] for i in range(len(n))]; x=[max(v,-90) for v in x]; LN+=f*dN
            if big<1e-10: break
        s.x0=x; s.N0=LN; n=[math.exp(v) for v in x]
        return n
    def props(s,T,p,n):
        N=sum(n); H=S=C=0
        for i,k in enumerate(s.n):
            h,q,c=hs(k,T); H+=n[i]*h; C+=n[i]*c
            if n[i]>1e-30: S+=n[i]*(q-R*math.log(n[i]/N*p/ATM))
        return dict(h=H,s=S,cp=C,N=N,rho=p/(N*R*T),T=T,p=p,n=n)
    def find(s,key,val,p,T0,frozen=None):
        lo,hi=250.,5200.
        T=T0
        for _ in range(200):
            q=s.props(T,p,frozen or s.tp(T,p))
            if q[key]>val: hi=T
            else: lo=T
            if hi-lo<1e-6: break
            T=(lo+hi)/2
        return q
def sound(m,q,frozen=False):
    f=q['n'] if frozen else None; P=q['p']
    a=m.find('s',q['s'],P*1.001,q['T'],f); b=m.find('s',q['s'],P*0.999,q['T'],f)
    return math.sqrt((a['p']-b['p'])/(a['rho']-b['rho']))
CHO=['CH4','CO','CO2','H2','H2O','H','O','O2','OH','HO2']; HO=['H2','H2O','H','O','O2','OH','HO2','H2O2']
def reactants(fuel,of,h):        # mol elements per kg and enthalpy J/kg
    mf=1/(1+of); mo=of/(1+of); Wf=W['C']+4*W['H'] if fuel=='CH4' else 2*W['H']; Wo=2*W['O']
    nf=mf*1000/Wf; no=mo*1000/Wo; b={'H':(4 if fuel=='CH4' else 2)*nf,'O':2*no}
    if fuel=='CH4': b['C']=nf
    return b, nf*h[0]+no*h[1]
# liquid reactant enthalpies at the normal boiling point, J/mol
HL={'CH4':(-89233.,-12979.),'H2':(-9012.,-12979.)}
def rocket(fuel,of,pc,eps):
    b,h0=reactants(fuel,of,HL[fuel]); m=Mix(CHO if fuel=='CH4' else HO,b)
    c=m.find('h',h0,pc,3500); out={}
    for mode in ('eq','fr'):
        fz=c['n'] if mode=='fr' else None
        def st(p): 
            q=m.find('s',c['s'],p,c['T'],fz); q['u']=math.sqrt(max(0,2*(c['h']-q['h']))); q['G']=q['rho']*q['u']; return q
        lo,hi=.45*pc,.68*pc; g=(math.sqrt(5)-1)/2
        for _ in range(32):
            x1=hi-g*(hi-lo); x2=lo+g*(hi-lo)
            if st(x1)['G']>st(x2)['G']: hi=x2
            else: lo=x1
        t=st((lo+hi)/2); cs=pc/t['G']; r=[]
        for e in eps:
            lo,hi=1e-6*pc,t['p']*.98
            for _ in range(45):
                pm=math.sqrt(lo*hi)
                if t['G']/st(pm)['G']>e: lo=pm
                else: hi=pm
            q=st(math.sqrt(lo*hi)); r.append((e,(q['u']+q['p']/q['G'])/9.80665,q['T'],q['p']))
        out[mode]=(cs,t,r)
    return m,c,out
print('== 1. Equilibrium versus frozen, liquid reactants at boiling point')
EPS=(35,100)
for fuel,of,pc in (('CH4',3.6,20e5),('CH4',3.6,80e5),('CH4',3.6,300e5),('H2',6.0,20e5),('H2',6.0,200e5)):
    m,c,o=rocket(fuel,of,pc,EPS); a=sound(m,c); 
    gs=a*a*c['rho']/pc
    print(f"{fuel}/O2 O/F {of} pc {pc/1e5:.0f} bar: Tc {c['T']:.0f} K, M {1000/c['N']:.2f}, gamma_s {gs:.3f}, a {a:.0f} m/s, c* eq {o['eq'][0]:.0f} fr {o['fr'][0]:.0f} m/s")
    for i,e in enumerate(EPS): print(f"    eps {e}: Isp,vac eq {o['eq'][2][i][1]:.1f} s (Te {o['eq'][2][i][2]:.0f} K)  frozen {o['fr'][2][i][1]:.1f} s  gap {o['eq'][2][i][1]-o['fr'][2][i][1]:.1f} s")
    if pc in (300e5,200e5):
        t=o['eq'][1]; Tw=800.; h0=c['h']; rf=.9; haw=t['h']+rf*(h0-t['h'])
        hwe=m.props(Tw,t['p'],m.tp(Tw,t['p']))['h']; hwf=m.props(Tw,t['p'],t['n'])['h']; Taw=c['T']*.985
        cpt=t['cp']; cpr=m.props(.5*(Taw+Tw),t['p'],t['n'])['cp']
        print(f"    throat T {t['T']:.0f} K, wall 800 K, driving potential in MJ/kg: enthalpy, wall gas at equilibrium {(haw-hwe)/1e6:.2f}; enthalpy, throat composition frozen to the wall {(haw-hwf)/1e6:.2f}; frozen cp(T_throat) dT {cpt*(Taw-Tw)/1e6:.2f}; frozen cp(T_ref) dT {cpr*(Taw-Tw)/1e6:.2f}")
print('== 2. Chapman-Jouguet, gaseous reactants at 298.15 K')
def cj(fuel,phi,p1,T1=298.15):
    of=phi and (4.0 if fuel=='CH4' else 8.0)*0.99985/phi
    hf=(hs('CH4',T1)[0] if fuel=='CH4' else hs('H2',T1)[0], hs('O2',T1)[0]); b,h1=reactants(fuel,of,hf); m=Mix(CHO if fuel=='CH4' else HO,b)
    n1=sum((b['H']/(4 if fuel=='CH4' else 2), b['O']/2)); rho1=p1/(n1*R*T1); best=None
    def hug(r):  # density ratio r: find T with h2-h1=.5(p2-p1)(v1+v2)
        lo,hi=1500.,6000.; v1=1/rho1; v2=v1/r
        for _ in range(45):
            T=(lo+hi)/2; p2=p1*20
            for _ in range(12):
                n=m.tp(T,p2); p2n=sum(n)*R*T/v2
                if abs(p2n-p2)<1e-7*p2: break
                p2=p2n
            q=m.props(T,p2,n)
            if q['h']-h1-.5*(p2-p1)*(v1+v2)>0: hi=T
            else: lo=T
        q['D']=math.sqrt((p2-p1)/(v1-v2))*v1; return q
    lo,hi=1.6,2.0; g=(math.sqrt(5)-1)/2
    for _ in range(18):
        a,c_=hi-g*(hi-lo),lo+g*(hi-lo)
        if hug(a)['D']<hug(c_)['D']: hi=c_
        else: lo=a
    q=hug((lo+hi)/2); return q
for fuel,phi,p1 in (('H2',1,1.01325e5),('CH4',1,1.01325e5),('CH4',1.1,10e5)):
    q=cj(fuel,phi,p1); print(f"{fuel}/O2 phi {phi} p1 {p1/1e5:.1f} bar: D_CJ {q['D']:.0f} m/s, p2/p1 {q['p']/p1:.1f}, T2 {q['T']:.0f} K")
print('== 3. Fluids: reference equation against Peng-Robinson and SRK')
class Helm:
    def __init__(s,f):
        d=json.load(open(D+'/'+f)); e=d['EOS'][0]; s.e=e; s.Rg=e['gas_constant']; r=e['STATES']['reducing']; s.Tr=r['T']; s.rr=r['rhomolar']; s.M=e['molar_mass']; s.w=e['acentric']
        c=d['STATES']['critical']; s.Tc=c['T']; s.pc=c['p']
    def ar(s,tau,de):
        out=[0]*6
        for b in s.e['alphar']:
            k=b['type']
            for i in range(len(b['n'])):
                n,dd,t=b['n'][i],b['d'][i],b['t'][i]
                if k=='ResidualHelmholtzPower':
                    l=b['l'][i]; ex=math.exp(-de**l) if l else 1.; f=n*de**dd*tau**t*ex; q=dd-(l*de**l if l else 0)
                    d1=f*q/de; d2=f*(q*(q-1)-(l*l*de**l if l else 0))/de**2
                    t1=f*t/tau; t2=f*t*(t-1)/tau**2; dt=d1*t/tau
                elif k=='ResidualHelmholtzGaussian':
                    et,ep,be,ga=b['eta'][i],b['epsilon'][i],b['beta'][i],b['gamma'][i]
                    f=n*de**dd*tau**t*math.exp(-et*(de-ep)**2-be*(tau-ga)**2); qd=dd/de-2*et*(de-ep); qt=t/tau-2*be*(tau-ga)
                    d1=f*qd; d2=f*(qd*qd-dd/de**2-2*et); t1=f*qt; t2=f*(qt*qt-t/tau**2-2*be); dt=f*qd*qt
                else: raise SystemExit('term '+k)
                for j,v in enumerate((f,d1,d2,t1,t2,dt)): out[j]+=v
        return out
    def p(s,T,r): 
        de=r/s.rr; return r*s.Rg*T*(1+de*s.ar(s.Tr/T,de)[1])
    def rho(s,T,p):     # single phase above p_c: bisection
        lo,hi=1e-3,3.6*s.rr
        if T<s.Tc:          # below T_c the isotherm loops: walk down from the dense side to the liquid root
            hi=3.3*s.rr
            while s.p(T,hi*.99)>p: hi*=.99
            lo=hi*.98
        for _ in range(80):
            m=(lo+hi)/2
            if s.p(T,m)>p: hi=m
            else: lo=m
        return m
    def cp0(s,T):
        c=1.0
        for b in s.e['alpha0']:
            k=b['type']
            if k=='IdealGasHelmholtzLogTau': c+=b['a']
            elif k.startswith('IdealGasHelmholtzPlanckEinstein'):
                if k=='IdealGasHelmholtzPlanckEinsteinFunctionT': th=[v/T for v in b['v']]
                elif k=='IdealGasHelmholtzPlanckEinstein': th=[v*s.Tr/T for v in b['t']]
                else:
                    for n,t,cc,dd in zip(b['n'],b['t'],b['c'],b['d']):
                        z=t*s.Tr/T; x=math.exp(z); c+=-n*z*z*cc*dd*x/(cc+dd*x)**2*1
                    continue
                for n,x in zip(b['n'],th): c+=n*x*x*math.exp(-x)/(1-math.exp(-x))**2
            elif k=='IdealGasHelmholtzPower':
                for n,t in zip(b['n'],b['t']): c+=-n*t*(t-1)*(s.Tr/T)**t
        return c
    def cp(s,T,r):
        ta=s.Tr/T; de=r/s.rr; a=s.ar(ta,de); cv=s.cp0(T)-1-ta*ta*a[4]
        return s.Rg*(cv+(1+de*a[1]-de*ta*a[5])**2/(1+2*de*a[1]+de*de*a[2]))/s.M
def cubic(f,T,p,kind):
    Tr=T/f.Tc; w=f.w
    if kind=='PR': m=.37464+1.54226*w-.26992*w*w; Oa,Ob,u,v=.45724,.0778,2,-1
    else: m=.48+1.574*w-.176*w*w; Oa,Ob,u,v=.42748,.08664,1,0
    al=(1+m*(1-math.sqrt(Tr)))**2; a=Oa*R*R*f.Tc**2/f.pc*al; b=Ob*R*f.Tc/f.pc
    lo,hi=b*1.00001,R*T/p*20+5*b
    P=lambda V:R*T/(V-b)-a/(V*V+u*b*V+v*b*b)
    N=4000; V0=lo; roots=[]
    for i in range(1,N+1):
        V1=lo*(hi/lo)**(i/N)
        if (P(V0)-p)*(P(V1)-p)<=0:
            x,y=V0,V1
            for _ in range(60):
                z=(x+y)/2
                if (P(x)-p)*(P(z)-p)<=0: y=z
                else: x=z
            roots.append(z)
        V0=V1
    return 1/roots[0]
F={k:Helm(k+'.json') for k in ('Methane','Oxygen','ParaHydrogen')}
print('check: methane 300 K 100 bar',f"{F['Methane'].rho(300,1e7)*F['Methane'].M:.3f} kg/m3")
for k,Ts,Ps in (('Methane',(120,150,190,220,300,500),(60,100,300)),('Oxygen',(90,120,155,180,250,600),(60,100,300)),('ParaHydrogen',(25,40,60,100,300),(60,200,400))):
    f=F[k]
    for P in Ps:
        row=[]
        for T in Ts:
            r=f.rho(T,P*1e5); row.append(f"{T}K {r*f.M:.0f} PR{100*(cubic(f,T,P*1e5,'PR')/r-1):+.0f}% SRK{100*(cubic(f,T,P*1e5,'SRK')/r-1):+.0f}%")
        print(f"{k} {P} bar (p_r {P*1e5/f.pc:.1f}): "+'; '.join(row))
    row=[]
    for pr in (1.05,1.5,2,3,4,6):
        best=(0,0); T=f.Tc
        while T<f.Tc*2.2:
            c=f.cp(T,f.rho(T,pr*f.pc)); best=max(best,(c,T)); T+=f.Tc*.004
        row.append(f"p_r {pr}: T/Tc {best[1]/f.Tc:.3f}, cp max {best[0]/1000:.1f} kJ/kg/K")
    print(f"  {k} cp ridge: "+'; '.join(row))
print('== 4. Preburners and the full-flow power balance (gas-phase equilibrium, products only)')
for of in (0.15,0.2,0.25,0.3):
    b,h0=reactants('CH4',of,HL['CH4']); m=Mix(CHO,b); q=m.find('h',h0,450e5,900); a=m.find('T',q['T'],450e5,900)
    print(f"  fuel-rich O/F {of}: equilibrium T {q['T']:.0f} K, frozen cp {q['cp']:.0f}, M {1000/q['N']:.1f}, CH4 left {q['n'][0]/q['N']:.2f} mol (gas-phase equilibrium without soot; real CH4 cracks slowly)")
for of in (45,55,65):
    b,h0=reactants('CH4',of,HL['CH4']); m=Mix(CHO,b); q=m.find('h',h0,500e5,800); print(f"  ox-rich O/F {of}: T {q['T']:.0f} K, frozen cp {q['cp']:.0f}, M {1000/q['N']:.1f}")
_pb={}
def pb(of):
    if of not in _pb:
        b,h0=reactants('CH4',of,HL['CH4']); m=Mix(CHO,b); q=m.find('h',h0,450e5,850); _pb[of]=(q['cp'],q['T'],q['cp']/(q['cp']-q['N']*R))
    return _pb[of]
def shaft(pc,mp,rho,etaP,extra,mt,gas,etaT,back=1.12,drop=1.18):
    """One shaft: smallest turbine pressure ratio that closes pump power = turbine power. back: turbine exit over p_c; drop: pump exit over preburner."""
    cp,T,g=gas; best=None
    for i in range(1,900):
        x=1+i*.005; w=mp*(pc*back*x*drop+extra)/rho/etaP; t=mt*etaT*cp*T*(1-x**(-(g-1)/g))
        if t>=w: return x,w
    return None
def ffsc(pc,of,oft,ofo,dn=0.):
    mf=1/(1+of); mo=1-mf; mfo=(mo-oft*mf)/(ofo-oft); mff=mf-mfo; moo=ofo*mfo; mof=oft*mff
    F=shaft(pc,mf,425.,.72+dn,120e5,mff+mof,pb(oft),.78+dn); O=shaft(pc,mo,1140.,.76+dn,0.,moo+mfo,pb(ofo),.78+dn)
    return F,O
for oft,ofo in ((.2,60),(.25,55),(.3,50)):
    for dn in (0.,.05):
        row=[]
        for pc in (100,200,250,300,350):
            F,O=ffsc(pc*1e5,3.6,oft,ofo,dn)
            row.append(f"{pc} bar: fuel "+(f"PR {F[0]:.2f}, preburner {pc*1.12*F[0]:.0f}, pump {pc*1.12*F[0]*1.18+120:.0f} bar, {F[1]/1e3:.0f} kW/(kg/s)" if F else "does not close")+"; ox "+(f"PR {O[0]:.2f}, preburner {pc*1.12*O[0]:.0f}, pump {pc*1.12*O[0]*1.18:.0f} bar, {O[1]/1e3:.0f}" if O else "does not close"))
        print(f"  FFSC preburner O/F {oft} ({pb(oft)[1]:.0f} K) / {ofo} ({pb(ofo)[1]:.0f} K), efficiencies {'base' if not dn else '+5 points'}:"); print('\n'.join('     '+r for r in row))
print('== 5. Acoustics')
aL=[('1T',1.8412),('2T',3.0542),('1R',3.8317),('3T',4.2012),('1T1R',5.3314)]
for nm,c_,Rr,L in (('methane 300 bar chamber, R 0.13 m, L 0.35 m',1230,.13,.35),('hydrogen 200 bar chamber, R 0.225 m, L 0.35 m',1560,.225,.35)):
    print('  '+nm+': '+', '.join(f"{n} {x*c_/(2*math.pi*Rr):.0f} Hz" for n,x in aL)+f", 1L closed-closed {c_/2/L:.0f} Hz")
print('== 6. Separation: p_sep/p_a'); 
for M in (2.5,3,3.5,4,4.5,5): print(f"  M {M}: Summerfield 0.40, Schmucker {(1.88*M-1)**-.64:.3f}, Stark {1/M:.3f}, Schmucker/Stark {(1.88*M-1)**-.64*M:.2f}")
print('== 7. Solid motor')
for n in (.3,.35,.5,.7): print(f"  n {n}: 1 % more burning area gives {100*(1.01**(1/(1-n))-1):.2f} % pressure; sigma_p 0.0018/K gives pi_K {.0018/(1-n)*100:.3f} %/K, 25 K is {100*(math.exp(.0018/(1-n)*25)-1):.1f} % pressure")
mu=9e-5; rp=2100.
for d in (1,3,6,10,20): 
    tp=rp*(d*1e-6)**2/(18*mu); print(f"  alumina {d} um: tau_p {tp*1e6:.2f} us; Stokes with R_t/a* : R_t 0.05 m {tp/(.05/1000):.3f}, R_t 0.68 m {tp/(.68/1000):.4f}")
print('  Level set, square port side 1 burning outward by w=0.25: exact perimeter 4+2 pi w')
def sweep(N,w=.25,Lb=1.0):
    h=2*Lb/N; big=9.; u=[[big]*(N+1) for _ in range(N+1)]; fix=[[False]*(N+1) for _ in range(N+1)]
    for i in range(N+1):
        for j in range(N+1):
            x=abs(-Lb+i*h); y=abs(-Lb+j*h); m=max(x,y)-.5
            if m<=0: u[i][j]=m; fix[i][j]=True
            elif m<=h*1.01: u[i][j]=math.hypot(max(x-.5,0),max(y-.5,0)); fix[i][j]=True
    for it in range(2):
        for sx in (1,-1):
            for sy in (1,-1):
                for i in (range(N+1) if sx>0 else range(N,-1,-1)):
                    ui=u[i]
                    for j in (range(N+1) if sy>0 else range(N,-1,-1)):
                        if fix[i][j]: continue
                        a=min(u[i-1][j] if i else big,u[i+1][j] if i<N else big); b=min(ui[j-1] if j else big,ui[j+1] if j<N else big)
                        v=min(a,b)+h if abs(a-b)>=h else (a+b+math.sqrt(2*h*h-(a-b)**2))/2
                        if v<ui[j]: ui[j]=v
    P=0.     # marching squares at level w
    for i in range(N):
        for j in range(N):
            c=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]; q=[]
            for k in range(4):
                a,b=c[k],c[(k+1)%4]; fa=u[a[0]][a[1]]-w; fb=u[b[0]][b[1]]-w
                if (fa<0)!=(fb<0): t=fa/(fa-fb); q.append((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
            for k in range(0,len(q)-1,2): P+=h*math.hypot(q[k][0]-q[k+1][0],q[k][1]-q[k+1][1])
    return P
ex=4+2*math.pi*.25; pr=None
for N in (40,80,160,240):
    P=sweep(N); print(f"    N {N}: perimeter {P:.5f} exact {ex:.5f} error {100*(P/ex-1):+.3f} %"); 
print('== 8. Plume'); 
for p0,pa in ((300,1),(300,.01),(80,1)): print(f"  p0 {p0} bar, pa {pa} bar: sonic-orifice Mach disk at {0.67*math.sqrt(p0/pa):.1f} diameters")
print('== 9. GCI worked example, r=2'); f1,f2,f3=0.97050,0.96854,0.96178
p=math.log((f3-f2)/(f2-f1))/math.log(2); g1=1.25*abs((f2-f1)/f1)/(2**p-1); g2=1.25*abs((f3-f2)/f2)/(2**p-1); print(f"  p {p:.3f}, extrapolated {f1+(f1-f2)/(2**p-1):.5f}, GCI fine {100*g1:.3f} %, coarse {100*g2:.3f} %, ratio test {g2/(2**p*g1):.3f}")
