"""Use a moment-balanced physical curvature tail and a single exactly orthogonal moving frame.
Only the previously measured seed, hard width and material chart are retained.
"""
from pathlib import Path
import json
import numpy as np
import scalar_graph as G
import world as W
from scipy.interpolate import make_interp_spline

A=.00008
def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def length(a):
    x=G.dots(a,a);f=np.sqrt(x.a[0])
    return W.chain(x,f,.5/f,-.25/f**3)
class Component:
    def __init__(self,k,parent):self.k=k;self.parent=parent
    def jets(self,u):return self.parent.frame(u)[self.k]
    def __call__(self,t,nu=0):
        u=W.Jet(t,1.,0)
        return np.stack([v.a[[0,1,3][nu]] for v in self.jets(u)],axis=-1)
class Frame:
    def __init__(self,m,side):
        self.m=m;self.side=side;self.arg=None
        self.C1=m['C'].derivative();self.C2=self.C1.derivative()
    def frame(self,u):
        if self.arg is u:return self.data
        m=self.m
        C=oldget(m['C'],u);Cu=oldget(self.C1,u);Cuu=oldget(self.C2,u)
        S=[-m['om']*C[1],m['om']*C[0],m['v']+u*0]
        Su=[-m['om']*Cu[1],m['om']*Cu[0],u*0]
        K=cross(S,Cu);tmp=cross(Su,Cu);Kp=[a+b for a,b in zip(tmp,cross(S,Cuu))]
        den=length(K);sg=-self.side
        N=[sg*k/den for k in K];dk=G.dots(K,Kp)/(den*den)
        Np=[sg*(kp-k*dk)/den for kp,k in zip(Kp,K)]
        gamma=[c-m['R']*n for c,n in zip(C,N)]
        gu=[c-m['R']*dn for c,dn in zip(Cu,Np)]
        gl=length(gu);T=[g/gl for g in gu]
        B=[sg*v for v in cross(T,N)]
        self.arg=u;self.data={'G':gamma,'T':T,'N':N,'B':B}
        return self.data
oldget=G.get
def get(f,u):
    return f.jets(u) if isinstance(f,Component) else oldget(f,u)
G.get=get
def zeros_like(shape):
    return W.Jet(*(np.zeros(shape) for _ in range(6)))
def subset(u,ix):
    return W.Jet(*(a[ix] if np.ndim(a) else a for a in u.a))
def scatter(j,ix,shape,default=0.):
    out=[]
    for a in j.a:
        y=np.full(shape,default,dtype=float); y[ix]=a;out.append(y)
    return W.Jet(*out)
oldheight=G.height;oldproj=G.proj;oldbuild=G.build
def height(m,u,v):
    ix=abs(v.a[0])<2.051*A
    if np.all(ix):return oldheight(m,u,v)
    if not np.any(ix):return zeros_like(ix.shape)
    y=oldheight(m,subset(u,ix),subset(v,ix));return scatter(y,ix,ix.shape)
def project(m,u,s):
    ix=np.abs(s.a[0])<=W.scale*.002001
    if np.all(ix):return oldproj(m,u,s)
    if not ix.any():return u,zeros_like(ix.shape)
    x,y=oldproj(m,subset(u,ix),subset(s,ix))
    dx=x-subset(u,ix)
    return u+scatter(dx,ix,ix.shape),scatter(y,ix,ix.shape)
