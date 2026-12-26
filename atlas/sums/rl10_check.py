"""Printed RL10A-3-3A values (NTRS 19970010379) put through conservation checks. Also catalogue unit checks."""
import math
g0=9.80665; lb=.45359237; lbf=4.4482216; psi=6894.757; in2=6.4516e-4
F=16452*lbf; md=37.36*lb; pc=482*psi
print('thrust kN %.2f  mdot kg/s %.3f  Isp %.1f s (printed 440.3)'%(F/1e3,md,F/md/g0))
for n,A in(('2.47 in read as a diameter',math.pi/4*2.47**2),('2.47 in read as a radius',math.pi*2.47**2),('text: physical area',19.19),('text: effective area',18.85)):
    print('%-28s %.2f in2  C_F = F/(pc At) = %.3f'%(n,A,F/(pc*A*in2)))
cs=pc*18.85*in2/md; print('c* = pc At_eff/mdot = %.0f m/s = %.0f ft/s; printed 7824 "in/sec" = %.0f m/s'%(cs,cs/.3048,7824*.0254))
print('throat diameter %.1f mm, chamber %.1f mm, exit %.0f mm at area ratio 61'%(2*2.47*25.4,2*5.13*25.4,math.sqrt(61)*2*2.47*25.4))
hp=745.7
pf=(16969*6.051/.5810+17989*6.008/.5619)/550*hp/1e3; po=1212*31.40/.6422/550*hp/1e3
print('pump shaft power: hydrogen %.0f kW, oxygen %.0f kW, sum %.0f kW'%(pf,po,pf+po))
q=7994*1.05506; print('jacket heat %.2f MW, mean flux %.2f MW/m2 over 7,200 in2; share of jet power %.1f %%'%(q/1e3,q/1e3/(7200*in2),100*q*1e3/(F*F/md/2)))
print('H2 cp implied by jacket: %.1f kJ/kg/K'%(q/(5.973*lb)/(344.4/1.8)))
print('turbine power at that cp: %.0f kW'%(5.89*lb*24.5/1.8*q/(5.973*lb)/(344.4/1.8)))
print('stage head sum %.1f km; tip speed %.0f m/s; head coefficient first stage %.2f'%((16969+17989)*.3048/1e3,31537*2*math.pi/60*7.07*.0254/2,16969*.3048*g0/(31537*2*math.pi/60*7.07*.0254/2)**2))
Ns=31537*math.sqrt(6.051/4.42*448.83)/16969**.75; print('specific speed first hydrogen stage (US units) %.0f'%Ns)
print('launch abort motor: propellant x Isp = %.3f million lbf s; printed "1,046,600 Mlbf-sec"; mean T/W %.0f'%(4750*226.4/1e6,261000/7629))
print('separation motor: propellant x Isp = %.0f lbf s, printed 18,400; mean T/W %.0f'%(77*239,22100/167))
c=10000/-math.log(.70/1.5); print('cruise within 1.5x of 0.70: c >= %.0f m/s, Isp >= %.0f s, jet energy %.0f MJ/kg; lift-off at T/W 1.2 then needs %.0f kW/kg, alpha <= %.4f kg/kW'%(c,c/g0,c*c/2e6,1.2*g0*c/2e3,1/(1.2*g0*c/2e3)))
