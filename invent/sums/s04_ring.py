"""One solid ring motor against separate separation motors: case mass, inert fraction, one-nozzle-out moment, ring filling and ring tone, slip in stiffness."""
import math
Isp=240*9.80665; rho=1750.; g=9.80665
def ring(I,D,p=120e5,tb=.8,N=24,load=.80,sig=1000e6,rhoc=7850,tmin=1.0e-3,FS=1.5,noz=.45,ins=1.2e-3,rhoi=1200):
    mp=I/Isp; A=mp/rho/(math.pi*D)/load; r=math.sqrt(A/math.pi); t=max(tmin,FS*p*r/sig*(2*D/2-r)/(2*(D/2-r)))  # inner-side torus hoop term
    S=math.pi*D*2*math.pi*r; mc=S*t*rhoc*1.15; mi=S*ins*rhoi
    F=I/tb; At=F/1.55/p; dt=2*math.sqrt(At/N/math.pi)
    return dict(mp=mp,r_mm=r*1e3,t_mm=t*1e3,case=mc,ins=mi,noz=N*noz,brk=.15*(mc+mi),inert=1.15*(mc+mi)+N*noz,frac=mp/(mp+1.15*(mc+mi)+N*noz),F=F,dt_mm=dt*1e3)
print('--- booster-sized: total impulse of four separation motors of 20,000 lbf for 0.8 s')
I4=4*20000*4.44822*.8; print('impulse kN s',round(I4/1e3))
for D in (1.2,2.4,3.7,5.):
    for tm in (1.0e-3,2.0e-3): print(D,'m, min wall',tm*1e3,'mm',{k:round(v,3) for k,v in ring(I4,D,tmin=tm).items()})
print('--- small launcher stage: 1.2 m, 950 kg spent stage to 2.5 m/s')
for tm in (.8e-3,1.5e-3): print({k:round(v,3) for k,v in ring(950*2.5,1.2,p=70e5,tmin=tm,tb=.4,N=16,noz=.12).items()})
print('--- one out: moment as a share of F*R')
for N in (4,8,24): print(N,'separate motors, one dead: moment',round(1/N,4),' axial loss',round(1/N,3),'| ring, one hole blocked: moment',round(1/(N-1)*(1-1/N)**0,4) ,'at constant pressure p rises by',round((N/(N-1))**(1/(1-.35)),3))
# ring with total-area feedback: pc ~ (1/At)^(1/(1-n)); thrust ~ pc At
n=.35
for N in (8,16,24,32):
    a=(N-1)/N; pr=a**(-1/(1-n)); print('ring N',N,'one hole shut: pressure x%.3f thrust x%.3f moment/FR %.4f'%(pr,pr*a,pr/N))
a=1050.
for D in (1.2,3.7): print('ring',D,'m: first gas tone round the ring',round(a/(math.pi*D)),'Hz; time for a pressure wave half way round',round(math.pi*D/2/a*1e3,2),'ms; four start points',round(math.pi*D/8/a*1e3,2),'ms')
print('tilt: 950 kg stage, Iyy = m(3R^2+L^2)/12 with L 10 m; four motors one dead for 0.4 s')
m=950;R=.6;L=10;Iy=m*(3*R*R+L*L)/12;Imp=m*2.5
for nm,f in (('4 motors one dead',.25/.75*.75),('ring 16 one shut',.0625)): print(nm,'tilt rate %.2f deg/s, lateral recontact time through 1.0 m of nested bell and 25 mm gap'%(math.degrees(f*Imp*R/Iy)))
