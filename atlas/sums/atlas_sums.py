"""Atlas pilot sums. Plain python, one process, seconds. Marks: inputs P (encyclopedia table / NG catalogue / NASA page as opened), G where said."""
import re,json,math,random
g0=9.80665; random.seed(1)
def nums(s): return [float(x.replace(',','')) for x in re.findall(r'\d[\d,]*\.?\d*',s)]
dens={'LH2 / LOX':(5.5,71,1141),'RP-1 / LOX':(2.6,810,1141),'CH4 / LOX':(3.6,423,1141),'N2O4 / UDMH':(2.6,793,1443),'N2O4 / MMH':(1.9,875,1443),'N2O4 / UH 25':(1.9,860,1443),'N2O4 / Aerozine 50':(1.9,900,1443),'RP-1 / H2O2':(8,810,1390)}
E=[]
for l in open('src/wiki/comp.txt'):
    c=l.rstrip('\n').split('|')
    if len(c)<14 or c[0]=='Engine': continue
    prop=c[6]; isp=c[8]; F=c[9]
    if 'Solid' in c[7] or 'fuel' in c[11]: continue
    # split glued values such as 1,098,000870,000 and 331297
    Fv=[float(x.replace(',','')) for x in re.findall(r'\d{1,3}(?:,\d{3})+',F)]
    Iv=[float(x) for x in re.findall(r'\d{3}(?:\.\d+)?',isp)]
    m=nums(c[11]); pc=nums(c[10])
    of=nums(c[13])
    if len(Iv)==0 or not Fv or not m: continue
    e=dict(n=c[0],prop=prop,cyc=c[7],Iv=max(Iv),Is=min(Iv) if len(Iv)>1 else None,Fv=max(Fv),Fs=min(Fv) if len(Fv)>1 and 'SL' in F else None,m=m[0],pc=pc[0] if pc else None,st=c[4])
    if prop in dens:
        r,rf,ro=dens[prop]; r=of[0] if of and of[0]>1 else r
        e['rho']=(1+r)/(1/rf*1+r/ro)
    e['tw']=e['Fv']/(e['m']*g0); E.append(e)
print('liquid engines with Isp, thrust, mass:',len(E))
# ---------- 1. mass model with leave-one-out error
def lsq(X,y):
    n=len(X[0]); A=[[sum(r[i]*r[j] for r in X)+(1e-9 if i==j else 0) for j in range(n)]+[sum(r[i]*v for r,v in zip(X,y))] for i in range(n)]
    for i in range(n):
        p=max(range(i,n),key=lambda k:abs(A[k][i])); A[i],A[p]=A[p],A[i]
        for k in range(n):
            if k!=i:
                f=A[k][i]/A[i][i]
                for j in range(i,n+1): A[k][j]-=f*A[i][j]
    return [A[i][n]/A[i][i] for i in range(n)]
P=[e for e in E if e['pc'] and e['prop'] in dens and e['m']>40 and 'Nuclear' not in e['cyc']]
def feat(e,full):
    v=[1,math.log(e['Fv']/1e6)]
    if full: v+= [math.log(e['pc']/100), 1.0 if e['prop']=='LH2 / LOX' else 0, 1.0 if 'Staged' in e['cyc'] else 0, 1.0 if 'Pressure' in e['cyc'] else 0]
    return v
for full in(0,1):
    err=[]
    for i,e in enumerate(P):
        tr=[q for q in P if q is not e]
        b=lsq([feat(q,full) for q in tr],[math.log(q['m']) for q in tr])
        err.append(math.log(e['m'])-sum(x*y for x,y in zip(b,feat(e,full))))
    s=math.sqrt(sum(x*x for x in err)/len(err)); a=sorted(abs(x) for x in err)
    b=lsq([feat(q,full) for q in P],[math.log(q['m']) for q in P])
    print(f'mass model {"6-term" if full else "thrust only"}: n={len(P)} leave-one-out rms {100*(math.exp(s)-1):.0f} %  median {100*(math.exp(a[len(a)//2])-1):.0f} %  90th {100*(math.exp(a[int(.9*len(a))])-1):.0f} %  coeffs',[round(x,3) for x in b])
    if full:
        w=sorted(zip(err,[e['n'] for e in P])); print('  lightest vs model',[(n[:12],round(100*(math.exp(x)-1))) for x,n in w[:4]],' heaviest',[(n[:12],round(100*(math.exp(x)-1))) for x,n in w[-4:]])
# ---------- 2. share of the field that is non-dominated against number of axes (solid motors, all from one catalogue)
M=[d for d in json.load(open('ng_motors.json')) if d['mp'] and d['mbo'] and d['Isp_eff'] and d['D_in'] and d['L_in'] and d['tb'] and d['I'] and d['F_lbf']]
for d in M:
    mt=d['mt'] or d['mp']+d['mbo']; d['mtot']=mt
    d['ax']=[d['Isp_eff'],-(d['mbo']/mt),d['I']/(d['D_in']**2*d['L_in']),d['F_lbf']/mt,-d['tb'],-(d['L_in']/d['D_in']),d['I']]
