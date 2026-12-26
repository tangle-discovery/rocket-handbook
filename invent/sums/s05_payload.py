"""Same small rocket, same spent mass except the engine: burnout-mass and payload change for each upper-stage engine. Rocket equation only."""
import math
g=9.80665; mp=2000.; mpl=300.; dry=250.
def dv(I,ms,mpl): return I*g*math.log((ms+mpl+mp)/(ms+mpl))
base=dv(343,dry,mpl); print('reference dv',round(base),'m/s (343 s, 250 kg burnout [G], 300 kg payload)')
def pay(I,ms):
    lo,hi=0,900
    for _ in range(60):
        c=.5*(lo+hi)
        if dv(I,ms,c)>base: lo=c
        else: hi=c
    return lo
# engine-specific mass: Rutherford 35 kg + motors in it + battery left at burnout (one of three)
P=74.; tb=mp*343*g/25.8e3; E=P*tb/.85/3600; print('burn',round(tb),'s; battery energy',round(E,1),'kWh; at 180 Wh/kg',round(E/.18),'kg, a third carried to the end',round(E/.18/3))
tank=lambda p: 2*p*1e5*(2000/1000.)*4430/(900e6/1.5)*1.6   # pV sphere-cylinder Ti-class, 1.6 for fittings and minimum gauge
for nm,I,eng,p in(('Rutherford-class, electric',343,35+E/.18/3+E/.18*2/3*.5,3),('A self-pumping 18 bar',357,48,5),('A self-pumping 12 bar',355,58,5),('B spinning 50 bar',361,42,3),('pressure-fed 12 bar',350,45+2000/1000.*22e5/(2077*250)*11,22),('RL10-class LH2 expander (tank penalty)',450,170,3)):
    ms=dry-35-E/.18/3-E/.18/3+eng+tank(p)-tank(3)+(140 if 'LH2' in nm else 0)
    pl=pay(I,ms); print(f'{nm}: Isp {I}, engine and its power {eng:.0f} kg, tank {tank(p):.0f} kg, payload {pl:.0f} kg')
print('payload per second of Isp',round(pay(344,dry)-pay(343,dry),2),'kg; per kg of burnout mass',round(pay(343,dry-1)-pay(343,dry),2))
