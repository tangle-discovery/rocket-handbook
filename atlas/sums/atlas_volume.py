"""Same engine list, two fair-looking contests: equal lift-off mass, and equal tank volume. Upper stack fixed. Constants marked G."""
import math
g0=9.80665; pw=.373
D={'RS-25':(452.3,366,1.861e6,3526,71,1141,6.0,18),'RD-180':(338.4,311.9,3.8266e6,5480,810,1141,2.72,13),'Raptor':(350,327,2.75e6,1525,423,1141,3.6,13),'RD-275':(316,287,1.671e6,1070,793,1443,2.6,13),'Merlin 1C':(311,282,.63e6,470,810,1141,2.34,13)}
for V in(400.,):
    print('Equal tank volume',V,'m3, 60 t on top [G]; equal mass: 500 t at lift-off')
    for n,(iv,isl,fs,m,rf,ro,r,kt) in D.items():
        rho=(1+r)/(1/rf+r/ro); Ie=iv-pw*(iv-isl)
        mp=rho*V/1.03; top=60e3
        dry=kt*V; tot=mp+top+dry; eng=1.3*tot*m*g0/fs; tot+=eng
        dv=Ie*g0*math.log(tot/(tot-mp))
        print(f'  {n:10s} rho {rho:5.0f} kg/m3  Isp_eff {Ie:.0f}  Isp x density {Ie*rho/1000:.0f}  dv {dv:.0f} m/s at equal volume')
print('exit area from thrust difference: RS-25 %.2f m2 -> %.2f m; F-1 %.2f m2 -> %.2f m; HM7B %.3f m2 -> %.2f m'%tuple(x for a in ((2.279e6-1.86e6)/101325,(7.77e6-6.77e6)/101325,(64800-43600)/101325) for x in (a,math.sqrt(4*a/math.pi))))
print('MR-80B at 168 kg: T/W %.2f; eight of them %.0f kg'%(3603/(168*g0),8*168))
print('LM descent engine: T/W %.1f'%(47000/(179*g0)))
