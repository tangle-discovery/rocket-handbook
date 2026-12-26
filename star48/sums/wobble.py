"""Does a passive slag pool drive or damp nutation? Three independent looks.
 A point mass on a spring-dashpot, linear eigenvalues
 B the same, full nonlinear rigid body + point mass, time-marched
 C rotating shallow-water annular pool in the aft dome, coupled to the body, generalised eigenproblem
 D Kelvin inertial modes of a closed cylinder against the nutation frequency
WESTAR V mass properties: AL-TR-89-084 appendix A. Vehicle mass is a GUESS (1,250 kg at burnout)."""
import numpy as np
from math import *
SL=1.3558179; ft=.3048
I1=lambda t:(2124.097-t*(12.932835+.048777056*t))*SL
I0=lambda t:(586.776-t*(.6186363636+.027954545454*t))*SL
Om=lambda t:5.375-8.2352941e-4*t+3.87543252595e-5*t*t
Lcg=lambda t:(6.3025731+t*(.02190887+t*(-7.55762e-5+t*2.678833e-6)))*ft
Fth=[14.6e3,13.3e3,13.6e3,12.7e3,13.1e3,14.2e3,14.1e3,14.9e3,15.5e3,16.2e3,16.7e3,16.9e3,17.1e3,17.1e3,16.6e3,15.8e3,15.6e3,15.2e3] # read off fig 4.2.2, lbf
def acc(t,mb=1250.): 
    F=np.interp(t,np.arange(18)*5,Fth)*4.448; return F/(mb+2010*(1-t/84.1 if t<84.1 else 0))
U=SL*180/pi  # ft-lbf/(deg/s) -> N m s
print("t  a[m/s2] sigma l  l(sigma Om)^2  Om^2 R_dome  a/(Om^2 R)")
for t in (0,20,40,55,70,85):
    s=I0(t)/I1(t);l=Lcg(t)-.56;O=Om(t);print(f"{t:3d} {acc(t):5.1f} {s:.3f} {l:.2f} {l*(s*O)**2:5.1f} {O*O*.62:5.1f} {acc(t)/(O*O*.62):.2f}")
# ---------- A
def eigA(t,mu,q0,c,a=None):
    """q0 = pool natural frequency seen from inertial axes, sqrt(kappa a)"""
    s=I0(t)/I1(t);l=Lcg(t)-.56;O=Om(t);lam=(s-1)*O;It=I1(t);a=acc(t) if a is None else a
    k=q0*q0
    # s'' = -2iO s' + O^2 s - k s - c s' - i l w' + l O w ; It(w'-i lam w)= i mu (a s + l (s''+2iO s' - O^2 s + i l w' - l O w)) = i mu(a s - l k s - l c s')
    # unknown [s,s',w]
    A=np.zeros((3,3),complex)
    A[0,1]=1
    A[2]=[1j*mu*(a-l*k)/It,-1j*mu*l*c/It,1j*lam]
    A[1]=np.array([O*O-k,-2j*O-c,l*O],complex)-1j*l*A[2]
    e,v=np.linalg.eig(A); i=np.argmin(abs(e-1j*lam)); return e[i],max(e.real),e
t=80.;s=I0(t)/I1(t);O=Om(t)
print("A: nutation-mode growth 1/s at t=80, sigma*Om=%.2f rad/s, for pool frequency q0 (inertial) and slag mass; c=0.3/s"%(s*O))
for mu in (.5,2.5,5,13):
    print(f"  {mu:5.1f} kg: "+"  ".join(f"q{q:.1f}:{eigA(t,mu,q,.3)[1]:+.3f}" for q in (1.5,2.,2.4,2.6,2.8,3.,3.4,4,6,9)))
