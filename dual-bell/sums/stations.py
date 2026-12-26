"""Station table and neck stress for the reference engine. gamma 1.14; p0 115.5 bar and rho0 5.67 kg/m3 are DLR's published chamber values."""
import math,sys; sys.path.insert(0,'.')
from moc import Gas
G=Gas(1.14); p0=115.5e5; r0=5.67; RT0=p0/r0; g=1.14; Rt=.1368; MW=14.9; T0=RT0*MW/8314
Gam=math.sqrt(g)*(2/(g+1))**((g+1)/(2*(g-1))); cs=math.sqrt(RT0)/Gam; At=math.pi*Rt**2
print('RT0 %.4g, T0 %.0f K at 14.9 kg/kmol, a0 %.0f m/s, c* %.0f m/s, chamber flow %.0f kg/s of 323'%(RT0,T0,math.sqrt(g*RT0),cs,p0*At/cs))
def ae(e):
    a,b=1.001,20
    for _ in range(70):
        m=.5*(a+b)
        if G.eps(m)<e:a=m
        else:b=m
    return a
def row(n,M,r):
    t=1+(g-1)/2*M*M; T=T0/t; p=p0*G.p(M); u=M*math.sqrt(g*RT0/t); rho=p/(RT0/t)
    print(' %-34s r %.3f m  M %.2f  p %8.4f bar  T %4.0f K  u %4.0f m/s  rho %.4f  rho*u %.0f'%(n,r,M,p/1e5,T,u,rho,rho*u))
row('throat',1.0,Rt)
for e in (5,32.3,50): row('mean flow at %.1f:1'%e,ae(e),Rt*math.sqrt(e))
row('wall just before the kink',3.82,Rt*math.sqrt(50)); row('wall after the fan and to the lip',4.263,Rt*math.sqrt(50)); row('mean flow at the lip 135.8:1',ae(135.8),Rt*math.sqrt(135.8))
row('axis at the end of the core',4.59,0)
# wall Reynolds number per metre, momentum thickness guess
for M in (3.82,4.263):
    t=1+.07*M*M; T=T0/t; rho=p0*G.p(M)/(RT0/t); u=M*math.sqrt(g*RT0/t); mu=4.2e-7*T**.67*1.0*2.0/1.0*1e0
    mu=1.05e-4*(T/T0)**.7; print('  unit Reynolds at M %.2f: %.2e per m ; Re over 1.9 m %.1e ; flat-plate delta %.0f mm'%(M,rho*u/mu,rho*u*1.9/mu,1e3*.37*1.9/(rho*u*1.9/mu)**.2))
print(' cold model unit Re: throat-based 1.03e7 published; flight sqrt(g)p0 Rt/(rho.. ) a0 rho0 Rt/mu0 = %.2e'%(math.sqrt(g*RT0)*r0*Rt/1.05e-4))
# neck
F=294e3; arm=3.19
for t in (.012,.018): Z=math.pi*(Rt+t/2+.006)**2*t; print(' neck wall %.0f mm equivalent: stress at bound %.0f MPa, at a quarter %.0f MPa, times 1.7 dynamic %.0f'%(t*1e3,F*arm/Z/1e6,.25*F*arm/Z/1e6,.25*1.7*F*arm/Z/1e6))
Rk=.967; 
for t in (.002,.003): print(' extension root skin %.0f mm: stress at bound %.0f MPa'%(t*1e3,F*.55*2.33/(math.pi*Rk**2*t)/1e6))
# oval mode of a ring stiffened lip, n=2, ring 40x40x2 hat every 0.3 m on 2 mm skin
E=150e9;R=1.55
for hb in (30,45,60):
    h=hb/1e3; A=3*h*.0015; I=.0015*h**3*(2/12+.5) ; ms=8970*(.002*.3+A); f=(1/2/math.pi)*(2*3/math.sqrt(5))*math.sqrt(E*I/(ms*R**4)); print(' lip oval mode (2 lobes), hat %d mm of 1.5 mm sheet every 300 mm: %.0f Hz, %.1f kg/m2'%(hb,f,ms/.3))
# external crush, ring pitch 300 mm
for p in (53e3,25e3): 
    t=1e-3
    while .926*E*.75/((1.3/t)**2.5*(.3/1.3))<1.4*p: t+=1e-5
    print(' skin for 1.4 x %.0f kPa at 300 mm ring pitch: %.2f mm'%(p/1e3,t*1e3))
