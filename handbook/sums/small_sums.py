#!/usr/bin/env python3
"""Second set of hand sums behind flow-and-fire.md. Plain Python, instant."""
import math
def AR(M,g): return (1/M)*((2/(g+1))*(1+(g-1)/2*M*M))**((g+1)/(2*(g-1)))
def Msub(A,g):
    lo,hi=1e-4,1.
    for _ in range(80):
        m=(lo+hi)/2
        if AR(m,g)>A: lo=m
        else: hi=m
    return m
def Msup(A,g):
    lo,hi=1.,40.
    for _ in range(80):
        m=(lo+hi)/2
        if AR(m,g)<A: lo=m
        else: hi=m
    return m
print('A. finite-area chamber: injector-face static over nozzle stagnation pressure')
for ec in (1.6,2,2.5,3,4):
    M=Msub(ec,1.13); print(f"  contraction {ec}: M_c {M:.3f}, p_face/p_0,ns {(1+1.13*M*M)/(1+.065*M*M)**(1.13/.13):.4f}")
print('B. solid port: Mach at the aft end and head-to-aft static pressure ratio (uniform profile, gamma 1.14)')
for a in (1.1,1.25,1.5,2,3,5):
    M=Msub(a,1.14); print(f"  A_port/A_t {a}: M {M:.3f}, p_head/p_aft static {1+1.14*M*M:.3f}, stagnation loss {100*(1-(1+.07*M*M)**(1.14/.14)/(1+1.14*M*M)):.1f} %")
print('C. particle size of peak acoustic damping, omega tau_d = 1')
for f in (15,100,500,2000): print(f"  {f} Hz: {1e6*math.sqrt(18*9e-5/(2100*2*math.pi*f)):.0f} um")
print('D. polynomial chaos terms (d+p)!/(d! p!)')
for d,p in ((6,2),(8,3),(12,3),(20,2)): print(f"  d {d} order {p}: {math.comb(d+p,p)} terms, {2*math.comb(d+p,p)} runs at 2x; Sobol N=1024: {1024*(2*d+2)} runs")
print('E. acceleration parameter K = (nu/u^2) du/dx near a throat, du/dx ~ u/(1.2 R_t)')
for pc,Rt in ((5e5,.01),(20e5,.05),(80e5,.05),(300e5,.13)):
    G=pc/1800; print(f"  p_c {pc/1e5:.0f} bar R_t {Rt} m: K {1e-4/(G*1.2*Rt):.1e}")
print('F. wall-modelled LES of a 0.26 m chamber, 0.6 m long, delta 2 mm')
D=.26;L=.6;d=2e-3;dx=.08*d; faces=math.pi*D*L/dx**2; cells=faces*15; dt=.8*dx/2500; steps=5e-3/dt; ch=cells*steps*20e-6/3600
print(f"  spacing {dx*1e3:.2f} mm, {cells/1e6:.0f} M cells in the layer alone, {steps:.0f} steps for 5 ms, {ch:.2e} core-hours at 20 us per cell-step, ${ch*.0375:.0f} at $0.0375; 30-degree sector: ${ch*.0375/12:.0f}")
print('G. expander heat per kg of propellant ~ p_c^-0.2 D_t^-1.2 L; at fixed p_c and L ~ F^-0.6')
for r in (2,4,10): print(f"  thrust x{r}: heat per kg x{r**-.6:.2f}")
print('H. thrust loss by back pressure: Isp = Isp,vac - (p_a/p_c) eps c*/g0')
for pc,e in ((80,18),(300,34),(300,100)): print(f"  p_c {pc} bar eps {e}: sea-level deficit {1.01325/pc*e*1840/9.80665:.1f} s")
print('I. area ratio, exit Mach, exit pressure and full-flow limit (gamma 1.2)')
g=1.2
for pc,e in ((80,18),(300,34),(300,100),(200,69)):
    M=Msup(e,g); pr=(1+(g-1)/2*M*M)**(-g/(g-1)); pe=pr*pc*1e5; print(f"  p_c {pc} eps {e}: M_e {M:.2f}, p_e {pe/1e5:.3f} bar (one-dimensional); full flow at sea level needs p_w > {1.01325/M:.3f} (Stark) to {1.01325*(1.88*M-1)**-.64:.3f} bar (Schmucker)")
print('J. cone divergence (1+cos a)/2:', ', '.join(f"{a} deg {100*(1-(1+math.cos(math.radians(a)))/2):.2f} %" for a in (8,12,15,18)))
print('K. radical-recombination length: three-body rate ~ p^2, residence ~ R_t: figure of merit p_c^2 R_t');
print('L. published particle table (MDPI 2026, 6.5 MPa): thrust 12677.4 N at 1 um, 12038.? N at 150 um -> loss',f"{100*(1-12038/12677.4):.1f} %")
print('M. transport of heat: Dittus-type h ~ G^0.8 D^-0.2; roughness: Nu_r/Nu_s=(f_r/f_s)^(0.68 Pr^0.215)')
def cole(Re,e):
    f=.02
    for _ in range(50): f=(-2*math.log10(e/3.7+2.51/(Re*math.sqrt(f))))**-2
    return f
for Re,e in ((1e6,.001),(1e6,.005),(1e6,.02)):
    r=cole(Re,e)/cole(Re,0); print(f"  Re {Re:.0e} k_s/D {e}: f ratio {r:.2f}, Nu ratio at Pr 0.9 {min(r,4)**(.68*.9**.215):.2f}")
print('N. chamber filling time L*/(Gamma^2 c*)'); G2=1.14*(2/2.14)**(2.14/.14); print('  '+', '.join(f"L* {x} m: {1e3*x/(G2*1580):.1f} ms" for x in (1,5,20,60)), f"Gamma^2 {G2:.3f}")
print('O. Taylor-Culick: centreline over mean velocity = pi/2 =',round(math.pi/2,3),'; momentum factor',round(math.pi**2/8,3))
print('P. blind tolerance: probability that a random guess within +/-50 % passes a +/-10 % gate: 0.20; three independent: 0.008')