print("  thrust off (a=0), stiff wall spring q0=9 : ",[f"{mu}kg {eigA(t,mu,9.,.3,a=0.)[0].real:+.5f}" for mu in (.5,2.5,13)]," thrust on:",[f"{mu}kg {eigA(t,mu,9.,.3)[0].real:+.5f}" for mu in (.5,2.5,13)])
print("  smallest slag that gives net +0.33/s (0.2 seen + jet damping) at exact resonance:",next((m for m in np.arange(.2,40,.2) if max(eigA(t,m,q,.1)[1] for q in np.arange(s*O-.6,s*O+.6,.1))>.33),None),"kg")
# ---------- B nonlinear
def nonlin(t0,mu,q0,c,a,T=8.,w0=.02):
    I_t,I_s,O,l=I1(t0),I0(t0),Om(t0),Lcg(t0)-.56; k=q0*q0;M=3000.
    def f(x):
        px,py,vx,vy,wx,wy,wz=x
        W=np.array([wx,wy,wz]);r=np.array([px,py,-l]);v=np.array([vx,vy,0.])
        Fx,Fy=-mu*(k*px+c*vx),-mu*(k*py+c*vy)      # on slag, lateral
        # iterate for the axial constraint force and angular acceleration
        dW=np.zeros(3)
        for _ in range(4):
            Acm=np.array([-Fx/M,-Fy/M,a])
            Arot=np.cross(dW,r)+np.cross(W,np.cross(W,r))+2*np.cross(W,v)
            Fz=mu*(Acm[2]+Arot[2])
            N=np.cross(r,-np.array([Fx,Fy,Fz]))
            dW=np.array([(N[0]-(I_s-I_t)*wy*wz)/I_t,(N[1]+(I_s-I_t)*wx*wz)/I_t,N[2]/I_s])
        ar=np.array([Fx,Fy,0])/mu-(Acm+Arot)
        return np.array([vx,vy,ar[0],ar[1],dW[0],dW[1],dW[2]])
    x=np.array([0,0,0,0,w0,0,O],float);h=.01;n=int(T/h);am=[]
    for i in range(n):
        k1=f(x);k2=f(x+h/2*k1);k3=f(x+h/2*k2);k4=f(x+h*k3);x=x+h/6*(k1+2*k2+2*k3+k4);am.append(hypot(x[4],x[5]))
    am=np.array(am);j=n//2;return np.log(am[j:].mean()/am[:j].mean())/(T/2)
print("B nonlinear growth 1/s (10 kg, c=1/s): thrust on, stiff %.5f (linear %.5f); thrust off, stiff %.5f (linear %.5f); thrust on, at resonance %.3f (linear %.3f)"%(
  nonlin(t,10,9.,1.,acc(t)),eigA(t,10,9.,1.)[0].real,nonlin(t,10,9.,1.,0.),eigA(t,10,9.,1.,a=0.)[0].real,nonlin(t,10,s*O,.3,acc(t),T=8.,w0=.002),eigA(t,10,s*O,.3)[1]))
# ---------- C
def pool(a,O,V,R=.6205,r1=.20,n=48):
    """equilibrium pool in a spherical aft dome against the nozzle root; returns r, H, Zr"""
    zb=lambda r:R-np.sqrt(R*R-r*r)
    def vol(Z0,ret=False):
        rr=np.linspace(r1,R*.999,1500);H=Z0+O*O*rr**2/2/a-zb(rr);ok=H>0
        if not ok.any(): return (0,None) if ret else 0
        i0=np.argmax(ok);i1=len(ok)-np.argmax(ok[::-1])-1
        v=np.sum((2*pi*rr*np.maximum(H,0)))*(rr[1]-rr[0]);return (v,(rr[i0],rr[i1])) if ret else v
    lo,hi=-1.,1.
    for _ in range(60):
        m=(lo+hi)/2
        if vol(m)<V: lo=m
        else: hi=m
    v,(ra,rb)=vol(hi,True);e=np.linspace(ra,rb,n+1);rc=(e[1:]+e[:-1])/2
    H=lambda r:np.maximum(hi+O*O*r**2/2/a-zb(r),1e-6);return ra,rb,e,rc,H
def eigC(t,ms,c=.1,mb=1250.,rho=2800.,O=None,a=None,It=None,Is=None,l=None):
    O=Om(t) if O is None else O;a=acc(t,mb) if a is None else a;It=It or I1(t);Is=Is or I0(t);l=l or Lcg(t)-.56;lam=(Is/It-1)*O
    ra,rb,e,rc,H=pool(a,O,ms/rho);n=len(rc);d=e[1]-e[0];N=3*n+2
    # eta at centres (0..n-1), u at faces (0..n), v at centres
    iu=lambda j:n+j; iv=lambda j:2*n+1+j; iw=3*n+1
    M=np.eye(N,dtype=complex);K=np.zeros((N,N),complex);He=H(e);Hc=H(rc);He[-1]=0
    for j in range(n):
        K[j,iu(j+1)]-=e[j+1]*He[j+1]/rc[j]/d;K[j,iu(j)]+=e[j]*He[j]/rc[j]/d;K[j,iv(j)]-=1j*Hc[j]/rc[j]
        K[iv(j),iu(j)]-=O;K[iv(j),iu(j+1)]-=O;K[iv(j),j]-=1j*a/rc[j];K[iv(j),iv(j)]-=c;M[iv(j),iw]=l;K[iv(j),iw]+=1j*l*O
    for j in range(1,n):
        Zr=O*O*e[j]/a
        K[iu(j),iv(j-1)]+=O;K[iu(j),iv(j)]+=O;K[iu(j),j]-=a/d;K[iu(j),j-1]+=a/d;K[iu(j),iu(j)]-=c
        M[iu(j),iw]=-1j*l-1j*e[j]*Zr;K[iu(j),iw]+=l*O-e[j]*Zr*O
    for j in (0,n): K[iu(j),iu(j)]=-1e3   # wall and shoreline: no flow
    S=rho*pi*rc**2*d; Pu=rho*pi*rc*Hc*d
    M[iw,iw]=It+l*l*ms;K[iw,iw]=-1j*lam*It+1j*O*l*l*ms
    for j in range(n):
        M[iw,iu(j)]+=1j*l*Pu[j]/2;M[iw,iu(j+1)]+=1j*l*Pu[j]/2;M[iw,iv(j)]+=1j*l*(-1j)*Pu[j]
        K[iw,j]+=-1j*a*S[j]+1j*l*O*O*S[j]
        K[iw,iu(j)]+=-2*l*O*Pu[j]/2;K[iw,iu(j+1)]+=-2*l*O*Pu[j]/2;K[iw,iv(j)]+=-2*l*O*(-1j)*Pu[j]
    q,v=np.linalg.eig(np.linalg.solve(M,K));i=np.argmax(abs(v[iw])/np.linalg.norm(v,axis=0));near=[x for x in q if abs(x)<60 and abs(x.real)<20]
    return q[i],lam,max(near,key=lambda x:x.real),(ra,rb,Hc.max())
