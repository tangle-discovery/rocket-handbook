"""Every short sum the brief once did by hand, in one place. Plain Python, no inputs but those printed."""
from math import pi,sqrt,cos,radians,degrees
R=8.314; g0=9.80665
def p(k,v,u=''): print(f'{k:62s} {v:12.4g} {u}')
print('--- A'); 
p('thrust where wall heat (1.9 MW) just meets loop need (0.65 MW)',25.8*(1.9/0.65)**2,'kN')
for T in (200,62): p(f'helium to fill 2 m3 at 5 bar if it sits at {T} K',5e5*2*.0040026/(R*T),'kg')
mv=1.88/4.5; Q=mv*660e3; p('interface to condense propane vapour, 0.5 MW/m2K x 80 K, 660 kJ/kg',Q/(0.5e6*80),'m2')
p('smooth liquid jet 9 mm x 120 mm',pi*.009*.12,'m2')
f=lambda x,e: x*(1-x)+e*.5*x*x
for e in (1,.86):
    for x in (.5,.2): p(f'pressure kept if density before shock is {x} of liquid, diffuser {e}',f(x,e)/f(1,e))
p('liner strain, 17.6e-6/K x 600 K',17.6e-6*600*100,'%')
print('--- B'); om=145/.30; u=145
p('omega',om,'rad/s'); p('2 omega w at 1,200 m/s',2*om*1200,'m/s2')
rho=50e5*.576*.0229/(R*3400*1.0); p('throat gas density',rho,'kg/m3')
dp=rho*2*om*1200*.0232; p('pressure across 23.2 mm throat',dp/1e5,'bar'); p('  share of throat pressure',dp/(50e5*.576)*100,'%')
p('Rossby number of bell, 3,700 m/s, 0.28 m',3700/(2*om*.28)); p('  jet bend',degrees(.5*2*om*.28/3700),'deg')
b=u*u/.3; p('Rayleigh-Taylor time over 20 mm, 0.06 A b t^2, A 0.8',sqrt(.02/(.06*.8*b))*1e3,'ms')
p('stay time, L* 0.8 m',.8*1799/(R/.0229*3582)*1e3,'ms')
p('flux against S9 at 138 bar, 66 mm',(50/138)**.8*(23.2/66)**-.2)
p('mean hoop tension of six 168 kN pulls',6*168/(2*pi),'kN'); p('  carbon area at 800 MPa',6*168e3/(2*pi)/800e6*1e4,'cm2')
p('  carbon mass at 1,600 kg/m3, radius 0.35',6*168e3/(2*pi)/800e6*1600*2*pi*.35,'kg')
p('Ti-6Al-4V ring self stress',4430*u*u/1e6,'MPa'); p('IN718 ring self stress',8190*u*u/1e6,'MPa')
p('0.5 kg liner load',.5*b/1e3,'kN')
p('friction 3 kW per kg of flow',3/7.26,'kJ/kg'); p('  jet energy per kg at 362 s',(362*g0)**2/2e3,'kJ/kg')
p('gyroscopic moment, 1,044 N m s at 5 deg/s',1044*radians(5),'N m')
I=.5*600*.6**2; p('stage roll inertia',I,'kg m2'); p('  roll after braking wheel',1044/I*60/2/pi,'rpm')
p('rim speed for 70 bar, propane 725 kg/m3',sqrt(2*70e5/725),'m/s'); p('rim speed for 75 bar, hydrogen 71 kg/m3',sqrt(2*75e5/71),'m/s')
print('--- C')
web=.8*(1886/1500)**.45*25.4*.612; p('web burned in 0.612 s at 1,886 psi',web,'mm')
per=4.5/(pi*3.7); p('burning perimeter',per,'m'); rp=per/2/pi*1e3-web/2; rt=rp+web+5; p('plain round: hole radius',rp,'mm'); p('  tube radius with 5 mm lining and wall',rt,'mm')
d=89-32-9+32*(rt/53)**2+9*(rt/53); p('  dead mass',d,'kg'); p('  against four real motors',d/137); p('  impulse per installed kg',328e3/(139+d),'m/s')
r,Rr=.053,1.85; p('torus inner-side stress over straight pipe',(2*Rr-r)/(2*(Rr-r))); p('outer to inner length',(Rr+r)/(Rr-r))
p('port to throat area, per side',.2*pi*r*r/(pi/4*.0324**2/2))
p('alumina drop with omega tau = 1 at 90 Hz',sqrt(18*9e-5/(2*pi*90)/2700)*1e6,'um')
p('thrust lost to 20 degree cant',(1-cos(radians(20)))*100,'%'); p('pressure exponent 1/(1-0.45)',1/.55)
p('moment/FR, one of four dead (F of four)',1/4.); p('moment/FR, one of 24 shut, constant flow',1/23)
print('--- ring bending modes, free thin ring: f = n(n^2-1)/sqrt(n^2+1) sqrt(EI/(m R^4))/2 pi; steel 2 mm wall, tube radius 50 mm, 17.2 kg/m')
EI=2.05e11*pi*.05**3*.002
for n in (2,3,4,5): p(f'n = {n}',n*(n*n-1)/sqrt(n*n+1)*sqrt(EI/(17.2*1.85**4))/2/pi,'Hz')
print('--- Jakob numbers from saved NIST saturation tables, sink enthalpy over latent heat')
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from props import O2,C3H8
for nm,F,T,P in (('oxygen 62 K, 2 bar',O2,62,2),('oxygen 62 K, 2.5 bar',O2,62,2.5),('propane 105 K, 2 bar',C3H8,105,2)):
    a=F.satT(F.Tsat(P)); l=F.PT(P,T); p(nm,(a[3]-l[2])/(a[6]-a[3]))
p('water 10 C, 1.5 bar (4.19 kJ/kgK, 111.3 C, 2,226 kJ/kg)',4.19*(111.3-10)/2226)
