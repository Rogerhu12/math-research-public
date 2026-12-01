"""Directed whole-strip metric of a finite periodic Fourier/quintic position."""
import argparse,hashlib,importlib.util,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
N=load('3f95_strong_waist_rolled_outer_native_gram')
T=N.M.T;S=N.M.S;I=N.I;rat=N.M.rat

def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def pack(z):
    # Coefficients for real constant, cosines and sines at the original angle.
    return I(np.concatenate((z[...,0:1,:].real,2*z[...,1:,:].real,-2*z[...,1:,:].imag),axis=-2))

def hermite(a,b,l,r):
    h=rat(b-a);p,q,w=l[0],h*l[1],h.square()*l[2]/2
    e=(r[0]-l[0])-q-w;d=h*r[1]-q-2*w;c=h.square()*r[2]-2*w
    return [p,q,w,10*e-4*d+c/2,-15*e+7*d-c,6*e-3*d+c/2]

class Nodes:
    def __init__(self,n,k):
        self.banks=[]
        for bank in N.exact_nodes(n,np.arange(1,k+1))[-1]:
            lo,hi=bank.l,bank.h
            mid=(lo+hi)/2
            radius=np.nextafter(np.maximum(mid-lo,hi-mid),np.inf)
            self.banks.append((mid,radius.max(axis=1),np.maximum(abs(lo),abs(hi)).max(axis=1)))

    def eval(self,x,j):
        lo,hi=x.l,x.h
        cm=(lo+hi)/2;cr=np.nextafter(np.maximum(cm-lo,hi-cm),np.inf)
        t,rt,mt=self.banks[j]
        # Absolute dot-product errors, inflated also for the positive budget sums.
        m=len(cm);eta=8*m*2.**-52
        ma=np.maximum(abs(lo),abs(hi))
        loss=(cr.T@mt+abs(cm).T@rt+eta*(ma.T@mt)+1e-300)*(1+eta)
        mid=cm.T@t
        return I(np.nextafter(mid-loss[:,None],-np.inf),np.nextafter(mid+loss[:,None],np.inf))

def dot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]

def product(a,b):
    r=[I(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]=r[i+j]+dot(x,y)
    return r

def at(poly,t):
    v=poly[-1]
    for c in reversed(poly[:-1]):v=c+t*v
    return v

def target(root,lo,hi):
    _,raw=T.radial_root([(lo,hi)],'outer',root,False)
    r,rv,rw,z,zv,zw,b,bv,bw,c,cv,cw=raw
    half=rat(S.eps**2/2)
    e=rv.square()+zv.square()+half*(10*bv.square()+cv.square())
    g=r.square()+half*(64*b.square()+9*c.square())
    ep=2*(rv*rw+zv*zw+half*(10*bv*bw+cv*cw))
    gp=2*(r*rv+half*(64*b*bv+9*c*cv))
    return tuple(a[0,0] for a in (e,g,ep,gp))

def main(o):
    with np.load(o.front,allow_pickle=False) as f:
        if str(f['target'])!='R395-original-angular-mean-and-original-inner-marks' or str(f['angular_registration'])!='constant speed material u':raise ValueError('target/angle')
        v=list(map(Q,f['v'].tolist()));data=f['coef'].copy()
    K=data.shape[2]-1
    if o.angles<2 or o.angles%2 or o.split<1 or not 0<=o.first<min(o.last,len(v)-1) or v[0]<S.d or v[-1]>1:
        raise ValueError('even angular bank, positive subdivision and supported late radial branch required')
    assert len(v)==len(data) and all(x<y for x,y in zip(v,v[1:])) and np.all(np.isfinite(data))
    if digest(o.front)!=o.expected:raise ValueError('wrong actual position')
    root=S.F.Bound();sub={q for a,b,*_ in root.pieces for q in (a,b)}
    bank=Nodes(o.angles,K);norm=1-(N.M.E.PI*(2*K)/o.angles).square()/2
    if norm.l<=.5:raise ValueError('angular norming')
    pending=[];maximum=largest=0.;paid=mass=Q();tests=0
    for i,(a,b) in enumerate(zip(v,v[1:])):
        if i<o.first or i>=o.last:continue
        pc=hermite(a,b,pack(data[i]),pack(data[i+1]));h=rat(b-a)
        V=[bank.eval((k+1)*pc[k+1]/h,0) for k in range(5)]
        U=[bank.eval(c,1) for c in pc]
        E,F,G=product(V,V),product(V,U),product(U,U)
        Ep=[(k+1)*z/h for k,z in enumerate(E[1:])]
        Gp=[(k+1)*z/h for k,z in enumerate(G[1:])]
        cuts=sorted({a,b}|{t for t in sub if a<t<b}|{a+(b-a)*j/o.split for j in range(1,o.split)})
        for l,r in zip(cuts,cuts[1:]):
            mid=(l+r)/2
            t=rat((mid-a)/(b-a));x=S.box((l-a)/(b-a),(r-a)/(b-a));dv=S.box(l-mid,r-mid)
            e0,g0,_,_=target(root,mid,mid);e,g,ep,gp=target(root,l,r)
            ee=(at(E,t)-e0+dv*(at(Ep,x)-ep))/e
            gg=(at(G,t)-g0+dv*(at(Gp,x)-gp))/g
            ff=at(F,x)/(e*g).sqrt()
            z=((ee+gg).square().sqrt()+((ee-gg).square()+4*ff.square()).sqrt())/(2*norm)
            upper=float(z.h.max())
            if not np.isfinite(upper):raise ArithmeticError('nonfinite error')
            tests+=1;mass+=r-l;largest=max(largest,upper)
            if upper<=o.goal:maximum=max(maximum,upper);paid+=r-l
            else:pending.append([i,str(l),str(r),upper])
    data=dict(archive=digest(o.front),source=digest(__file__),degree=K,angles=o.angles,split=o.split,
        first=o.first,last=min(o.last,len(v)-1),v=[str(v[0]),str(v[-1])],goal=o.goal,total=str(mass),paid=str(paid),
        tests=tests,max_paid=maximum,upper=largest,pending=pending)
    o.out.write_text(json.dumps(data)+'\n');print(json.dumps({**data,'pending':len(pending)}),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('front',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--angles',type=int,default=1536)
    p.add_argument('--split',type=int,default=16);p.add_argument('--goal',type=float,default=1e-6)
    p.add_argument('--first',type=int,default=0);p.add_argument('--last',type=int,default=2**20)
    main(p.parse_args())

