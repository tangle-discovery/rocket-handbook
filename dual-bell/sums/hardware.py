"""Flange, thermal rotation of the kink, glow, tolerances and money. Small sums only."""
import math
pi=math.pi; Rt=.1368; At=.0588; p0=115.5e5; Rk=Rt*math.sqrt(50); t=.0025
al=16e-6  # mean expansion of a nickel sheet alloy, GUESS
E=165e9
print('extension vacuum push at the flange: %.0f kN'%((2.0628-1.9552)*p0*At/1e3))
for f in (.1,.25,1):
    M=f*294e3*.55*2.33; n=M/(pi*Rk**2); print(' side load %.0f %% of bound: flange moment %.0f kN m, line load %.0f kN/m, per bolt of 72: %.1f kN'%(100*f,M/1e3,n/1e3,n*2*pi*Rk/72/1e3))
print(' M8 at 15 kN preload: %.0f MPa on 36.6 mm2 ; 72 bolts clamp %.0f kN ; pitch %.0f mm on a 1.88 m circle'%(15e3/36.6e-6/1e6,72*15,pi*1.88/72*1e3))
dT=500; s=math.sqrt(Rk*t)
print('shell decay length sqrt(Rt) %.0f mm ; free radial growth for %d K: %.1f mm'%(s*1e3,dT,al*dT*Rk*1e3))
print(' growth stopped at a cold rigid flange: bending 1.82 E alpha dT = %.0f MPa'%(1.816*E*al*dT/1e6))
for L in (.1,.2,.3,.5):
    print(' same rise spread over %.0f mm: bending about %.0f MPa, wall turns outward by %.2f deg = %.0f %% of NPR at 0.78 %% per 0.1 deg'%(L*1e3,.706*E*al*dT*s/L/1e6,math.degrees(al*dT*Rk/L),math.degrees(al*dT*Rk/L)*7.8))
print(' 0.05 deg over the first Rt of extension = %.2f mm'%(math.radians(.05)*Rt*1e3))
def lum(T,eps=.85):
    s=0
    for nm in range(380,781,5):
        l=nm*1e-9; B=2*6.62607e-34*2.998e8**2/l**5/(math.exp(6.62607e-34*2.998e8/(l*1.38065e-23*T))-1)
        V=.821*math.exp(-.5*((nm-568.8)*(.0213 if nm<568.8 else .0247))**2)+.286*math.exp(-.5*((nm-530.9)*(.0613 if nm<530.9 else .0322))**2); s+=B*V*5e-9  # CIE 1931 y-bar, two-lobe fit
    return 683*eps*s
print('glow of an oxidised skin (emissivity 0.85), cd/m2:',{T:float('%.3g'%lum(T)) for T in (900,1000,1100,1200,1300,1400)})
g=lambda npr:8*math.log(npr/114.)  # crude isothermal height for a hysteresis picture
for tr in (172,187,267): print(' jump at NPR %d: back at 80 %% = %d'%(tr,.8*tr))
print('--- MONEY')
J=[('contour tool, boundary layer, seeds and ranking',300,.0275),
('cold nozzles: 20 contours, 2 closures, up and down sweeps (22 core-h each)',900,.0275),
('cold nozzles: time-accurate axisymmetric jumps, 40 at 40 core-h',1600,.0275),
('three-grid studies on 3 contours',400,.0275),
('flight contour search: 120 candidates at 25 core-h',3000,.0275),
('film, conjugate wall, chemistry closures',400,.0275),
('shell buckling, modes, fluid-shell coupling',500,.0375),
('trajectory, tolerances, page tables',40,.0275)]
tot=0;ch=0
for n,h,p in J: tot+=h*p; ch+=h; print(' %-75s %5d core-h $%.2f'%(n,h,h*p))
def card(c,ms,us): return c*1e6*ms*1e-3/(us*1e-6)/1e8/3600
C=[('hybrid, low mode at the published NPR 45.7: 30M cells, 15 ms, 0.10 us',1,card(30,15,.1)),
('hybrid, cold jumps up: 20M, 12 ms, 0.12 us',4,card(20,12,.12)),
('hybrid, cold jump down: same',1,card(20,12,.12)),
('hybrid, flight jumps, 2 up and 1 down: 20M, 36 ms, 0.36 us',3,card(20,36,.36)),
('film and stills',1,10.)]
cd=0
for n,k,h in C: tot+=k*h*4; cd+=k*h; print(' %-75s %d x %.1f card-h $%.2f'%(n,k,h,k*h*4))
tot+=30; print(' reference and surface pictures $30'); print(' SUM %d core-h, %.1f card-h, $%.2f ; a third spare $%.2f ; total $%.2f'%(ch,cd,tot,tot/3,tot*4/3))
