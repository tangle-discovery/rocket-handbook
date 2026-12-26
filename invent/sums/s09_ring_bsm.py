"""Ring motor against four Shuttle booster separation motors, same impulse, same fuel constants, same maximum pressure."""
import math
lbf=4.4482216; g=9.80665
I1=18455*lbf; mp1=76.7*.45359; m1=152*.45359; print('one motor: impulse %.1f kN s, fuel %.1f kg, dead %.1f kg, impulse per installed kg %.0f m/s, Isp %.1f s'%(I1/1e3,mp1,m1-mp1,I1/m1,I1/mp1/g))
I=4*I1; mp=I/(I1/mp1); n=.45; pm=2220*6894.76; pav=1950*6894.76; cs=1520; cf=1.60; rho=1700
print('four: impulse %.0f kN s fuel %.0f dead %.0f kg total %.0f'%(I/1e3,mp,4*(m1-mp1),4*m1))
for D in (2.4,3.7,5.):
  for nm,sig,rc,tmin in (('aluminium 7075-T73',.90*386e6*1.0,2800,2.5e-3),('steel 300M-class',1300e6,7830,1.5e-3),('Ti-6Al-4V',850e6,4430,1.8e-3)):
    A=mp/rho/(math.pi*D)/.80; r=math.sqrt(A/math.pi); t=max(tmin,1.25*pm*r/sig*(D-r)/(D-2*r)); S=math.pi*D*2*math.pi*r
    case=S*t*rc; ins=S*2.0e-3*1200; web=.612; F=I/.9; At=(23874*4*lbf)/cf/pav; N=24; dt=2*math.sqrt(At/N/math.pi); noz=N*.9*(dt/.0183)**2.2*.45
    dead=1.25*case+ins+noz+6; print(f'{D} m {nm}: tube r {r*1e3:.0f} mm wall {t*1e3:.1f} mm case {case:.0f} liner {ins:.0f} nozzles {noz:.0f} ({N} x {dt*1e3:.1f} mm) dead {dead:.0f} kg; impulse per installed kg {I/(dead+mp):.0f} m/s; dead share of four motors {dead/(4*(m1-mp1)):.2f}')
for N in (12,24,36):
    pr=(N/(N-1))**(1/(1-n)); print(f'N {N}: one hole shut, pressure x{pr:.3f}, thrust x{pr*(N-1)/N:.3f}, moment/(F R) {pr/N:.3f}; four motors one dead .250, eight .125')
print('ring gas tones 3.7 m, a 1050 m/s: ',[round(k*1050/(math.pi*3.7)) for k in (1,2,3,4)],'Hz; wave half way round %.1f ms, from four points %.1f ms'%(math.pi*3.7/2/1050*1e3,math.pi*3.7/8/1050*1e3))
print('hidden trap: burning surface needed, m2', 4*23874*lbf/cf/cs/rho/(.8*.0254*(1950/1500)**n),' tube bore surface if a single round hole of half the tube radius', )
