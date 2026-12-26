"""Landing motor as an air cushion: annular jet round the base of a capsule. Exponential peripheral-jet theory, quasi-steady.
Lift = J*cos + dp*S, dp = p_jet-side curtain J'(1+sin th)/h capped at 60 kPa. Compared with a fixed-thrust motor lit at the same sensed height."""
import math,random
g=9.80665
def fall(kind,m,D,v0,h0,J0,tau,tb,vp,th=45,chute=True,surf=0.0):
    S=math.pi*D*D/4; h=h0; v=v0; t=0; dt=5e-4; imp=0; amax=0; k=m*g/vp**2
    while t<6:
        J=J0 if t<tb else J0*math.exp(-(t-tb)/tau)
        if J<.01*J0: J=0
        if kind=='ring':
            gap=max(h+surf,.02); L=J*math.cos(math.radians(th))+min(60e3,J/(math.pi*D)*(1+math.sin(math.radians(th)))/gap)*S
        else: L=J
        drag=k*v*v if (v>0 and chute) else 0
        a=g-(L+drag)/m; v+=a*dt; h-=v*dt; t+=dt; imp+=J*dt; amax=max(amax,-a)
        if h<=0: return v,imp,amax,t
        if J==0 and v<=0 and h>0: # falls the rest
            return math.sqrt(max(0,2*g*h+v*v)),imp,amax,t
    return math.sqrt(max(0,2*g*h+v*v)),imp,amax,t
def mc(kind,J0,tau,tb,h0,n=60,seed=1,m=2900,D=2.2,v0=7.0):
    random.seed(seed); vs=[]; im=0; am=[]
    for _ in range(n):
        v,i,a,_t=fall(kind,m*random.gauss(1,.03),D,v0*random.gauss(1,.08),max(.2,h0+random.gauss(0,.10)),J0*random.gauss(1,.05),tau,tb,v0,surf=abs(random.gauss(0,.05)))
        vs.append(v); im+=i/n; am.append(a)
    vs.sort(); am.sort(); return vs[n//2],vs[int(.95*n)],im,am[int(.95*n)]/g
if __name__=='__main__':
    best={}
    for kind,Js,taus,tbs in(('fixed',(60e3,90e3,130e3,180e3),(.03,),(.08,.11,.15,.2,.25,.3)),('ring',(6e3,9e3,13e3,18e3,25e3,40e3),(.03,.15,.4,.8),(.05,.1,.2,.4))):
        for h0 in (.8,1.2):
            for J in Js:
                for tau in taus:
                    for tb in tbs:
                        r=mc(kind,J,tau,tb,h0,n=14)
                        if kind not in best or r[1]<best[kind][0][1]: best[kind]=(r,J,tau,tb,h0)
    for k,b in best.items():
        r=mc(k,*b[1:4],b[4],n=300,seed=9); print(k,'J %.0f kN tau %.2f tb %.2f h0 %.1f'%(b[1]/1e3,*b[2:]),'touchdown median %.2f, 95%% %.2f m/s, impulse %.1f kN s, propellant at 240 s %.1f kg, peak %.1f g'%(*r[:3],r[2]/2354*1e3/1e0,r[3]))
