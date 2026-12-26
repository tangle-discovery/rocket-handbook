"""Axisymmetric, irrotational, constant-gamma method of characteristics.
Truncated-ideal base + prescribed-pressure extension. Lengths in throat radii.
Hand tool: plain Python, no viscosity. Not a design code."""
import math,bisect
class Gas:
    def __init__(s,g):
        s.g=g; s.k=math.sqrt((g+1)/(g-1))
    def nu(s,M):
        b=math.sqrt(max(M*M-1,0)); return s.k*math.atan(b/s.k)-math.atan(b)
    def M(s,nu):
        """inverse Prandtl-Meyer by table and Newton"""
        if not hasattr(s,'T'):
            s.T=[1.0+.02*i for i in range(1500)]; s.N=[s.nu(m) for m in s.T]
        if nu<=0: return 1.0
        if nu>=s.N[-1]: return s.T[-1]
        i=bisect.bisect(s.N,nu); a,b=s.N[i-1],s.N[i]; M=s.T[i-1]+.02*(nu-a)/(b-a)
        for _ in range(3):
            if M<1.0005: break
            d=math.sqrt(M*M-1)/(M*(1+(s.g-1)/2*M*M)); M=max(1.0001,M-(s.nu(M)-nu)/d)
        return M
    def p(s,M): return (1+(s.g-1)/2*M*M)**(-s.g/(s.g-1))
    def eps(s,M):
        g=s.g; return ((2/(g+1))*(1+(g-1)/2*M*M))**((g+1)/(2*(g-1)))/M
    def Mp(s,pr): return math.sqrt(2/(s.g-1)*(pr**(-(s.g-1)/s.g)-1))
    def rv(s,M): # rho*V / (rho0 a0)
        g=s.g;t=1+(g-1)/2*M*M; return M*t**(-(g+1)/(2*(g-1)))
# point=(x,r,th,nu,M)
def mu(M): return math.asin(1/M)
def src_minus(th,M,r,dr): # d(th+nu) along C-
    b=math.sqrt(M*M-1); s=math.sin(th)
    if r<1e-9: return 0
    # use form with ds to avoid cot blow-up: dr/(r*(b-cot th)) = s*dr/(r*(b*s-cos th))
    return s*dr/(r*(b*s-math.cos(th)))
def src_plus(th,M,r,dr):  # d(th-nu) along C+
    b=math.sqrt(M*M-1); s=math.sin(th)
    if r<1e-9: return 0
    return -s*dr/(r*(b*s+math.cos(th)))
def meet(x1,r1,t1,x2,r2,t2):
    # line from 1 slope t1 , from 2 slope t2
    x=(r2-r1+t1*x1-t2*x2)/(t1-t2); return x,r1+t1*(x-x1)
def interior(G,a,b):
    """a: on C- (above), b: on C+ (below)"""
    x,r,th,nu,M=[.5*(p+q) for p,q in zip(a,b)]
    for it in range(12):
        ta=math.tan(.5*(a[2]+th)-.5*(mu(a[4])+mu(M))) ; tb=math.tan(.5*(b[2]+th)+.5*(mu(b[4])+mu(M)))
        xn,rn=meet(a[0],a[1],ta,b[0],b[1],tb)
        ram,rbm=.5*(a[1]+rn),.5*(b[1]+rn)
        qm=a[2]+a[3]+src_minus(.5*(a[2]+th),.5*(a[4]+M),ram,rn-a[1])
        # near axis lower point: theta/r limit
        if b[1]<1e-9:
            sp=-(th-0)/(1) *0 # handled below
            bb=math.sqrt(M*M-1); sp=-(.5*th)*(rn-b[1])/(max(rbm,1e-9)*(1.0+bb*math.sin(.5*th)))
        else: sp=src_plus(.5*(b[2]+th),.5*(b[4]+M),rbm,rn-b[1])
        qp=b[2]-b[3]+sp
        thn=.5*(qm+qp); nun=.5*(qm-qp); Mn=G.M(nun)
        d=abs(thn-th)+abs(xn-x); x,r,th,nu,M=xn,rn,thn,nun,Mn
        if d<1e-10:break
    return (x,r,th,nu,M)
def axis(G,a):
    x,nu,M=a[0]+a[1]*2,a[3],a[4]
    for it in range(12):
        ta=math.tan(.5*(a[2]+0)-.5*(mu(a[4])+mu(M))); xn=a[0]-a[1]/ta
        s=src_minus(.5*a[2],.5*(a[4]+M),.5*a[1],-a[1]); nun=a[2]+a[3]+s; Mn=G.M(nun)
        d=abs(xn-x);x,nu,M=xn,nun,Mn
        if d<1e-10:break
    return (x,0.0,0.0,nu,M)