G.proj=project;G.height=height
def build(z,v,n):
    G.height=lambda m,u,w:zeros_like(u.a[0].shape)
    try:m=oldbuild(z,v,n)
    finally:G.height=height
    side=z['side'];frame=Frame(m,side)
    for k in ('G','T','N','B'):m[k]=Component(k,frame)
    nu=1024 if n<=4096 else 1536
    u=np.arange(nu)*G.TAU/nu;U=W.Jet(u,1,0);r=frame.frame(U)
    c=oldget(m['C'],U);cu=[j.a[1] for j in c];C=[j.a[0] for j in c]
    tv=[j.a[0] for j in r['T']];bv=[j.a[0] for j in r['B']]
    S=[-W.scale*m['om']*C[1],W.scale*m['om']*C[0],W.scale*m['v']+u*0]
    au=G.dots(S,tv)/G.dots(cu,tv);b=G.dots([s-au*a for s,a in zip(S,cu)],bv)/m['R']
    assert b.min()>0
    def filtered(y):
        f=np.fft.fft(y);k=np.fft.fftfreq(len(y),1/len(y))
        # At the solved analytic double root this only suppresses angular roundoff amplification.
        f[abs(k)>min(160,nu//4)]=0
        return G.curve(np.fft.ifft(f).real)
    m['b']=filtered(b);m['alpha']=filtered(au/b);m['nu']=.12/max(1.,np.max(abs(m['alpha'](u,nu=1))))
    h=height(m,U,W.Jet(0*u,0,1)).a[5];m['hww']=filtered(h)
    m['check'].update(hww_max=float(abs(h).max()),b_min=float(b.min()),b_max=float(b.max()),hww_filtered_node_error=float(abs(m['hww'](u)-h).max()))
    return m
G.build=build

def smooth_powers(x):
    v=np.clip(x,0.,1.);tail=np.maximum(0.,x-1.)
    S=v**3*(10+v*(-15+6*v))
    I=v**4*(2.5+v*(-3+v))+tail
    II=v**5*(.5+v*(-.5+v/7))+tail*(.5+.5*tail)
    return S,I,II
oldramp=G.ramp
def ramp(v,a,width):
    # Starting moments from the true common positive inner cutoff. At x=2 the outer factor is still one.
    oldramp(W.Jet(np.array([2*a]),0.,1.),a,2.)
    vs,ds,J2,D2=G.RAMP[float(a)];p=v.a[0];r=abs(p);z=np.minimum(r/a,2.)
    val=vs(z)*a*a;slope=ds(z)*a;dd=W.cutoff(r/a-1)[0]
    Wlen=width-2*a;eta=.055;b=1/np.sqrt(2)-eta*.5;b2=1-eta-b
    m0=a*D2;m1=2*a*m0-J2*a*a
    af,bf=np.linalg.solve([[b,b2],[b*(b+eta)/2,b2*(b+1)/2]],[-m0,(2*a*m0-m1)/Wlen])
    x=np.clip((r-2*a)/Wlen,0,1)
    y0=smooth_powers(x/eta);y1=smooth_powers((x-b)/eta);y2=smooth_powers((x-(1-eta))/eta)
    base=J2*a*a+Wlen*x*m0
    for k,(van,fac) in enumerate([(dd,1/Wlen),(slope,eta),(val,Wlen*eta*eta)]):
        outer=(af*(y0[k]-y1[k])+bf*(y1[k]-y2[k]))*fac
        if k==1:outer+=m0
        if k==2:outer+=base
        van[:]=np.where(r>=2*a,outer,van)
        van[r>=width]=0.
    return W.chain(v,val,np.sign(p)*slope,dd)
G.ramp=ramp

def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    z=next(x for x in json.loads((root/'actual-geometry-and-movement.json').read_text())['held'] if x['index']==2)
    with np.load(root/'actual-full-return-2.npz') as dat:
        ids=np.array([0,3,7,10,13,17,20]);ids=20-ids if z['take_last_as_initial'] else ids
        vv=dat['v'][ids];bases=[dict(u=dat['u'],C=dat['C'][i],N=dat['N'][i]) for i in ids]
    allres=[]
    # All trials have exactly the same physical hard half width and the exact same seven screw pitches.
    for width in (.22,.42,.62):
        item=G.one(z,bases,vv,3072,88,A,width);allres.append(item)
        (out/'all-balanced-physical-graphs.json').write_text(json.dumps(dict(z=z,results=allres),indent=1))
    win=min(allres,key=lambda s:max(max(s['actual_K_mapped']),max(s['actual_K_geometric'])))
    for order,n in [(176,4096),(256,6144)]:
        allres.append(G.one(z,bases,vv,n,order,A,win['outer'],out if order==256 else None))
        (out/'all-balanced-physical-graphs.json').write_text(json.dumps(dict(z=z,results=allres),indent=1))
if __name__=='__main__':main()
