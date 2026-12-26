"""Orders of magnitude for the flow, droplets, side force, soak and spin averaging. Plain Python."""
from math import *
SL=1.3558179;U=SL*180/pi;ft=.3048
R,Om,vb,rho,mu=.61,5.56,2.67,3.79,9.0e-5   # late burn; mu GUESS
md=1.654*14.5939;L=8.94*ft;Rt=2.24*.0254
print("radial injection Re",round(rho*vb*R/mu),"; Ekman nu/(Om R^2) %.1e"%(mu/rho/Om/R**2),"; Rossby %.2f"%(vb/R/Om))
print("swirl at throat edge by angular momentum: Om(R/rt)^2=%.0f rad/s, %.0f m/s"%(Om*(R/Rt)**2,Om*R*R/Rt))
Rg,Jg=4.36*U,-1.50*U
print("R %.0f J %.0f N m s; R/(mdot L^2) %.2f  J/(mdot L^2) %.2f"%(Rg,Jg,Rg/(md*(9.26*ft)**2),Jg/(md*(9.26*ft)**2)))
for nm,N in (("84 ft-lb gas, t=85",84*SL),("100 ft-lb",100*SL),("135 N m",135.)):
    for arm in (2.1,2.8): print(f"  {nm}: {N:.0f} N m, arm {arm} m -> side force {N/arm:.0f} N = {N/arm/68.6e3*1e6:.0f} ppm of thrust = {N/arm/68.6e3*1e3:.2f} mrad")
print("droplets: tau=rho_p d^2/(18 mu f); capture where tau*g_eff ~ v_b")
for d in (10,50,100,150,200,300,500):
    dm=d*1e-6;out=[]
    for name,g in (("ground 50 rpm",16.7),("ground 100 rpm",66.9),("flight t=20",sqrt(20**2+17**2)),("flight t=80",sqrt(51**2+18**2))):
        v=0.1
        for _ in range(60): Re=rho*v*dm/mu;v=2800*dm*dm/(18*mu*(1+.15*Re**.687))*g
        out.append(f"{name} {v:.2f} m/s")
    print(f"  {d:3d} um "+", ".join(out)+f"; tau {2800*dm*dm/18/mu*1e3:.1f} ms")
