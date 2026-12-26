"""STAR 48 bookkeeping: mass, impulse, ballistics table, throat wear, case stress. Plain Python."""
from math import *
lb=0.45359237; inch=0.0254; psi=6894.757; lbf=4.4482216; slug=14.5939; ft=0.3048; g0=9.80665
print("== catalog book-keeping")
for n,mp,mt,inert,bo,It,ispp,ispe,tb,F,Dt,De in [
 ("48  short 1979 C-C",4402,4660,258,235,1280000,290.7,289.3,84.0,15000,3.98,25.06),
 ("48B short",4431.2,4705.4,274.2,245.4,1275740,287.9,286.0,84.1,15100,3.98,25.06),
 ("48B long",4431.2,4720.8,289.6,257.8,1303700,294.2,292.1,84.1,15430,3.98,29.5),
 ("48BV",4431.2,4772.0,339.8,305.5,1303700,294.2,292.1,84.1,15430,3.98,29.43)]:
    print(f"{n:20s} pmf {mp/mt:.4f} It/mp {It/mp:.1f} It/(m0-mb) {It/(mt-bo):.1f} It {It*lbf/1e6:.3f} MN.s mdot_avg {mp*lb/tb:.2f} kg/s eps0 {(De/Dt)**2:.1f} inert spent {(mt-bo-mp)*lb:.1f} kg F {F*lbf/1e3:.1f} kN")
print("nozzle 39 lbm (1979 2-D C-C) -> 81.2 lbm (48B short, C-Ph): +%.1f kg; Isp_eff %.1f s"%((81.2-39)*lb,286.0-289.3))
# ideal dv effect for a 1250 kg payload
def dv(mp,mt,bo,isp,pay): return isp*g0*log((mt*lb+pay)/(bo*lb+pay))
for pay in (1100,1250):
    a=dv(4402,4660,235,294.1,pay);b=dv(4431.2,4720.8,257.8,292.1,pay)
    print("long nozzle, payload",pay,"kg: dv C-C era %.0f, 48B %.0f m/s"%(a,b))
print("== ballistics table (AFRPL TR-86-072 table 2)")
t=[5*i for i in range(18)]
P=[530,580,600,550,570,600,570,600,610,620,630,630,610,600,560,540,520,520]
r=[.23,.24,.24,.23,.24,.24,.24,.24,.24,.24,.24,.24,.24,.24,.24,.23,.23,.23]
web=[0,1.16,2.35,3.56,4.73,5.91,7.12,8.30,9.51,10.72,11.93,13.16,14.38,15.59,16.79,17.97,19.14,20.29]
A=[12.44,12.66,12.88,13.10,13.31,13.53,13.75,13.97,14.19,14.40,14.62,14.84,15.06,15.28,15.50,15.71,15.93,16.15]
md=[1.316,1.466,1.542,1.438,1.515,1.621,1.564,1.673,1.727,1.783,1.839,1.866,1.834,1.830,1.732,1.694,1.654,1.676]
rho=[.0075,.00821,.00849,.00779,.00807,.00849,.00807,.00849,.00864,.00878,.00892,.00892,.00864,.00849,.00793,.00764,.00736,.00736]
Vb=[8.71,8.18,7.99,8.49,8.28,7.99,8.28,7.99,7.89,7.80,7.72,7.72,7.89,7.99,8.38,8.60,8.83,8.83]
Ro=[3.787,2.781,.935,.784,.666,.571,.494,.432,.379,.336,.321,.319,.317,.316,.314,.312,.311,.310]
trap=lambda y:sum((y[i]+y[i+1])/2*5 for i in range(17))
print("integral mdot 0-85 s = %.0f kg (loaded 2010 kg)"%(trap(md)*slug))
cs=[P[i]*A[i]*lbf/(md[i]*slug)*1/ft for i in range(18)]
print("c* = P A/mdot ft/s: min %.0f mean %.0f max %.0f (sheet 5120)"%(min(cs),sum(cs)/18,max(cs)))
print("throat radius %.3f -> %.3f in: +%.2f mm, mean %.4f mm/s; mean area %.2f in2 ; eps long 54.8 -> %.1f"%(sqrt(A[0]/pi),sqrt(A[-1]/pi),(sqrt(A[-1]/pi)-sqrt(A[0]/pi))*25.4,(sqrt(A[-1]/pi)-sqrt(A[0]/pi))*25.4/85,trap(A)/85,54.8*12.44/16.15))
print("burn law .282(P/1000)^.3 vs table at 600 psi: %.4f vs .24"%(.282*.6**.3))
def Rc(t): 
    r1=(7.46294+t*(.776117+t*(-.015888+t*1.41725e-4)))/12; r2=(7.46294+.1896295*t)/12
    return min((r1+3*r2)/4,1.9)
def Om(t): return 5.375-8.2352941e-4*t+3.87543252595e-5*t*t
def I1(t): return 2124.097-t*(12.932835+.048777056*t)
def I0(t): return 586.776-t*(.6186363636+.027954545454*t)
def Lcg(t): return 6.3025731+t*(.02190887+t*(-7.55762e-5+t*2.678833e-6))
print(" t   Om    I0   I1  sigma  |lam|/Om  R_ft  Ro=Vb/(R Om)  Ro_table  P*A(kN)")
for i in range(0,18):
    T=t[i];print(f"{T:3d} {Om(T):.3f} {I0(T):5.0f} {I1(T):5.0f} {I0(T)/I1(T):.3f} {1-I0(T)/I1(T):.3f} {Rc(T):.2f} {Vb[i]/(Rc(T)*Om(T)):.2f} {Ro[i]:.2f} {P[i]*A[i]*lbf/1e3:.1f}")
print("== case")
R=24.43;tn=.069;uts=165;ys=155
for nm,p in (("MEOP 732/1.05",732/1.05),("proof",732),("min burst",960),("ID 634 max",634)):
    print(f"{nm:14s} p {p:.0f} psi  sphere pR/2t {p*R/2/tn/1e3:.0f} ksi ({p*R/2/tn/1e3*6.894757:.0f} MPa)  cylinder hoop pR/t {p*R/tn/1e3:.0f} ksi, vM {p*R/tn/1e3*sqrt(3)/2:.0f} ksi")
print("cylinder t for burst at vM=UTS: %.3f in"%(960*R/uts/1e3*sqrt(3)/2))
Vcase=67590/.926
print("case inner volume %.0f in3; sphere R=24.43 %.0f; cylinder length to make up %.2f in; case mass bare .069 sphere+cyl(.128): %.0f lbm of 129"%(Vcase,4/3*pi*R**3,(Vcase-4/3*pi*R**3)/(pi*R*R),.160*(4*pi*R*R*tn+2*pi*R*(Vcase-4/3*pi*R**3)/(pi*R*R)*.128)))
print("bending decay length sqrt(Rt)/1.285: %.2f in"%(sqrt(R*tn)/1.285))
print("strain at MEOP sphere eps=pR(1-nu)/(2Et): %.4f; radial growth %.2f mm"%(697*R*.69/(2*16.5e6*tn),697*R*.69/(2*16.5e6*tn)*R*25.4))
print("aft boss blow-off at MEOP on 16 in dia opening: %.0f kN"%(697*psi*pi/4*(16*inch)**2/1e3))
print("mean vacuum thrust coefficient, long nozzle: %.3f vac"%(15430/(579*trap(A)/85)))