if __name__=="__main__":
    print("C shallow-water pool: slag kg -> nutation-mode growth 1/s | fastest-growing mode of all | depth mm, shoreline r")
    for T in (40.,55.,70.,80.):
        print(f"  t={T:.0f} a={acc(T):.0f}")
        for ms in (.3,1,2.5,5,10,20):
            q,lam,mx,g=eigC(T,ms);print(f"    {ms:5.1f} kg {q.real:+.4f} | {mx.real:+.4f} at {-mx.imag:+.2f} rad/s (nutation {lam:+.2f}) | {g[2]*1e3:.1f} mm, {g[0]:.2f}-{g[1]:.2f} m")
    print("  grid check n via c: 5 kg t=80 c=.03 %.4f c=.1 %.4f c=.5 %.4f"%tuple(eigC(80.,5.,c=c)[0].real for c in (.03,.1,.5)))
    # ---------- D Kelvin
    def J(n,x): 
        th=(np.arange(400)+.5)*pi/400;return np.mean(np.cos(n*th-x*np.sin(th)))
    def modes(b,nax,k=3):   # length 2b radii; nu/Om in (0,2) retrograde/prograde for m=1
        out=[]
        for sg in (+1,-1):
            f=lambda nu:(lambda xi:xi*(J(0,xi)-J(1,xi)/xi)+sg*(2/nu)*J(1,xi))(nax*pi/(2*b)*sqrt(4/nu**2-1))
            g=np.linspace(.12,1.98,400);y=[f(x) for x in g]
            for i in range(399):
                if y[i]*y[i+1]<0: out.append((sg,round((g[i]+g[i+1])/2,3)))
        return out
    bt=[2.06,1.86,1.16,1.11,1.07,1.03,1.0,.97,.95,.93,.94,.96,.99,1.01,1.04,1.06,1.09,1.11]
    print("D Kelvin m=1 n=1 closed cylinder, nu/Om; +1 = retrograde (the nutation sense), -1 = prograde")
    for i in range(0,18,2):
        T=5*i;print(f"  t={T:2d} b={bt[i]:.2f} need {1-I0(T)/I1(T):.3f}  modes {[m for m in modes(bt[i],1) if m[1]>.3][:8]}")
    print("E robustness of C at t=80, nutation-mode growth 1/s")
    for mb in (1000.,1500.): print(f"  vehicle {mb:.0f} kg a={acc(80.,mb):.0f}:",[f"{m}kg {eigC(80.,m,mb=mb)[0].real:+.4f}" for m in (1.,5.,13.)])
    for l in (1.6,2.6): print(f"  arm {l} m:",[f"{m}kg {eigC(80.,m,l=l)[0].real:+.4f}" for m in (1.,5.,13.)])
    print("  sign test, 5 kg: sweep thrust acceleration a; predicted sign change at l(sigma Om)^2 = %.1f"%((Lcg(80.)-.56)*(I0(80.)/I1(80.)*Om(80.))**2),[f"a={a:g}: {eigC(80.,5.,a=a)[0].real:+.5f}" for a in (22.,25.,30.,51.)])
    print("  sign test A (stiff pendulum q0=9), a sweep:",[f"a={a:g}: {eigA(80.,5.,9.,.3,a=a)[0].real:+.6f}" for a in (0.,5.,10.,13.,14.,16.,20.,51.)])
