"""State points and first sizes for A (15 bar) and B (50 bar); fair payload comparison with the rival given the same fuel and bell."""
import math
from s01b_coldsteam_c3h8 import discharge
from props import C3H8,O2
from s05_payload import pay,tank,dry,E
from s02_size import bartz_heat
g=9.80665; F=25.8e3
MID=dict(gs=.25,gw=.20,gn=.05,gt=.08,gd=.14)
print('\n=== A state points, Pc 15 bar, mixture 2.9, losses mid')
I=.945*379.5; md=F/I/g; mf=md/3.9; mo=md-mf; At=md*1786*.97/15e5; Dt=2*math.sqrt(At/math.pi); print(f'Isp {I:.0f} mdot {md:.2f} fuel {mf:.2f} ox {mo:.2f} Dt {Dt*1e3:.1f} mm; De for 150: {Dt*math.sqrt(150):.2f} m; for 100: {Dt*10:.2f} m')
for nm,FL,TL,pm,Pj,Tj,m,fl in (('fuel',C3H8,105,2,22,380,4.0,mf),('oxygen',O2,64,2.5,18,170,4.0,mo)):
    for mm in (m-.5,m,m+1,m+2):
        r=discharge(FL,5,TL,pm,Pj,Tj,mm,MID)
        if not r: print(nm,mm,'no'); continue
        mv=fl/mm; a=FL.PT(Pj,Tj); rhoj=a[1]
        # choked vapour throat via isentropic search
        best=0
        for k in range(1,40):
            p=Pj*(1-.018*k)
            Ts=FL.Tsat(p); st=FL.satT(Ts); s=a[3]
            if s<st[7]:
                x=(s-st[4])/(st[7]-st[4]); h=st[3]+x*(st[6]-st[3]); rh=1/(x/st[5]+(1-x)/st[2])
            else: q=FL.Ps(p,s); h=q[2]; rh=q[1]
            G=rh*math.sqrt(max(0,2e3*(a[2]-h))); best=max(best,G)
        dv=2*math.sqrt(mv/best/.97/math.pi); dm=2*math.sqrt((fl+mv)/(r['r1']*r['v'])/math.pi)
        print(f"{nm} m {mm}: motive {Pj} bar {Tj} K {mv:.3f} kg/s rho {rhoj:.0f}; vapour jet {r['vV']:.0f} m/s; mixed {r['v']:.0f} m/s quality {r['x']:.3f}; out {r['p3']:.1f} bar {r['T3']:.0f} K subcooled {r['sub']:.0f} K; heat {r['q']*fl/1e3:.2f} MW; vapour throat {dv*1e3:.1f} mm; mixing throat {dm*1e3:.1f} mm")
print('viscosity of propane, mPa s:',{T:round(C3H8.PT(5,T)[5]/1e3,2) for T in (90,95,100,105,110,120,140)})
print('\n=== B, Pc 50 bar')
I=.95*381.5; md=F/I/g; mf=md/4; mo=md-mf; u=145.; r=.30; w=u/r
print(f'Isp {I:.0f} mdot {md:.2f} fuel {mf:.2f} ox {mo:.2f}; {w*30/math.pi:.0f} rpm; {u*u/r/g:.0f} g; fuel rim p {5+.5*725*u*u/1e5:.0f} bar, ox rim p {5+.5*1255*u*u/1e5:.0f} bar; power {md*u*u/1e3:.0f} kW; cant {math.degrees(math.asin(u/3560)):.2f} deg')
for N in (3,6,8):
    At=md*1805*.97/50e5/N; Dt=2*math.sqrt(At/math.pi); Q,pk,A=bartz_heat(50,1805,3580,22.5,1.17,Dt,4.0,.13,12,800,n=N)
    print(f'N {N}: Dt {Dt*1e3:.1f} mm, De(150) {Dt*math.sqrt(150)*1e3:.0f} mm, pitch on the ring {2*math.pi*r/N*1e3:.0f} mm, heat {Q/1e6:.2f} MW, peak {pk/1e6:.0f} MW/m2, oxygen rise {Q/mo/1e3:.0f} kJ/kg')
b=u*u/r
for d in (10e-6,20e-6,40e-6):
    rg=50e5/(8314/22.5*3500); re=lambda v:rg*v*d/8e-5; v=10
    for _ in range(60): cd=24/re(v)*(1+.15*re(v)**.687); v=.5*v+.5*math.sqrt(4*1000*d*b/(3*cd*rg))
    print(f'droplet {d*1e6:.0f} um terminal speed at {b/g:.0f} g: {v:.0f} m/s; evaporation time d2/K with K 3e-7..1e-6 m2/s: {d*d/1e-6*1e3:.2f}-{d*d/3e-7*1e3:.2f} ms; distance {v*d*d/1e-6*1e3:.0f}-{v*d*d/3e-7*1e3:.0f} mm')
print(f'thermosiphon head: oxygen 1255 to 300 kg/m3 between r .26 and .30: {.5*(1255-300)*w*w*(.30**2-.26**2)/1e5:.0f} bar')
print('\n=== fair payload: everyone gets oxygen and propane and a 1.15 m bell')
bat=E/.18
for nm,I,eng,p in(('electric pump, kerosene, as flown',343,35+bat/3+bat*2/3*.5,3),('electric pump, propane, 50 bar, bigger bell',361,44+bat/3+bat*2/3*.5,3),('A 15 bar',356,52,5),('A 11 bar',353,60,5),('B 50 bar',362,44,3),('B 50 bar, 25 kg heavier',362,69,3),('pressure-fed propane 12 bar',351,45+11*2.0*22e5/(2077*250),22)):
    ms=dry-35-bat*2/3+eng+tank(p)-tank(3); print(f'{nm}: Isp {I}, engine and power {eng:.0f} kg -> payload {pay(I,ms):.0f} kg')
