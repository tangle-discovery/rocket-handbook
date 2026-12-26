import math
from s01b_coldsteam_c3h8 import discharge
from props import C3H8,O2,CH4
from eq import mix,engine
MID=dict(gs=.25,gw=.20,gn=.05,gt=.08,gd=.14)
for nm,F,TL,pm,Pj,Tj,ms in (('fuel',C3H8,105,2,22,380,(4.5,)),('ox',O2,64,2.5,18,170,(3.6,3.7,3.8,3.9,4.2,4.5,4.7))):
    for m in ms:
        r=discharge(F,5,TL,pm,Pj,Tj,m,MID); print(nm,m,'p3 %.1f T3 %.0f x %.3f v %.0f q %.0f'%(r['p3'],r['T3'],r['x'],r['v'],r['q']) if r else None)
hp=(-128.2e3-11.6e3)/44.1e-3; ho=(-12.98e3-1.4e3)/32e-3
for Pc,eps,MR in ((15,100,2.9),(15,150,2.9),(50,100,3.0),(50,150,3.0)):
    b,H=mix((3,8),MR,hp,ho); e=engine(b,H,Pc,eps); print(Pc,eps,MR,'Tc %.0f c* %.0f ideal Isp %.1f exit T %.0f pe %.4f M %.1f'%(e['Tc'],e['cstar'],e['Ivac'],e['Te'],e['pe'],e['M']),{k:round(v,3) for k,v in e['n'].items()})
w=145/.3; r=.30; I_=.3**2*24
for pt in (3,5):
    om=0;t=0;h=.01
    while om<.98*w and t<300:
        p=pt+.5*725*(om*r)**2/1e5; md=p/1.5/50*7.26; T=md*(3480*math.sin(math.radians(2.6))*r-om*r*r); om+=T/I_*h; t+=h
    print('spin-up from',pt,'bar tank, cant 2.6 deg:',round(t),'s, reached',round(om/w,2))
b_=145**2/.3
for v in (40,60,80): print('inward droplet jet',v,'m/s climbs',round(v*v/2/b_*1e3),'mm, returns after',round(2*v/b_*1e3,2),'ms (no drag)')
print('ring load IN718 at 145 m/s MPa',8190*145**2/1e6,'chamber 2.4 kg pull kN',2.4*b_/1e3,'angular momentum',I_*w,'energy kJ',.5*I_*w*w/1e3)
print('warm metal: 8 kg copper 290->120 K gives MJ',8*340*170/1e6,'propane vapour kg',8*340*170/650e3)
