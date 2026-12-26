# Optical and picture sums. python3 metal_optics.py > metal_optics.txt
import math, os, re, numpy as np
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'inputs')
def nk(n):
    r=[]
    for l in open(os.path.join(S,n+'.yml')):
        m=re.match(r'^\s+([\d.eE+-]+)\s+([\d.eE+-]+)\s+([\d.eE+-]+)\s*$',l)
        if m: r.append([float(x) for x in m.groups()])
    return np.array(r)
def g(x,a,m,s1,s2): return a*np.exp(-.5*((x-m)/np.where(x<m,s1,s2))**2)
L=np.arange(380.,781.,2.)
X=g(L,1.056,599.8,37.9,31.0)+g(L,.362,442.0,16.0,26.7)+g(L,-.065,501.1,20.4,26.2)
Y=g(L,.821,568.8,46.9,40.5)+g(L,.286,530.9,16.3,31.1)
Z=g(L,1.217,437.0,11.8,36.0)+g(L,.681,459.0,26.0,13.8)
def planck(T,l): l=l*1e-9; return 2*6.62607015e-34*299792458**2/l**5/(np.exp(6.62607015e-34*299792458/(l*1.380649e-23*T))-1)
D=planck(6504,L)   # daylight stood in by a 6504 K black body
def rgb(R):
    k=(Y*D).sum(); xyz=np.array([(R*c*D).sum()/k for c in (X,Y,Z)]); w=np.array([(c*D).sum()/k for c in (X,Y,Z)])
    M=np.array([[3.2406,-1.5372,-.4986],[-.9689,1.8758,.0415],[.0557,-.2040,1.0570]])
    lin=M@(xyz*np.array([.9505,1.,1.089])/w); return lin
def enc(v): v=np.clip(v,0,1); return [int(round(255*(12.92*c if c<=.0031308 else 1.055*c**(1/2.4)-.055))) for c in v]
def interp(a): return np.interp(L/1000,a[:,0],a[:,1])+1j*np.interp(L/1000,a[:,0],a[:,2])
M={k:interp(nk(f)) for k,f in (('Cu','refcu'),('Ni','refni'),('Fe','reffe'),('Cr','refcr'),('Ti','refti'),('Cu2O','refcuo'),('TiO2','reftio2'),('Fe2O3','reffe2o3'))}
print('[optics 1] normal-incidence reflectance, linear sRGB and 8-bit (daylight stood in by 6504 K black body)')
for k in ('Cu','Ni','Fe','Cr','Ti'):
    R=abs((1-M[k])/(1+M[k]))**2; v=rgb(R); print(k,'n,k at 550 nm',np.round(M[k][85],2),'F0 linear',np.round(v,3),'sRGB',enc(v))
def film(nf,ns,d):
    b=2*math.pi*nf*d/L; r1=(1-nf)/(1+nf); r2=(nf-ns)/(nf+ns); e=np.exp(2j*b); r=(r1+r2*e)/(1+r1*r2*e); return abs(r)**2
print('[optics 2] oxide film colour at normal incidence, 8-bit sRGB against thickness in nm; bulk constants for a thin thermal film are a guess')
for f,s in (('Cu2O','Cu'),('Fe2O3','Fe'),('TiO2','Ti')):
    print(f,'on',s,' '.join(f"{d}:{enc(rgb(film(M[f],M[s],d)))}" for d in (0,10,20,30,40,50,60,80,100,120,150)))
print('[optics 3] thermal luminance, cd/m2, emissivity 1')
for T in (900,1100,1300,1500,1800,2320,2600,3000,3500): print(T,'K',f"{683*(planck(T,np.arange(380.,781.,2.))*1e-9*Y*2).sum():.3g}")
print('sunlit white paper at 100 klx, 80 %:',round(1e5*.8/math.pi))
print('[optics 4] liquid alumina, Kuzmin fit as printed in the 2025 paper')
def kal(l,T): return 10**(-2.19+.089*l**.95-.00056*(3200-T)*l**-.45)
def nal(l,T): return 1.747+.0066*l-.0068*l*l+.00003*T
for T in (2400,2800,3200):
    for l in (.55,1.0,3.0):
        a=4*math.pi*kal(l,T)/(l*1e-6); print('T',T,'lam',l,'n',round(nal(l,T),3),'k',f'{kal(l,T):.2e}','abs coef /m',f'{a:.2e}','; thickness for 1-exp(-ax)=0.5:',round(math.log(2)/a*1e6,1),'um')
print('[optics 5] facet count for a circle of diameter D so the sagitta is under half a pixel')
for D,mm in ((1800,1.0),(300,.2),(12,.05)):
    e=mm/2; n=math.pi/math.acos(1-e/(D/2)); print('D',D,'mm, pixel',mm,'mm ->',math.ceil(n),'segments')
print('triangles at one per 4 pixels: 1440p',2560*1440//4,'phone 1170x2532 at .66 scale',int(1170*2532*.66**2//4))
print('[optics 6] exposure: EV range from sunlit paper 25,000 cd/m2 to each luminance, stops')
for n,v in (('carbon at 2000 K e .85',.85*683*(planck(2000,L)*1e-9*Y*2).sum()),('nickel skirt 1300 K e .8',.8*683*(planck(1300,L)*1e-9*Y*2).sum()),('nickel skirt 1100 K e .8',.8*683*(planck(1100,L)*1e-9*Y*2).sum())): print(n,f'{v:.3g} cd/m2',round(math.log2(v/25465),1),'stops')
