"""Exhaust-power audit of NASA's small-spacecraft propulsion tables, and T/W audit of the encyclopedia table.
P_jet = F g0 Isp / 2 must be below input power for a separately powered thruster."""
import re
g=9.80665
rows=[];t=None
for l in open('src/soa/soa.txt'):
    if l.startswith('TABLE'): t=int(l.split()[1]); continue
    c=l.rstrip('\n').split('|')
    if t in(8,9,10,11,12,13,14) and len(c)>7: rows.append((t,c))
def first(s):
    m=re.search(r'(\d+)\s*x\s*([\d.,]+)',s)
    if m: return float(m.group(1))*float(m.group(2).replace(',',''))
    m=re.search(r'\d[\d,]*\.?\d*',s); return float(m.group().replace(',','')) if m else None
idx={8:(3,4,8),9:(3,4,8),10:(4,5,9),11:(3,4,8),12:(3,4,8),13:(3,5,9),14:(3,4,8)}
n=bad=0
for t,c in rows:
    a,b,p=idx[t]
    if len(c)<=p: continue
    F,I,P=first(c[a]),first(c[b]),first(c[p])
    if not(F and I and P): continue
    n+=1; eta=F*1e-3*g*I/2/P
    if eta>1: bad+=1; print(f'table {t} {c[1][:34]:34s} F={F:g} "mN" Isp={I:g} P={P:g} W  jet/input={eta:.3g}  if uN: {eta/1000:.3f}')
print('checked',n,'impossible',bad)
print('--- T/W audit of encyclopedia table')
k=0;m=0
for l in open('src/wiki/comp.txt'):
    c=l.rstrip('\n').split('|')
    if len(c)<14: continue
    try:
        F=float(re.search(r'\d[\d,]*',c[9]).group().replace(',','')); M=float(re.search(r'\d[\d,]*\.?\d*',c[11]).group().replace(',','')); T=float(re.search(r'\d+\.?\d*',c[12]).group())
        Fs=[float(x.replace(',','')) for x in re.findall(r'\d[\d,]{4,}',c[9])]
    except AttributeError: continue
    if 'fuel' in c[11]: continue
    k+=1; r=min((abs(f/(M*g)/T-1),f/(M*g)) for f in Fs or [F])
    if r[0]>0.05: m+=1; print(f'{c[0][:26]:26s} listed T/W {T:7.2f}  best recomputed {r[1]:7.2f}  off {100*r[0]:.0f}%')
print('T/W rows',k,'off by more than 5%',m)
