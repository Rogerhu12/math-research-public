"""Eight unequal, quadrature-balanced packets on a separate thick sphere at one fixed 48-phase metric."""
from pathlib import Path
import argparse,hashlib,json,types
import numpy as np
from scipy.interpolate import BSpline
HERE=Path(__file__).resolve().parent
# Treat these published binary64 coefficients as mathematical dyadic rationals.
ENV=np.array([.027022,.047825,.118370,.177575,.258455,.157497,.140732])
AMPLITUDE=673/1000
HULL_X=.425;HULL_Y=.699
def build():
    src=HERE/'3f95_strong_packet_physical_seed.py';text=src.read_text()
    if hashlib.sha256(text.encode()).hexdigest()!='391960258c8ba130031f325af3ae610e7a11c4ce49cc977decbbc0cd0929a070':raise ValueError('six-jet source')
    start=text.index('def _pulse(s):');end=text.index('def _taper(x):')
    text=text[:start]+'''def _pulse(s):
    rise=119/250;soft=3/200
    v=np.clip(np.minimum(s,1-s)/rise,0,1);z=v/soft;q=(1-v)/soft
    value=np.where(v<soft,soft*z**3*(1-.5*z),np.where(v>1-soft,1-soft-soft*q**3*(1-.5*q),v-soft/2))/(1-soft)
    speed=np.where(v<soft,z*z*(3-2*z),np.where(v>1-soft,q*q*(3-2*q),1))/(rise*(1-soft))
    return value,speed*np.where(s<.5,1.,-1.)

'''+text[end:]
    for a,b,n in [
        ('WIDTH=.010','WIDTH=.0097',1),('THETA=.0415','THETA=.0406',1),('FLAT=.108','FLAT=.111',1),('END=.374','END=.420',1),
        ('0.,.47*.04,.47*(1-.04),.47,1-.47,1-.47*(1-.04),1-.47*.04,1.','0.,.476*.015,.476*(1-.015),.476,1-.476,1-.476*(1-.015),1-.476*.015,1.',1),
        ('for j in range(3)','for j in range(4)',2),('THETA*np.cos(t+2*np.pi*np.arange(3)/3)[:,None]','THETA*cosines(t)[:,None]',1),
        ('np.tile(weights,3)/3;qw=np.tile(q,3)*w','np.tile(weights,4)/4;qw=np.tile(q,4)*w',1),
        ('np.abs(y)/WIDTH,3','np.abs(y)/WIDTH,4',1),('np.floor(loc).astype(int),2','np.floor(loc).astype(int),3',1),
        ('THETA*np.cos(t+2*np.pi*num/3)','THETA*cosines(t)[num]',1),
        ('ys>-3*WIDTH','ys>-4*WIDTH',1),('ys<3*WIDTH','ys<4*WIDTH',1),('gamma[:,0]=-3*WIDTH','gamma[:,0]=-4*WIDTH',1),
        ('[.0048,.005,.0052]','[.00465,.00485,.00505]',1)]:
        if text.count(a)!=n:raise ValueError(('source binding',a,text.count(a)))
        text=text.replace(a,b)
    m=types.ModuleType('unequal_packet')
    m.cosines=lambda t:np.array([np.cos(t),np.sin(t),-AMPLITUDE*np.sin(t),-AMPLITUDE*np.cos(t)])
    exec(compile(text,str(src),'exec'),m.__dict__)
    bare=m._taper;knot=np.r_[np.zeros(8),np.arange(1,8)/8,np.ones(8)]
    spl=BSpline(knot,np.r_[np.zeros(4),ENV,np.zeros(4)],7)
    def taper(x):
        v=bare(x);s=(abs(x)-m.FLAT)/m.LENGTH;ok=(s>0)&(s<1)
        for j in range(4):v[j,ok]+=spl(s[ok],j)/m.LENGTH**j*(np.sign(x[ok]) if j%2 else 1)
        return v
    m._taper=taper;return m

def observe(xn,yn,tn):
    s=build();xs=np.unique(np.r_[s.FLAT+s.LENGTH*np.linspace(0,1,xn),s.FLAT+s.LENGTH*np.r_[.04,.46,.54,.96,np.arange(9)/8],0.])
    ys=np.unique(np.r_[np.linspace(0,4*s.WIDTH,yn),abs(s.Y_KNOTS),s.H_CENTER])
    g=s.frozen_metric(xs,ys,12);e,f,k=np.moveaxis(g,-1,0);q=f/e;d=k-f*q
    ph=np.unique(np.r_[s.FROZEN_PHASES,np.pi*(np.arange(tn)+.143)/tn,np.pi]);peak=K=0.;hot=[]
    for t,j in zip(ph,s.iter_phases(xs,ys,ph,12)):
        P,V,U,A,B,C=j;dot=lambda a,b:np.sum(a*b,axis=-1)
        v,vu,u=np.moveaxis(s.first_form(j),-1,0);er=v-e;fr=vu-f;gr=u-k
        a=er/e;b=(fr-q*er)/np.sqrt(e*d);c=(gr-2*q*fr+q*q*er)/d
        defect=(abs(a+c)+np.hypot(a-c,2*b))/2
        nv=np.cross(V,U);nl=np.linalg.norm(nv,axis=-1);nv/=nl[...,None]
        h,l,m=[dot(jet,nv) for jet in (A,B,C)]
        H=(h*u-2*l*vu+m*v)/(2*nl**2);z=abs(H)+np.sqrt(np.maximum(0,H**2-(h*m-l*l)/nl**2))
        K=max(K,float(z.max()));ix,iy=np.unravel_index(defect.argmax(),defect.shape)
        if defect[ix,iy]>peak:peak=float(defect[ix,iy]);hot=[float(xs[ix]),float(ys[iy]),float(t)]
    return dict(seed=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),profile='[1,-i,+i*.673,-.673]',grid=[len(xs),len(ys),len(ph)],peak=peak,K=K,hot=hot)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fixture',action='store_true');p.add_argument('--x',type=int,default=91);p.add_argument('--y',type=int,default=131);p.add_argument('--time',type=int,default=57);o=p.parse_args()
    print(json.dumps(build().fixture() if o.fixture else observe(o.x,o.y,o.time)),flush=True)
