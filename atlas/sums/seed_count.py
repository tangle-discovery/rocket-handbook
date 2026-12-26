"""How many distinct real devices the three opened pages already give, and which fields are missing."""
import re,json
W=[l.rstrip('\n').split('|') for l in open('src/wiki/comp.txt')]
W=[c for c in W if len(c)>=14 and c[0]!='Engine']
f=dict(isp=8,thrust=9,pc=10,mass=11,tw=12,of=13)
print('encyclopedia rows',len(W),{k:sum(1 for c in W if c[i]) for k,i in f.items()})
flown=[c for c in W if c[4] in('Active','Retired')]; print('of which active or retired',len(flown))
print('all four of Isp, thrust, chamber pressure, mass:',sum(1 for c in W if c[8] and c[9] and c[10] and c[11]))
M=json.load(open('ng_motors.json')); print('catalogue motors',len(M))
s=0;t=None;heads=0
for l in open('src/soa/soa.txt'):
    if l.startswith('TABLE'): t=int(l.split()[1]); continue
    c=l.split('|')
    if t and 2<=t<=14 and len(c)>7 and c[0] not in('Manufacturer','—') : s+=1
print('NASA small-spacecraft rows',s)
print('total rows',len(W)+len(M)+s)
