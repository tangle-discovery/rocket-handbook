"""Size the self-pumping engine (A) and the spinning ring (B): throat, wall heat by Bartz, heat asked of the cooling jacket, hoop load, start."""
import math
from s01b_coldsteam_c3h8 import discharge,LOSS
from props import C3H8,O2
g0=9.80665
def bartz_heat(Pc,cstar,Tc,M,gam,Dt,CR,Lc,eps1,Tw,n=1,mu=9.5e-5,cp=2300,Pr=.75,Rc=None):
    """total heat W from injector to area ratio eps1, conical-ish contour, one chamber; Bartz with recovery and sigma."""
    At=math.pi*Dt*Dt/4; Rc=Rc or .75*Dt; tot=0; peak=0; A=0
    def mach(ar,sup):
        lo,hi=(1.0001,12) if sup else (1e-3,.9999)
        for _ in range(50):
            m=.5*(lo+hi); a=1/m*((2/(gam+1))*(1+(gam-1)/2*m*m))**((gam+1)/2/(gam-1))
            if (a<ar)==sup: lo=m
            else: hi=m
        return .5*(lo+hi)
    N=60; Dc=Dt*math.sqrt(CR); De=Dt*math.sqrt(eps1); Lcon=(Dc-Dt)/2/math.tan(math.radians(30)); Ld=(De-Dt)/2/math.tan(math.radians(20))
    seg=[(Lc/20,Dc,False)]*20+[(Lcon/N,Dc+(Dt-Dc)*(i+.5)/N,False) for i in range(N)]+[(Ld/N,Dt+(De-Dt)*(i+.5)/N,True) for i in range(N)]
    for dx,D,sup in seg:
        ar=(D/Dt)**2; m=mach(max(ar,1.00001),sup); f=1+(gam-1)/2*m*m
        s=((.5*Tw/Tc*f+.5)**-.68)*f**-.12
        h=.026/Dt**.2*(mu**.2*cp/Pr**.6)*(Pc*1e5/cstar)**.8*(Dt/Rc)**.1*(1/ar)**.9*s
        Taw=Tc*(1+Pr**(1/3)*(gam-1)/2*m*m)/f; q=h*(Taw-Tw); sl=1 if D==Dc and not sup else 1/math.cos(math.radians(20 if sup else 30))
        tot+=q*math.pi*D*dx*sl; A+=math.pi*D*dx*sl; peak=max(peak,q)
    return tot*n,peak,A*n
F=25.8e3
print('--- A: self-pumping, 25.8 kN vacuum')
for Pc,cs,Tc,Ii,MR in((12,1786,3365,378.5,2.8),(18,1786,3431,380.3,2.9)):
    I=.945*Ii; md=F/I/g0; At=md*cs*.97/(Pc*1e5); Dt=2*math.sqrt(At/math.pi); mf=md/(1+MR); mo=md-mf
    print(f'Pc {Pc} bar Isp {I:.0f} s mdot {md:.2f} (fuel {mf:.2f} ox {mo:.2f}) Dt {Dt*1e3:.0f} mm De(150) {Dt*math.sqrt(150):.2f} m')
    for Lc in (.25,.40):
        for e1 in (10,30):
            Q,pk,A=bartz_heat(Pc,cs,Tc,22.3,1.17,Dt,3.0,Lc,e1,750)
            print(f'   Lc {Lc} to eps {e1}: heat {Q/1e6:.2f} MW, peak {pk/1e6:.1f} MW/m2, area {A:.2f} m2')
    # heat the two loops ask for at this Pc: fuel p3 and ox p3 = 1.45 Pc
    need=1.45*Pc
    for nm,FL,TL,pm,Tjs,ml in(('C3H8',C3H8,95,2,(300,340,380,420),(1.5,2,2.5,3,4,5,6,8,10)),('O2',O2,64,2.5,(135,165,200,270),(3,3.5,4,4.5,5,6,7,8))):
        for k,L in LOSS.items():
            best=None
            for Tj in Tjs:
                for m in ml:
                    Pj=.85*need
                    Ts=FL.Tsat(Pj)
                    if Ts and Tj<Ts+3: continue
                    r=discharge(FL,5,TL,pm,Pj,Tj,m,L)
                    if r and r['p3']>=need*1.05 and r['sub']>5 and (best is None or r['q']<best[0]): best=(r['q'],Tj,m,r['p3'],r['T3'])
            fl=mf if nm=='C3H8' else mo
            print(f'   loop {nm} {k}: need {need:.0f} bar ->',None if not best else f'q {best[0]:.0f} kJ/kg, Tj {best[1]} K, m {best[2]}, p3 {best[3]:.0f} bar, T3 {best[4]:.0f} K, heat {best[0]*fl/1e3:.2f} MW')
print('--- B: spinning ring, 25.8 kN vacuum, LOX/propane, Pc 70 bar')
for N in (3,6,8,12):
    Pc,cs,Tc,Ii=70,1810,3620,382.5; I=.95*Ii; md=F/I/g0; mf=md/4.0; mo=md-mf; At=md*cs*.97/(Pc*1e5)/N; Dt=2*math.sqrt(At/math.pi); Lc=.9*At/(math.pi*(Dt*math.sqrt(4)/2)**2)
    Q,pk,A=bartz_heat(Pc,cs,Tc,22.5,1.17,Dt,4.0,.13,12,800,n=N)
    dTo=Q/(mo*1.75e3)
    print(f'N {N}: Isp {I:.0f} mdot {md:.2f} Dt {Dt*1e3:.1f} mm De(150) {Dt*math.sqrt(150)*1e3:.0f} mm heat {Q/1e6:.2f} MW peak {pk/1e6:.0f} MW/m2; if oxygen takes it all dh {Q/mo/1e3:.0f} kJ/kg; if fuel {Q/mf/1e3:.0f} kJ/kg')
for rho,nm in((725,'propane 92 K'),(1255,'oxygen 66 K'),(425,'methane 111 K'),(810,'RP-1')):
    print(f'rim speed for 105 bar with {nm}: {math.sqrt(2*105e5/rho):.0f} m/s; self hoop stress of a thin ring: Inconel 718 {8190*2*105e5/rho/1e6:.0f} MPa, Ti-6Al-4V {4430*2*105e5/rho/1e6:.0f} MPa')
u=170.;r=.35;w=u/r
print(f'u {u} r {r}: {w*60/2/math.pi:.0f} rpm, {u*u/r/g0:.0f} g; cant {math.degrees(math.asin(u/3560)):.2f} deg; pump power {md*u*u/1e3:.0f} kW; oxygen rim pressure {.5*1255*u*u/1e5:.0f} bar; 2.5 kg chamber pulls {2.5*u*u/r/1e3:.0f} kN; droplet 30 um drift {1000*(30e-6)**2/18/8e-5*u*u/r:.0f} m/s')
I_=.35**2*22; print(f'spin energy {.5*I_*w*w/1e3:.0f} kJ, angular momentum {I_*w:.0f} N m s, gimbal torque at 5 deg/s {I_*w*.0873:.0f} N m')
# start: tank pressure 5 bar, dynamic
om=0.;t=0.;h=.01
while om<.98*w and t<200:
    p=5+.5*725*(om*r)**2/1e5; pc=max(.0,p/1.5-.0); md_=pc/70*7.1; T=md_*3560*math.sin(math.radians(3.6))*r-md_*om*r*r
    om+=T/I_*h; t+=h
print(f'self start from 5 bar tank, 3.6 deg cant, no starter: {t:.0f} s to 98 % speed' if om>=.98*w else f'self start stalls at {om/w:.2f} speed after 200 s')
