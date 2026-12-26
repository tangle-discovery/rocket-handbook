"""Equilibrium C-H-O gas (CO CO2 H2 H2O OH H O O2) with GRI-Mech 3.0 NASA-7 polynomials: chamber state, c*, shifting vacuum Isp."""
import math,os
R=8.314462
SP={'CO':(1,0,1),'CO2':(1,0,2),'H2':(0,2,0),'H2O':(0,2,1),'OH':(0,1,1),'H':(0,1,0),'O':(0,0,1),'O2':(0,0,2)}
W={'C':12.011,'H':1.008,'O':15.999}
C={}
L=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nist','thermo30.dat')).read().split('\n')
for i,l in enumerate(L):
    if len(l)>=80 and l[79]=='1' and l.split()[0] in SP:
        v=[]
        for k in (1,2,3):
            for j in range(5):
                s=L[i+k][15*j:15*j+15].strip()
                if s: v.append(float(s))
        C[l.split()[0]]=(v[:7],v[7:14])
def th(sp,T):
    a=C[sp][0] if T>1000 else C[sp][1]
    cp=a[0]+a[1]*T+a[2]*T**2+a[3]*T**3+a[4]*T**4
    h=a[0]+a[1]*T/2+a[2]*T**2/3+a[3]*T**3/4+a[4]*T**4/5+a[5]/T
    s=a[0]*math.log(T)+a[1]*T+a[2]*T**2/2+a[3]*T**3/3+a[4]*T**4/4+a[6]
    return cp,h,s
def solve3(A,b):
    A=[r[:]+[b[i]] for i,r in enumerate(A)]; n=len(b)
    for i in range(n):
        p=max(range(i,n),key=lambda k:abs(A[k][i])); A[i],A[p]=A[p],A[i]
        for k in range(i+1,n):
            f=A[k][i]/A[i][i]
            for j in range(i,n+1): A[k][j]-=f*A[i][j]
    x=[0]*n
    for i in range(n-1,-1,-1): x[i]=(A[i][n]-sum(A[i][j]*x[j] for j in range(i+1,n)))/A[i][i]
    return x
def comp(b,T,P,g=None):
    """b = mol of C,H,O per kg; P in bar; Gordon-McBride TP iteration."""
    names=[s for s in SP if any(b[i]>0 and SP[s][i] for i in range(3)) and not any(SP[s][i] and b[i]==0 for i in range(3))]
    mu={s:(lambda t:t[1]-t[2])(th(s,T)) for s in names}
    n=dict(g) if g else {s:sum(b)/len(names)/2 for s in names}; N=sum(n.values())
    for it in range(200):
        m={s:mu[s]+math.log(n[s]/N)+math.log(P/1.01325) for s in names}
        A=[[sum(SP[s][i]*SP[s][j]*n[s] for s in names) for j in range(3)]+[sum(SP[s][i]*n[s] for s in names)] for i in range(3)]
        A.append([sum(SP[s][j]*n[s] for s in names) for j in range(3)]+[sum(n.values())-N])
        rhs=[b[i]-sum(SP[s][i]*n[s] for s in names)+sum(SP[s][i]*n[s]*m[s] for s in names) for i in range(3)]
        rhs.append(N-sum(n.values())+sum(n[s]*m[s] for s in names))
        x=solve3(A,rhs); d={s:sum(SP[s][i]*x[i] for i in range(3))+x[3]-m[s] for s in names}
        big=max(max(abs(v) for v in d.values()),abs(x[3])*5); lam=min(1,2/big if big>0 else 1)
        for s in names: n[s]*=math.exp(lam*d[s])
        N*=math.exp(lam*x[3])
        if big<1e-9: break
    return n
def props(n,T,P):
    N=sum(n.values()); H=sum(n[s]*th(s,T)[1] for s in n)*R*T
    S=sum(n[s]*(th(s,T)[2]-math.log(max(n[s],1e-99)/N)-math.log(P/1.01325)) for s in n)*R
    return H,S,N*R*T/(P*1e5)      # J/kg, J/kgK, m3/kg
def bis(f,a,b,k=40):
    fa=f(a)
    for _ in range(k):
        c=.5*(a+b); fc=f(c)
        if (fc>0)==(fa>0): a=c
        else: b=c
    return .5*(a+b)
def engine(b,H0,Pc,eps):
    Tc=bis(lambda T:props(comp(b,T,Pc),T,Pc)[0]-H0,1500,4200,30); n=comp(b,Tc,Pc); H,S,v=props(n,Tc,Pc)
    def exp(P):
        T=bis(lambda T:props(comp(b,T,P),T,P)[1]-S,300,Tc,30); h,_,v=props(comp(b,T,P),T,P); u=math.sqrt(max(0,2*(H-h))); return T,u,v
    # throat = max mass flux
    lo,hi=.45*Pc,.7*Pc
    for _ in range(18):
        a=lo+(hi-lo)/3; c=hi-(hi-lo)/3; ga=(lambda e:e[1]/e[2])(exp(a)); gc=(lambda e:e[1]/e[2])(exp(c))
        if ga>gc: hi=c
        else: lo=a
    pt=.5*(lo+hi); Tt,ut,vt=exp(pt); G=ut/vt
    lp=bis(lambda q:(lambda e:G*e[2]/e[1])(exp(math.exp(q)))-eps,math.log(Pc*1e-5),math.log(pt*.9),30); pe=math.exp(lp); Te,ue,ve=exp(pe)
    return dict(Tc=Tc,cstar=Pc*1e5/G,Tt=Tt,pe=pe,Te=Te,ue=ue,Ivac=(ue+pe*1e5*eps/G)/9.80665,M=1e3/sum(n.values()),n={s:n[s]/sum(n.values()) for s in n})
def mix(fuel,MR,hf_f,hf_o):
    """fuel=(C,H); hf_f, hf_o liquid enthalpy J/kg (formation basis)."""
    wf=fuel[0]*W['C']+fuel[1]*W['H']; f=1/(1+MR); o=MR/(1+MR)
    return (fuel[0]*f*1e3/wf,fuel[1]*f*1e3/wf,o*1e3/W['O']),f*hf_f+o*hf_o
if __name__=='__main__':
    # check against NASA CEA-class value: H2/O2 at 1000 psia is the usual test; here LOX/propane and LOX/methane
    # propane hf gas -104.7 kJ/mol; liquid at 231 K -128.2 kJ/mol; at 95 K minus cp*(136 K) ~ -11.6 kJ/mol. O2 liquid at 90 K -12.98 kJ/mol; at 66 K -0.0407*32=-1.3
    hp=(-128.2e3-11.6e3)/44.1e-3; ho=(-12.98e3-1.3e3)/32e-3
    for Pc,eps,MRs in((18,150,(2.6,2.9,3.2)),(70,150,(2.8,3.1)),(12,150,(2.8,))):
        for MR in MRs:
            b,H=mix((3,8),MR,hp,ho); e=engine(b,H,Pc,eps); print(Pc,eps,MR,{k:(round(v,3) if not isinstance(v,dict) else None) for k,v in e.items()},flush=True)
