"""Check of the one-dimensional injector model on a measured steam injector: saturated steam at 200 psia lifted water from 14.7 to 200 psia at 10.3 kg water per kg steam (NASA TN D-6033, citing a 1910 book)."""
import math
rows=[]
for l in open('nist/h2o_sat.tsv').read().split('\n')[1:]:
    c=l.split('\t')
    try: rows.append([float(c[i]) for i in (0,1,2,5,6,14,17,18)])
    except Exception: pass
rows.sort()
def at(k,v):
    for a,b in zip(rows,rows[1:]):
        if a[k]<=v<=b[k]:
            w=(v-a[k])/(b[k]-a[k]) if b[k]>a[k] else 0; return [x+w*(y-x) for x,y in zip(a,b)]
def run(Pj,TL,pt,m,L,pm):
    j=at(1,Pj); s=at(1,pm); x=(j[7]-s[4])/(s[7]-s[4]); h1=s[3]+x*(s[6]-s[3]); vV=math.sqrt(2e3*(j[6]-h1)*(1-L['gs']))
    l=at(0,TL); vL=math.sqrt(max(0,2*(pt-pm)*1e5/l[2]/(1+L['gw']))); v=(vV+m*vL)/(1+m)*(1-L['gn'])
    h=(j[6]+m*l[3])/(1+m)-v*v/2e3
    if h<s[3]: q=0; r1=at(3,h)[2]
    else: q=(h-s[3])/(s[6]-s[3]); r1=1/(q/s[5]+(1-q)/s[2])
    r2=at(3,(j[6]+m*l[3])/(1+m))[2]; k=min(1,r1/r2)
    return pm+(r1*v*v*(1-k)+.5*r2*(k*v)**2*(1-L['gt']-L['gd']))/1e5,q,vV,v
H=dict(gs=.37,gw=.30,gn=.05,gt=.10,gd=.14); M=dict(gs=.25,gw=.20,gn=.05,gt=.08,gd=.14); G=dict(gs=.12,gw=.10,gn=.03,gt=.05,gd=.10)
print('measured: 13.8 bar out at 13.8 bar steam, 10.3 kg water per kg steam')
for nm,L in (('2015 rig losses',H),('mid',M),('good',G)):
    b=max((run(13.79,294,1.013,10.3,L,p),p) for p in (.1,.15,.2,.3,.4,.5,.6,.7,.8,.9)); print(nm,'best %.1f bar at mixing pressure %.2f bar, quality %.3f, steam jet %.0f m/s, mixed %.0f m/s'%(b[0][0],b[1],*b[0][1:]))