def front(S,k,eps=0):
    out=0
    for a in S:
        if not any(all(b[j]>=a[j]+eps*abs(a[j]) for j in range(k)) and any(b[j]>a[j]+eps*abs(a[j]) for j in range(k)) for b in S if b is not a): out+=1
    return out
S=[d['ax'] for d in M]
print('solid motors',len(S),'non-dominated with 1..7 axes:',[front(S,k) for k in range(1,8)],' with 2 % epsilon:',[front(S,k,.02) for k in range(1,8)])
# ---------- 3. first stage: prescribed gravity-turn pressure history, then stack fraction
def history(tw0=1.3,isp=310,dv=3700):
    h=v=0.;gam=math.pi/2;m=1.;md=tw0*g0/(isp*g0);t=0;H=[]
    burn=1-math.exp(-dv/(isp*g0))
    while 1-m<burn:
        p=math.exp(-h/7200); rho=1.225*p
        D=0.5*rho*v*v*0.3*(1/6800.)/1.0  # beta: CdA/m0 with m0/A = 6,800 kg/m2 [G]
        F=md*isp*g0*(1-.12*p)
        a=(F-D/1.)/m-g0*math.sin(gam); H.append((1-m,p))
        if v>70 and gam>1.5: gam=math.radians(86.5)
        if v>70: gam-=(g0-v*v/(6371e3+h))*math.cos(gam)/v*0.2
        v+=a*.2; h+=v*math.sin(gam)*.2; m-=md*.2; t+=.2
    pw=sum(p for _,p in H)/len(H)
    return pw,t,h,v
pw,t,h,v=history(); print(f'pressure weight of the climb {pw:.3f} (burn {t:.0f} s, height {h/1e3:.0f} km, speed {v:.0f} m/s)')
def stack(e,dv=3700,tw0=1.3,kt=None):
    if not e['Is'] or 'rho' not in e: return None
    Ie=e['Iv']-pw*(e['Iv']-e['Is'])
    Fs=e['Fs'] or e['Fv']*e['Is']/e['Iv']
    mf=math.exp(-dv/(g0*Ie)); mp=1-mf
    tank=(18. if 'LH2' in e['prop'] else 13.)*mp*1.03/e['rho']   # kg/m3 [G]
    eng=tw0*e['m']*g0/Fs; oth=0.012
    return Ie,mf-tank-eng-oth,tank,eng
R=[(stack(e),e) for e in E if stack(e) and stack(e)[1]>0]; R.sort(key=lambda x:-x[0][1])
print('FIRST STAGE: rank name  Isp_eff  stack fraction  tank  engine')
for i,(r,e) in enumerate(R): print(f'{i+1:2d} {e["n"][:22]:22s} {e["prop"][:11]:11s} {r[0]:6.1f} {r[1]:.4f} {r[2]:.4f} {r[3]:.4f}  T/W {e["tw"]:.0f}')
rk=lambda key:[e['n'] for _,e in sorted(R,key=key)]
print('best Isp_vac:',rk(lambda x:-x[1]['Iv'])[:3],' best T/W:',rk(lambda x:-x[1]['tw'])[:3])
# ---------- 4. upper stage, engines as built, one engine, 25 t stage+payload start, 4,300 m/s
print('UPPER STAGE 25 t at ignition, 4,300 m/s + gravity loss')
U=[]
for e in E:
    if 'rho' not in e or e['Fv']>1.4e6 or e['Fv']<2e4: continue
    a0=e['Fv']/25000/g0; dv=4300*(1+0.028/a0**2*0.1+0.004)  # loss law [G]
    mf=math.exp(-dv/(g0*e['Iv'])); mp=25000*(1-mf); tank=(22. if 'LH2' in e['prop'] else 16.)*mp*1.03/e['rho']+250
    U.append((25000*mf-tank-e['m'],e))
U.sort(key=lambda x:-x[0])
for p,e in U[:12]: print(f'   {e["n"][:24]:24s} payload {p:6.0f} kg  Isp {e["Iv"]:.1f} mass {e["m"]:.0f} F {e["Fv"]/1e3:.0f} kN')
# ---------- 5. kick motors: payload per kg of loaded motor
print('KICK: payload / loaded motor mass')
for dv in(1800,4000):
    K=[]
    for d in M:
        c=d['Isp_eff']*g0; r=math.exp(dv/c); # (pl+mt)/(pl+mbo)=r with effective Isp on total expended
        pl=(d['mtot']-r*d['mbo'])/(r-1); K.append((pl/d['mtot'],d['name']))
    K.sort(reverse=True); print('  dv',dv,[(n,round(x,3)) for x,n in K[:5]],'worst',[(n,round(x,3)) for x,n in K[-2:]])
# ---------- 6. one-second job
print('ONE SECOND: impulse delivered in the first second / loaded mass, m/s')
Q=[]
for d in M+[dict(name='BSM (wet 167 lb)',tb=.68,I=18400,mtot=167.,ign=0,F_lbf=22100)]:
    t0=(d.get('ign') or 0.02); tt=max(0,min(1-t0,d['tb'])); Q.append((d['F_lbf']*tt/d['mtot']*g0,d['name']))
Q.sort(reverse=True); print('  ',[(n,round(x)) for x,n in Q[:6]])