print("0.04-0.65 %% of 2010 kg = %.1f-%.1f kg; quart-2 gal at 2.8 kg/L = %.1f-%.1f kg"%(.0004*2010,.0065*2010,.946*2.8,7.57*2.8))
Is=358*SL;N=.5e-3*68.6e3*2.3
print("fixed misalignment .5 mrad: N %.0f N m, momentum-axis offset N/(Is Om^2) %.2f deg"%(N,degrees(N/(Is*Om**2))))
print("cone-angle identity: INSAT-1A tan^-1[(25.3/(41.4*6))*(828/277)] = %.1f deg; WESTAR V %.1f"%(degrees(atan(25.3/(41.4*6)*828/277)),degrees(atan(24.3/(52.4*6)*630/339))))
print("insulation 60 lbm over 4.7 m2 at 1100 kg/m3: %.1f mm; soak time d^2/alpha(1e-7) %.0f s"%(27.2/4.7/1100*1e3,(27.2/4.7/1100)**2/1e-7))
print("two-phase and other loss: 292.1..294.2 is 91.4 pct of theory -> theory %.0f s"%(294.2/.914))
print("slag held at launch? a/(Om^2 R): PAM-D 1.1 to 2.8 ; tandem stage at 18 m/s2, 7.12 rad/s: %.2f"%(18/7.12**2/.62))
n2=lambda core:core*.0275;n3=lambda core:core*.0375
b=[("2-D base flow + m=1 response, 18 times x 5 inertia/spin x 3 closures, 3 grids",2600*.0275),("shallow-water and VOF slag map, 60 cases",1500*.0375),("two-phase capture, 24 cases",1600*.0375),("3-D nutating chamber + nozzle, 4 times, pair cancelled",3600*.0375),("nozzle, char, throat, shell FE, soak",900*.0275),("render cards 18 h x $4",72),("pictures",25)]
tot=sum(x for _,x in b)
for k,v in b: print(f"  ${v:6.1f} {k}")
print("  sum $%.0f, plus a third spare $%.0f"%(tot,tot*4/3))
print("== extra")
a81=.190;I=(2124.097-81.5*(12.932835+.048777056*81.5))*SL
print("observed (R+J) from growth .190/s: %.0f N m s = %.2f ft-lbf/(deg/s); at 24.3 deg/s: %.0f N m net, side force over 2.1-2.8 m %.0f-%.0f N"%(a81*I,a81*I/U,a81*I*radians(24.3),a81*I*radians(24.3)/2.8,a81*I*radians(24.3)/2.1))
D=.1011;pc=3.99e6;cst=1560.6;cp=2000;Pr=.5
h=.026/D**.2*(mu**.2*cp/Pr**.6)*(pc/cst)**.8
print("Bartz throat h %.0f W/m2K, cold-wall flux %.0f MW/m2; carbon loss .0829 mm/s x 1900 = %.3f kg/m2s; B' = %.3f"%(h,h*3400/1e6,.0829e-3*1900,.0829e-3*1900/(h/cp)))
nu=.31;print("sphere/cylinder thickness ratio for equal radial growth (2-nu)/(1-nu)=%.2f; for equal burst strength %.2f"%((2-nu)/(1-nu),.123/.069))
for t in (0,20,40,55,70,80,85):
    i0=586.776-t*(.6186363636+.027954545454*t);i1=2124.097-t*(12.932835+.048777056*t);O=5.375-8.2352941e-4*t+3.87543252595e-5*t*t
    s=i0/i1;print(f"t={t}: inertial wobble rate {s*O:.2f} rad/s, period {2*pi/(s*O):.1f} s; body-frame rate {(1-s)*O:.2f} rad/s")
print("chamber residence at t=80: rho V/mdot = %.2f s; reduced frequency lam R/vb = %.2f"%(3.79*.95/24.1,3*.61/2.67))
print("free volume grows from %.3f to %.2f m3"%(72991*.0254**3*(1-.926),72991*.0254**3))
print("resolution: 1 pct of mdot L^2 = %.1f N m s; at .05 rad/s and 2.4 m that is %.2f N in 68,600"%(.01*md*(9.26*ft)**2,.01*md*(9.26*ft)**2*.05/2.4))
print("alumina share implied by the debris report .65/1.9 = %.2f"%(.65/1.9))
g=1-.901*(1-exp(-sqrt(354)/16));print("SP-8007 axial knockdown at R/t 354: gamma %.3f, stress %.0f MPa with E 113.8 GPa"%(g,g*113.8e3/sqrt(3*(1-.31**2))/354))
s=2.1*2.56*radians(24.3);print("pool: lateral accel %.2f m/s2 against a 51 -> surface tilt %.1f deg, edge rise at .3 m %.0f mm"%(s,degrees(s/51),s/51*300))
print("motor-only at burnout: axial accel at mean thrust with 1250 kg %.1f g"%(68.6e3/1250/9.81))
print("grain temperature 30-100 F at .10 pct/F: %.0f pct in pressure and thrust; web .1 in of 20.47 = %.1f pct in time"%(7,.1/20.47*100))
cell=4e6;steps=10000;print("3-D run: %.0fM cells x %d steps x 3 outer / 2e5 cell-steps/s/core = %.0f core-h"%(cell/1e6,steps,cell*steps*3/2e5/3600))
print("explicit compressible instead: 12M cells, 5 mm, 4 s -> %.0f core-h at 1e6 cell-steps/s/core"%(4/(.005/1095)*12e6/1e6/3600))