def wall_arc(G,b,Rd,xt=0.0):
    """meet C+ from b with arc centre (0,1+Rd)"""
    th=b[2];M=b[4];x=b[0];r=b[1]
    for it in range(40):
        tb=math.tan(.5*(b[2]+th)+.5*(mu(b[4])+mu(M)))
        # solve for angle phi on arc where line hits
        lo,hi=0,1.2
        f=lambda ph:(1+Rd-Rd*math.cos(ph))-(b[1]+tb*(Rd*math.sin(ph)-b[0]))
        for _ in range(50):
            m=.5*(lo+hi)
            if f(m)>0:lo=m
            else:hi=m
        ph=.5*(lo+hi); x=Rd*math.sin(ph); r=1+Rd-Rd*math.cos(ph)
        nun=ph-(b[2]-b[3]+src_plus(.5*(b[2]+ph),.5*(b[4]+M),.5*(b[1]+r),r-b[1])); Mn=G.M(nun)
        d=abs(ph-th)+abs(Mn-M); th,M=ph,Mn
        if d<1e-10:break
    return (x,r,th,G.nu(M),M)
def arc_point(G,ph,Rd,prev):
    """point on arc at angle ph; C+ back to the previous C- line (list from wall to axis)"""
    x=Rd*math.sin(ph); r=1+Rd-Rd*math.cos(ph)
    nu=prev[0][3]+(ph-prev[0][2]); M=G.M(nu)
    for it in range(25):
        # find foot on prev
        foot=None
        for i in range(len(prev)-1):
            a,b=prev[i],prev[i+1]
            # intersection of C+ backward line with segment
            t=math.tan(.5*(ph+.5*(a[2]+b[2]))+.5*(mu(M)+mu(.5*(a[4]+b[4]))))
            fa=(r-a[1])-t*(x-a[0]); fb=(r-b[1])-t*(x-b[0])
            if fa*fb<=0 :
                w=fa/(fa-fb) if fa!=fb else 0
                foot=[a[k]+w*(b[k]-a[k]) for k in range(4)]; foot.append(G.M(foot[3])); break
        if foot is None: foot=list(prev[0])
        nun=ph-(foot[2]-foot[3]+src_plus(.5*(foot[2]+ph),.5*(foot[4]+M),.5*(foot[1]+r),r-foot[1]))
        Mn=G.M(nun); d=abs(Mn-M); M=.5*(M+Mn); nu=G.nu(M)
        if d<1e-9:break
    return (x,r,ph,nu,M)
def cline(G,top,prev,xmax=None):
    """new C- line from point top, using C+ from each point of prev (wall->axis), skipping those that lie outside"""
    out=[top]
    for q in prev[1:]:
        if math.hypot(q[0]-out[-1][0],q[1]-out[-1][1])<2e-3: continue
        try: pt=interior(G,out[-1],q)
        except (ValueError,ZeroDivisionError): continue
        if pt[0]<=out[-1][0]: continue
        if pt[1]<0.02: break
        out.append(pt)
        if xmax and pt[0]>xmax: return out
    if xmax: return out
    out.append(axis(G,out[-1])); return out
def kernel(G,Rd,Ru=1.5,n=40,dphi=.35,thmax=None,MD=None):
    """returns list of C- lines from the throat arc; stop at thmax or when axis M reaches MD"""
    g=G.g; Rc=Ru; al=math.sqrt(2/((g+1)*Rc))
    line=[]
    x0=0.10 # start line shifted downstream so that all M>1
    for i in range(n+1):
        r=1-i/n
        xs=-(g+1)*al*(r*r)/8; x=xs+(g+1)*al/8   # v=0 line, throat at x=0
        u=max((g+1)*al*al*r*r/8,0.012); a=1+u   # velocity over a*
        Mst=min(a,math.sqrt((g+1)/(g-1))*.99); M=math.sqrt(2*Mst**2/((g+1)-(g-1)*Mst**2))
        th=0.0
        line.append((x,r,th,G.nu(M),M))
    lines=[]
    # build first C- from throat wall point
    top=line[0]; cur=cline(G,top,line); lines.append(cur)
    ph=0; step=math.radians(dphi)
    while True:
        ph+=step
        if thmax and ph>thmax+1e-9: break
        top=arc_point(G,ph,Rd,cur); new=cline(G,top,cur)
        if MD and new[-1][4]>=MD:
            # interpolate last angle
            w=(MD-cur[-1][4])/(new[-1][4]-cur[-1][4]); ph=ph-step+w*step
            top=arc_point(G,ph,Rd,cur); new=cline(G,top,cur); lines.append(new); break
        lines.append(new); cur=new
        if ph>math.radians(60): break
    return lines
