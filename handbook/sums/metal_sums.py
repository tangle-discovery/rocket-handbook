# Hand sums for the handbook, part two. Plain Python, numpy only for arrays. Run: python3 metal_sums.py > metal_sums.txt
import math, random, csv, os
import numpy as np
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'inputs')
g=9.80665
def h(n,t): print(f"\n[sum {n}] {t}")
# 1 unit conversions
h(1,"specific speed units")
gpm=6.30902e-5; ft=0.3048
f=(2*math.pi/60)*math.sqrt(gpm)/(g*ft)**0.75
print("Omega_s = Ns_US *",f," i.e. 1 dimensionless =",1/f,"US")
for n in (800,1000,2000,3000,10000,40000,70000): print(n,'US ->',round(n*f,3))
# 2 volumetric B-factor from NIST saturation tables
h(2,"thermodynamic B-factor, head drop per unit vapour/liquid volume ratio")
def nist(n):
    r=list(csv.reader(open(os.path.join(S,f'nist_{n}.tsv')),delimiter='\t')); H=r[0]; 
    return [dict(zip(H,[float(x) if x.replace('.','').replace('-','').replace('e','').replace('+','').isdigit() else x for x in q])) for q in r[1:]]
for n,ts in (('ph2',(20,22,24)),('o2',(90,95)),('ch4',(110,120))):
    T=nist(n)
    for a,b in zip(T,T[1:]):
        t=a['Temperature (K)']
        if t in ts:
            dT=b['Temperature (K)']-t
            L=a['Enthalpy (v, kJ/kg)']-a['Enthalpy (l, kJ/kg)']; rl=a['Density (l, kg/m3)']; rv=a['Density (v, kg/m3)']; cp=a['Cp (l, J/g*K)']
            dTB=rv/rl*L/cp          # K of cooling for cavity volume ratio B=1
            dhdT=(b['Pressure (MPa)']-a['Pressure (MPa)'])*1e6/dT/rl/g
            print(n,t,'K pv',a['Pressure (MPa)'],'MPa rho_l',rl,'rho_v',rv,'dT at B=1',round(dTB,3),'K; dh_v/dT',round(dhdT,2),'m/K; head at B=1',round(dTB*dhdT,1),'m')
# 3 inducer: Brumfield optimum
h(3,"Brumfield optimum: S'ss max=5055/((1+K)^.25 K^.5), phi=sqrt(K/(2(1+K)))")
for K in (0.006,0.01,0.02,0.03,0.05): print('K*',K,'phi',round(math.sqrt(K/(2*(1+K))),3),"S'ss",round(5055/((1+K)**.25*K**.5)),'dimensionless',round(5055/((1+K)**.25*K**.5)*f,1))
# 4 example methane and oxygen pumps, one stage, to show scale
h(4,"one worked pump pair: 100 kg/s methane 0.5->45 MPa, 330 kg/s oxygen 0.5->38 MPa")
def pump(name,m,rho,dp,N,psi=0.5,phi=0.09,nu=0.3,npsh=None):
    Q=m/rho; H=dp/rho/g; w=N*2*math.pi/60; Os=w*math.sqrt(Q)/(g*H)**.75; u2=math.sqrt(g*H/psi); D2=2*u2/w
    D1=(4*Q/(math.pi*(1-nu**2)*phi*w/2))**(1/3); ut=w*D1/2
    print(name,'Q',round(Q,3),'m3/s H',round(H),'m Omega_s',round(Os,3),'Ns_US',round(Os/f),'u2',round(u2),'m/s D2',round(D2*1e3),'mm; inducer D1',round(D1*1e3),'mm tip',round(ut),'m/s cm',round(phi*ut,1),'power at eta .75',round(m*g*H/.75/1e6,1),'MW')
    for SS in (20000,30000,40000):
        om=SS*f; n=(w*math.sqrt(Q)/om)**(4/3)/g; print('   Sss_US',SS,'needs NPSH',round(n,1),'m =',round(n*rho*g/1e5,2),'bar')
