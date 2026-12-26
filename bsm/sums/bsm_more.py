#!/usr/bin/env python3
"""Second set of BSM hand sums: stations, drawing scale, clocks, particles, joints, money. Plain Python."""
import math
IN=.0254;LBF=4.4482216;LBM=.45359237;PSI=6894.757;G0=9.80665;Ru=8314.46
At=math.pi/4*3.13**2
g=1.22;eps=6.0
def mach(e,sup):
    f=lambda m:(1/m)*((2/(g+1))*(1+(g-1)/2*m*m))**((g+1)/(2*(g-1)))-e
    a,b=(1.0001,9) if sup else (1e-5,.9999)
    for _ in range(200):
        c=(a+b)/2
        if (f(c)>0)==(not sup): a=c
        else: b=c
    return (a+b)/2
Gam2=g*(2/(g+1))**((g+1)/(g-1))
print("== A Gamma^2",round(Gam2,4))
for name,P,cs in (("hot 129.5 F",1932,1525),("cold 22.2 F",1645,1516)):
    RT0=cs*cs*Gam2; T25=RT0/(Ru/25)
    print(f"-- {name}: c*={cs} RT0={RT0:.3e} J/kg, T0 if molar mass 25: {T25:.0f} K, gas density {P*PSI/RT0:.1f} kg/m3")
    R=RT0/T25
    for st,m in (("aft port",mach(6.0,False)),("throat",1.0),("exit",mach(eps,True))):
        t=1+(g-1)/2*m*m;T=T25/t;p=P*t**(-g/(g-1));V=m*math.sqrt(g*R*T);r=p*PSI/(R*T)
        print(f"   {st:9s} M={m:.3f} p={p:7.1f} psia ({p*PSI/1e6:.3f} MPa) T={T:.0f} K V={V:.0f} m/s rho={r:.2f} kg/m3 q={.5*r*V*V/1000:.0f} kPa")
R2=Ru/28.697;T2=6267.6/1.8;print(f"== B 2012 NASA inputs: T0 6267.6 R={T2:.0f} K, MW 28.697 -> c*={math.sqrt(R2*T2/Gam2):.0f} m/s; if the 6267.6 were K: {math.sqrt(R2*6267.6/Gam2):.0f}")
print(f"== C JSC line: 22505 lbf x 0.55 s = {22505*.55:.0f} lbf.s (spec minimum 14000); 0.55 s would need {14700/.55:.0f} lbf; at 22505 lbf, 14733 lbf.s takes {14733/22505:.3f} s; 70 F interpolation of web time {.736*(.612/.736)**((70-22.2)/107.3):.3f} s, thrust {20211*(23874/20211)**((70-22.2)/107.3):.0f} lbf")
print(f"== D laser flux: 2100 W/cm2 = {2100/1055.06*6.4516:.2f} BTU/in2 s; 16.57 BTU/in2 s = {16.57*1055.06/6.4516:.0f} W/cm2")
# drawing fig 2-4 scaled by OD 12.85 in = 918 px
s=918/12.85
d=dict(case_len=1670,wall=36,Rb=237,Rt=382,Rc=422,slot=43,grain_len=1385,exit=554)
v={k:x/s for k,x in d.items()};print("== E drawing scaled:",{k:round(x,2) for k,x in v.items()},f"eps={(v['exit']/3.13)**2:.2f}")
Ag=math.pi*(v['Rc']**2-v['Rb']**2)-16*(v['slot']*(v['Rt']-v['Rb']));print(f"   drawing grain area {Ag:.1f} in2 x {v['grain_len']:.1f} in x .0614 = {Ag*v['grain_len']*.0614:.1f} lbm against 76.7 weighed; port {math.pi*v['Rc']**2-Ag-1.77:.1f} in2, port/throat {(math.pi*v['Rc']**2-Ag-1.77)/At:.2f}")
al=95/(1760*1700.);print(f"== F graphite penetration sqrt(alpha t) at 0.7 s {math.sqrt(al*.7)*1000:.1f} mm, 4x={4*math.sqrt(al*.7)*1000:.0f} mm; NBR (alpha 1.1e-7) {math.sqrt(1.1e-7*.7)*1000:.2f} mm; gas transit head to throat 0.6 m at 60 m/s {600/60:.0f} ms; acoustic round trip {2*.55/1083*1000:.2f} ms")
for f in (900,2100,3200):
    d_=math.sqrt(18*9e-5/(2*math.pi*f)/2900);print(f"== G particle size of greatest damping at {f} Hz: {d_*1e6:.1f} um")