def flux_seg(G,a,b):
    """mass crossing the segment a->b (2 pi r rho V sin(angle))"""
    dx,dr=b[0]-a[0],b[1]-a[1]
    r=.5*(a[1]+b[1]); th=.5*(a[2]+b[2]); q=.5*(G.rv(a[4])+G.rv(b[4]))
    return 2*math.pi*r*q*abs(math.cos(th)*dr-math.sin(th)*dx)
def ideal(G,MD,Rd=.5,n=40,dphi=.35,nd=60,xmax=1e9):
    """ideal contour by building the turning region with C+ data from the last kernel line.
    returns wall list and field lines (C- lines) for restarting"""
    K=kernel(G,Rd,n=n,dphi=dphi,MD=MD); last=K[-1]  # wall->axis
    D=last[-1]; Me=D[4]; m=mu(Me)
    # total mass
    mtot=sum(flux_seg(G,last[i],last[i+1]) for i in range(len(last)-1))
    # C- lines are marched upward? use C+ lines from each point of 'last', starting from D
    # exit C+ (uniform) from D
    L=math.sqrt(G.eps(Me))/math.tan(m)*1.08
    N=nd
    prev=[(D[0]+j*L/N,j*L/N*math.tan(m),0.0,G.nu(Me),Me) for j in range(N+1)]
    wall=[]; cols=[prev]
    def wpt(col):
        acc=0; 
        for i in range(len(col)-1):
            f=flux_seg(G,col[i],col[i+1])
            if acc+f>=need: 
                w=(need-acc)/f; return tuple(col[i][k]+w*(col[i+1][k]-col[i][k]) for k in range(5)),i
            acc+=f
        return None,len(col)-1
    need=mtot; w,_=wpt(prev); wall+= [w] if w else []
    below=mtot
    acc=0
    # go up along last from axis to wall
    for i in range(len(last)-2,0,-1):
        acc=sum(flux_seg(G,last[k],last[k+1]) for k in range(i,len(last)-1)); need=mtot-acc
        col=[last[i]]
        for q in prev[1:]:
            # q is above-right on previous C+; new point is where C- from q?? C- through q goes down-right; we need upstream point
            pt=upstream(G,col[-1],q)
            if pt is None: break
            col.append(pt)
        w,j=wpt(col)
        if w: wall.append(w)
        prev=col; cols.append(col)
    wall.append(last[0]); wall.reverse()
    return K,last,wall,cols,mtot
def upstream(G,b,q):
    """point P with b->P along C+ and P->q along C- (P upstream of q)"""
    x,r,th,nu,M=[.5*(p+s) for p,s in zip(b,q)]
    for it in range(12):
        tb=math.tan(.5*(b[2]+th)+.5*(mu(b[4])+mu(M))); tq=math.tan(.5*(q[2]+th)-.5*(mu(q[4])+mu(M)))
        xn,rn=meet(b[0],b[1],tb,q[0],q[1],tq)
        if rn<=b[1]: return None
        qp=b[2]-b[3]+src_plus(.5*(b[2]+th),.5*(b[4]+M),max(.5*(b[1]+rn),1e-6),rn-b[1])
        qm=q[2]+q[3]-src_minus(.5*(q[2]+th),.5*(q[4]+M),.5*(q[1]+rn),q[1]-rn)
        thn=.5*(qm+qp);nun=.5*(qm-qp)
        if nun<=0: return None
        Mn=G.M(nun); d=abs(thn-th)+abs(xn-x); x,r,th,nu,M=xn,rn,thn,nun,Mn
        if d<1e-10:break
    return (x,r,th,nu,M)
def cut(wall,X):
    for i in range(len(wall)-1):
        if wall[i][0]<=X<=wall[i+1][0]:
            w=(X-wall[i][0])/(wall[i+1][0]-wall[i][0]); return tuple(wall[i][k]+w*(wall[i+1][k]-wall[i][k]) for k in range(5)),i
    return wall[-1],len(wall)-2
def march_wall(G,wall_pts,K):
    """direct problem: given wall (list from arc end), march C- lines from it; returns last line"""
    cur=K[-1]
    for w in wall_pts:
        cur=cline(G,(w[0],w[1],w[2],w[3],w[4]),cur)
        yield cur
