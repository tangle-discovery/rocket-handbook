"""Bounds, reliability intervals, cruise and pulse sums for the atlas brief."""
import math,random
g0=9.80665
# --- power bound: separately powered engine, F/(m g0) <= 2 eta/(alpha g0^2 Isp)
print('POWER BOUND  T/W max = 2 eta/(alpha g0^2 Isp)')
for isp in(1500,2000,3000,4200):
    print(' Isp',isp,[ (a,round(2*1.0/(a*1e-3*g0*g0*isp),4)) for a in(20,5,1)],'alpha kg/kW needed for T/W=1:',round(2/(g0*g0*isp)*1e3,5))
# chemical ceiling
hf=241.826e3/0.01801528; print('H2+O2 LHV %.2f MJ/kg  c_max %.0f m/s  Isp %.0f s'%(hf/1e6,math.sqrt(2*hf),math.sqrt(2*hf)/g0))
# --- XE-Prime check: ideal jet power from published point
Tc=4100/1.8; cp=16.9e3; md=70.5*.45359; print('XE-Prime EP-5C: mdot %.1f kg/s Tc %.0f K, 1137 MW/mdot = %.1f MJ/kg -> c <= %.0f m/s, Isp <= %.0f s; power/18144 kg = %.0f kW/kg'%(md,Tc,1137/md,math.sqrt(2*1137e6/md),math.sqrt(2*1137e6/md)/g0,1137e3/18144))
# --- NEXT and SPT-140 from published points
for n,F,I,P in(('SPT-140',.2793,1794,4570),('NEXT',.237,None,6900)):
    if I: print(n,'jet efficiency',round(F*g0*I/2/P,3))
print('NEXT mean Isp over the wear test %.0f s; mean thrust %.1f mN'%(34.9e6/902/g0,34.9e6/(50170*3600)*1e3))
# --- pulse bound
gam=1.2; G=math.sqrt(gam*(2/(gam+1))**((gam+1)/(gam-1))); 
for cs,L in((1730,1.0),(2300,.75),(1300,.5)): print('fill time constant L*/(Gamma^2 c*) = %.2f ms for c*=%d L*=%.2f'%(L/(G*G*cs)*1e3,cs,L))
F=1.2*100e3*g0; tc=1.0/(G*G*1730); print('100 t vehicle: thrust %.2f MN, smallest full pulse %.0f N s'%(F/1e6,F*tc),' against 0.01 N s: impulse ratio %.1e, propellant ratio (square) %.1e'%(F*tc/.01,(F*tc/.01)**2))
# limit cycle: rate = I^2 L/(4 J th Isp g0)
def lc(Ib,Isp,L=1.5,J=2000,th=math.radians(.05)): return Ib*Ib*L/(4*J*th)/(Isp*g0)*86400*365.25*10*3
for n,Ib,I in(('hydrazine 1 N, 10 ms full',.01,200),('same, 4 ms pulse (0.45x)',.0045,200),('445 N O2/CH4, 17.8 N s',17.8,280),('cold gas 1 mN x 10 ms',1e-5,70)): print(' limit cycle 10 y 3 axes %-28s %.3g kg'%(n,lc(Ib,I)))
# --- nozzle bound: fixed bell full at lift-off
def eps_cf(pr,g=1.2):
    M=2.
    f=lambda M:(1+(g-1)/2*M*M)**(g/(g-1))
    lo,hi=1.01,12
    for _ in range(80):
        M=(lo+hi)/2
        if f(M)<pr: lo=M
        else: hi=M
    e=1/M*((2/(g+1))*(1+(g-1)/2*M*M))**((g+1)/2/(g-1))
    cf=math.sqrt(2*g*g/(g-1)*(2/(g+1))**((g+1)/(g-1))*(1-(1/pr)**((g-1)/g)))
    return e,cf+e/pr
def cf_at_eps(e,g=1.2):
    lo,hi=5.,1e6
    for _ in range(100):
        m=math.sqrt(lo*hi)
        if eps_cf(m,g)[0]<e: lo=m
        else: hi=m
    return eps_cf(lo,g)[1]
c280=cf_at_eps(280)
for pc in(100,200,300,350):
    for phi in(.4,.25):
        e,c=eps_cf(pc/(phi*1.01325)); print(' fixed bell pc %d bar, exit %.2f p_a: eps<=%.0f, vacuum C_F %.3f, loss against eps 280 %.1f %%'%(pc,phi,e,c,100*(1-c/c280)))
# --- reliability Clopper-Pearson by bisection
def binom_cdf(k,n,p): 
    s=0
    for i in range(k+1): s+=math.exp(math.lgamma(n+1)-math.lgamma(i+1)-math.lgamma(n-i+1)+(i*math.log(p) if i else 0)+(n-i)*math.log(1-p))
    return s
def cp(f,n,a=.05):
    lo,hi=1e-12,1-1e-12
    for _ in range(200):
        m=(lo+hi)/2
        if binom_cdf(f,n,m)>a/2: lo=m
        else: hi=m
    up=lo
    if f==0: return 1-up,1.
    lo,hi=1e-12,1-1e-12
    for _ in range(200):
        m=(lo+hi)/2
        if 1-binom_cdf(f-1,n,m)<a/2: lo=m
        else: hi=m
    return 1-up,1-lo
print('Shuttle main engine, 1 shutdown in 405 engine flights: point %.4f 95 %% interval %.4f to %.4f'%(404/405,*cp(1,405)))
for n in(1,5,22,59,299): print(' zero failures in',n,': 95 %% interval lower end %.3f'%cp(0,n)[0], ' one-sided 95 %% %.3f'%(0.05**(1/n)))
# --- cruise job: 1,500 kg at start, 10 km/s, 4 years, 5 kg/kW thruster+PPU, 25 kg/kW solar? chemical bound
def ep(Isp,eta,alpha,dv=10000,yrs=4,duty=.85):
    c=Isp*g0; mp=1-math.exp(-dv/c); t=yrs*3.15576e7*duty; P=mp*c*c/2/eta/t; return 1-mp-0.12*mp-alpha*1e-3*P, P*1500
for n,I,e,a in(('SPT-140',1794,.537,20),('NEXT',3946,.70,20),('NEXT, 40 kg/kW',3946,.70,40)): r=ep(I,e,a); print('cruise 10 km/s',n,'delivered fraction %.3f, input power %.1f W'%r)
for n,I in(('RL10B-2',465.5),('H2/O2 ceiling',528)): m=math.exp(-10000/(I*g0)); print('cruise 10 km/s',n,'delivered fraction %.3f after 12 %% tankage'%(m-.12*(1-m)))
# --- probability of being non-dominated for two axes with errors
random.seed(2)
pts={'RS-25':(452.3,66),'Raptor':(350,184),'Merlin 1D':(311,194),'NK-33':(331,140),'RD-180':(338.4,77),'RD-270':(322,203),'Vulcain':(439,87),'RD-191':(337.5,97)}
N=4000;cnt={k:0 for k in pts}
for _ in range(N):
    q={k:(a*random.gauss(1,.005),b*math.exp(random.gauss(0,.10))) for k,(a,b) in pts.items()}
    for k,(a,b) in q.items():
        if not any(x>a and y>b for j,(x,y) in q.items() if j!=k): cnt[k]+=1
print('P(non-dominated), Isp +-0.5 %, T/W +-10 %:',{k:round(v/N,2) for k,v in cnt.items()})