tq=2*math.pi*0
print("== H thread shear: 241133 lbf over pi*11.76 in *(engaged 1.0 in x .5) =",round(241133/(math.pi*11.76*.5)/1000,1),"ksi")
W=dict(light=(60+40+60+300+500,.0275),sector=(400+900+1000,.0375),plume=(4000,.0375),aero=(1600,.0375),gpu=(24,4.0))
tot=0
for k,(h,p) in W.items(): tot+=h*p;print(f"== I {k}: {h} h x ${p} = ${h*p:.0f}")
tot+=25;print(f"   pictures $25; sum ${tot:.0f}; with 25 % spare ${tot*1.25:.0f}")
for n in (9,): print("== J retros: S-IC 75800*.541/278=",round(75800*.541/278,1),"s; S-II ullage",round(23000*3.75/336,1),"; S-II retro",round(34810*1.52/268.2,1),"; S-IVB ullage",round(3390*3.87/58.8,1),"; Ariane A",round(26600/25000,2),"s; B",round(30800/6500,2),"; C",round(28000/3000,2))
print("== K 140 kft: vacuum adds pa*Ae =",round(14.6*eps*At),"lbf")
for d_ in (2,10):
    tau=2900*(d_*1e-6)**2/(18*9e-5);print(f"== L droplet {d_} um: relaxation {tau*1e6:.1f} us, throat Stokes number {tau*1043/(.5*3.13*IN):.2f}")
print("== M tangential tone at bore radius 85 mm:",round(1.8412*1083/(2*math.pi*.085)),"Hz; axial nozzle damping",round(1083/.55*.099*(g+1)/2),"per s")
print("== N zero failures needed for 99.865 % at 90 % confidence:",math.ceil(math.log(.1)/math.log(.99865)),"; 99.725 %:",math.ceil(math.log(.1)/math.log(.99725)))
print("== O graphite surface compression if held: E 1.2 Msi x alpha 2.2e-6/F x 2500 F =",round(1.2e6*2.2e-6*2500),"psi")
print("== P hinge pin: 1 kg-class cover; torsion work per volume = tau_y*gamma: 304L 0.3 GPa x shear strain 1.0 =",300,"J/cm3")
# booster balance at separation: motor from NTRS 19900003335 table 3.14 (inertia unit read as 1000 slug ft2), rest of the 175,060 lb inert (SP-4012) split by guess
mm=144008.7*LBM; xm=1314.84; Im=6542.6e3*1.3558179
rest=79406-mm
for split in (.35,.45,.55):
    mf=rest*split; ma=rest-mf; xf,xa=400.,1870.
    M=mm+mf+ma; xc=(mm*xm+mf*xf+ma*xa)/M
    I=Im+mm*((xm-xc)*IN)**2+mf*((xf-xc)*IN)**2+ma*((xa-xc)*IN)**2
    F=20211*LBF*math.cos(math.radians(40)); af=(xc-293.5)*IN; aa=(1884.5-xc)*IN
    y=lambda f,a: math.degrees((f*af-a*aa)*F*.736/I)
    print(f"== Q split {split}: motor {mm:.0f} kg, other parts {rest:.0f} kg, balance station {xc:.0f} in, yaw inertia {I:.3e} kg m2; yaw rate at web end: all eight {y(4,4):+.1f}, one nose silent {y(3,4):+.1f}, one aft silent {y(4,3):+.1f} deg/s")