def resample(line,h0=.06,grow=1.05):
    """refine a characteristic near the wall"""
    S=[0]
    for a,b in zip(line[:-1],line[1:]): S.append(S[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    out=[line[0]]; s=h0; h=h0; i=0
    while s<S[-1]:
        while S[i+1]<s: i+=1
        f=(s-S[i])/(S[i+1]-S[i]); out.append(tuple(line[i][k]+f*(line[i+1][k]-line[i][k]) for k in range(5)))
        h=min(h*grow,1.0); s+=h
    out.append(line[-1]); return out
def extend(G,line,alpha=None,dpds=0.0,nf=24,ds=.12,thend=0.0,Lmax=30,pfun=None):
    """prescribed-pressure extension from the inflection. line: C- from the inflection point."""
    I=line[0]; nb,tb=I[3],I[2]
    cur=resample(line)
    for j in range(1,nf+1):
        d=alpha*j/nf; nu=nb+d; top=(I[0],I[1],tb+d,nu,G.M(nu)); cur=cline(G,top,cur,I[0]+Lmax)
    Me=G.M(nb+alpha); pe=G.p(Me); wall=[cur[0]]; s=0
    while wall[-1][2]>thend and wall[-1][0]-I[0]<Lmax:
        q=cur[1]; w0=wall[-1]; k=1
        # choose foot so that the step is close to ds
        while k<len(cur)-2 and (cur[k][0]-w0[0])<ds*.5: k+=1
        q=cur[k]; th=w0[2]; s2=s
        for it in range(25):
            pw=pfun(s2) if pfun else pe*(1+dpds*s2)
            Mw=G.Mp(pw); nw=G.nu(Mw)
            t1=math.tan(.5*(w0[2]+th)); t2=math.tan(.5*(q[2]+th)+.5*(mu(q[4])+mu(Mw)))
            x,r=meet(w0[0],w0[1],t1,q[0],q[1],t2)
            thn=nw+q[2]-q[3]+src_plus(.5*(q[2]+th),.5*(q[4]+Mw),.5*(q[1]+r),r-q[1])
            s2=s+math.hypot(x-w0[0],r-w0[1])
            if abs(thn-th)<1e-10:break
            th=thn
        if x<=w0[0]: break
        s=s2; top=(x,r,th,nw,Mw); wall.append(top)
        cur=resample(cline(G,top,cur[k-1:] if k>1 else cur,I[0]+Lmax))
        if len(cur)<4: break
    return Me,wall
def cfvac(G,wall,Kwall,mtot):
    """vacuum thrust coefficient from throat momentum (1-D) + wall pressure"""
    g=G.g; ps=G.p(1.0); c0=ps*(1+g); F=c0; p=c0
    pts=Kwall+wall
    for a,b in zip(pts[:-1],pts[1:]):
        F+=.5*(G.p(a[4])+G.p(b[4]))*(b[1]**2-a[1]**2)
    return F

def cminus_from_field(G,cols,w):
    """C- line that ends at wall point w, taken from the solved turning region; continued to the axis in the uniform core"""
    nj=max(len(c) for c in cols)
    def wallx(j):
        # last column in which index j exists and lies below the wall streamline: use distance test to w along the line
        L=[c[j] for c in cols if len(c)>j]; return L
    best=None
    ang=w[2]-mu(w[4]); nx,nr=-math.sin(ang),math.cos(ang)   # normal to the C- direction at w, pointing up-right
    def dist(L):
        if len(L)<3: return None
        q=min(L,key=lambda q:(q[0]-w[0])**2+(q[1]-w[1])**2)
        if math.hypot(q[0]-w[0],q[1]-w[1])>1.0: return None
        return (q[0]-w[0])*nx+(q[1]-w[1])*nr
    p=None
    for j in range(1,nj):
        d=dist(wallx(j))
        if d is None: continue
        if p and p[1]<0<=d:
            f=-p[1]/(d-p[1]); A,B=wallx(j-1),wallx(j); n=min(len(A),len(B))
            line=[tuple(A[c][k]+f*(B[c][k]-A[c][k]) for k in range(5)) for c in range(n)]
            line=[q for q in line if q[1]<w[1]-1e-2 and q[0]>w[0]+1e-2][::-1]
            q=line[-1]; m=mu(q[4]); N=10
            tail=[(q[0]+(q[1]-r)/math.tan(m),r,0.0,q[3],q[4]) for r in [q[1]*(1-t/N) for t in range(1,N+1)]]
            tail[-1]=(tail[-1][0],0.0,0.0,q[3],q[4])
            return [w]+line+tail
        p=(j,d)
    raise RuntimeError('no C- found')