pump('CH4',100,424,44.5e6,30000); pump('CH4 per stage of 2',100,424,22.25e6,30000); pump('LOX',330,1141,37.5e6,22000)
# 5 disk friction
h(5,"disk friction P = 0.5 Cm rho w^3 r^5, Daily-Nece regime IV Cm=0.102 (s/r)^0.1 Re^-0.2, both faces, s/r=0.05 (textbook coefficient, page not opened)")
for n,rho,mu,r,N in (('LOX',1140,190e-6,0.112,22000),('CH4',424,120e-6,0.146,30000),('LH2',70,13e-6,0.15,35000)):
    w=N*2*math.pi/60; Re=rho*w*r*r/mu; C=0.102*0.05**.1*Re**-0.2; print(n,'Re',f'{Re:.2e}','Cm',round(C,5),'P both faces',round(0.5*C*rho*w**3*r**5/1e6,3),'MW')
# 6 Jeffcott with cross coupling
h(6,"Jeffcott rotor: k, k_xy, c -> log decrement; stable if c*w_n > k_xy")
def dec(m,k,c,kxy):
    # m s^2 + c s + k - j kxy = 0 for forward whirl z=x+jy
    r=np.roots([m,c,complex(k,-kxy)]); r=r[np.argmax(r.real)]
    return abs(r.imag)*60/2/math.pi, -2*math.pi*r.real/abs(r.imag)
m=60.;k=1.5e8
for z,kx in ((0.02,0),(0.02,2e6),(0.02,6e6),(0.02,8e6),(0.06,8e6)):
    c=2*z*math.sqrt(k*m); print('zeta',z,'kxy',f'{kx:.1e}','N/m whirl',round(dec(m,k,c,kx)[0]),'rpm logdec',round(dec(m,k,c,kx)[1],3))
print('whirl-frequency-ratio limit: speed at onset = w_n/WFR; WFR .5 -> 2.0 w_n; .25 -> 4 w_n')
# 7 Lomakin
h(7,"Lomakin, derived: K=(pi/4) dp D L/c * A sig/(A+sig)^2, A=1+xi, sig=lambda L/(2c); peak 0.196 dp D L/c at sig=A (constant friction, no swirl, no circumferential flow)")
for dp,D,L,c,lam in ((30e6,0.08,0.02,1.0e-4,.015),(30e6,0.08,0.02,2.0e-4,.015),(6505*6894.76,3.3371*.0254,.88*.0254,.004*.0254,.02)):
    A=1.1; sg=lam*L/2/c; K=math.pi/4*dp*D*L/c*A*sg/(A+sg)**2; print('dp',round(dp/1e6,1),'MPa D',round(D,4),'L',round(L,4),'c',round(c,6),'sigma',round(sg,2),'K',f'{K:.2e}','N/m')
# 8 hot wall
h(8,"cooled wall: dT=qt/k, thermal stress EadT/2(1-nu), ligament bending p w^2/2t^2, Pc hoop not carried")
for q,t,kk,E,al,name in ((60e6,.7e-3,300,95e9,18e-6,'GRCop-class'),(120e6,.7e-3,300,95e9,18e-6,'GRCop-class'),(120e6,.7e-3,295,110e9,17.2e-6,'NARloy-Z'),(20e6,.5e-3,20,170e9,16e-6,'nickel alloy hot')):
    dT=q*t/kk; print(name,'q',q/1e6,'t',t*1e3,'mm dT',round(dT),'K elastic stress',round(E*al*dT/2/(1-.34)/1e6),'MPa')
for w,t,p in ((1.0e-3,.7e-3,20e6),(1.5e-3,.7e-3,20e6),(2.0e-3,.7e-3,20e6)): print('w',w*1e3,'t',t*1e3,'dp 20 MPa bending',round(p*w*w/2/t/t/1e6,1),'MPa shear',round(p*w/2/t/1e6,1))
print('hot face strain against cold jacket: d(alpha T) with 800 K wall, 150 K jacket =',round(18e-6*650*100,2),'%')
# 9 buckling
h(9,"SP-8007 Rev 2 knockdown")
for rt in (50,100,200,400,800,1500):
    ph=math.sqrt(rt)/16; print('r/t',rt,'axial',round(1-.901*(1-math.exp(-ph)),3),'bending',round(1-.731*(1-math.exp(-ph)),3),'sigma_cr/E axial',f'{0.605*(1-.901*(1-math.exp(-ph)))/rt:.2e}')
# 10 netting
h(10,"netting: helical+hoop. t_hel=pR/(2 s_f cos^2 a); t_hoop=pR/(2 s_f)(2-tan^2 a)")
for a in (12,20,30,45,54.7356): print(a,'deg helical share t_h*sf/(pR)',round(1/(2*math.cos(math.radians(a))**2),3),'hoop',round((2-math.tan(math.radians(a))**2)/2,3))
for r0,R in ((.2,1),(.3,1),(.5,1)): print('polar opening ratio',r0,'geodesic cylinder angle',round(math.degrees(math.asin(r0/R)),1),'deg')
# 11 contraction from NIST fits
h(11,"cryogenic contraction from 293 K, NIST fits, 1e-5")
def ti(T): return -1.711E2-2.140E-1*T+4.807E-3*T**2-7.111E-6*T**3 if T>24 else -173.61
a=[-17.9081289,67.131914,-118.809316,109.9845997,-53.8696089,13.30247491,-1.30843441]
def acu(T): L=math.log10(T); return 10**sum(c*L**i for i,c in enumerate(a))*1e-6
def cu(T): n=2000; x=np.linspace(T,293,n); y=[acu(v) for v in x]; return -float(np.trapezoid(y,x))*1e5
for T in (90,111,20.4): print('T',T,'Ti-6Al-4V',round(ti(T),1),'OFHC Cu',round(cu(T),1),'; gap change on 100 mm radius',round((ti(T)-cu(T))*1e-5*100e3,0),'um')
# 12 stack
h(12,"wear-ring gap stack: nominal 0.100 mm radial, seven contributors")
random.seed(1)
con=[('ring bore',.010,'u'),('hub OD',.010,'u'),('bearing radial play',.012,'u'),('housing concentricity',.020,'r'),('shaft runout',.010,'r'),('centrifugal growth',.006,'n'),('thermal mismatch',.015,'n')]
wc=sum(t for _,t,_ in con); rss=math.sqrt(sum(t*t for _,t,_ in con)); out=[]
for _ in range(200000):
    G=.100
    for n,t,d in con:
        if d=='u': G+=random.uniform(-t,t)
        elif d=='n': G+=random.gauss(0,t/3)
        else: G-=t*math.sqrt(random.random())*abs(math.cos(random.uniform(0,2*math.pi)))
    out.append(G)
out=np.array(out); print('worst case',round(.1-wc,3),'RSS 3s',round(.1-rss,3),'MC mean',round(out.mean(),4),'0.135 pct',round(np.percentile(out,.135),4),'max reduction seen',round(.1-out.min(),3))
# 13 bolts
h(13,"flange gapping: total axial load, bolts, preload scatter")
P=20e6*math.pi*.15**2; nb=36; F=P/nb; 
# rule of NASA-STD-5020B Table 1: short-term relaxation is 5 % of the MINIMUM initial preload, so divide by (1-scatter)*0.95.
# (1-C) taken as 1, thermal and creep loss taken as 0: add both for a real joint.
for fs in (1.2,1.4):
    for sc in (.35,.25,.10):
        Pn=fs*F/((1-sc)*.95)
        print('end load per bolt',round(F/1e3,1),'kN; separation factor',fs,'; scatter +-',sc,'-> nominal preload',round(Pn/1e3,1),'kN; max preload',round(Pn*(1+sc)/1e3,1))
