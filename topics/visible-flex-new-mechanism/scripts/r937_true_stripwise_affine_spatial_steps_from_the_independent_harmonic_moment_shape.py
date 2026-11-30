"""Physical stripwise affine displacements of the actual R937 42-step surface, with exact point replay."""
from collections import OrderedDict
from fractions import Fraction as Q
from types import SimpleNamespace
import numpy as np
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import LEFT,RIGHT
from r894_certified_mass_energy_on_registered_tangent_boxes import interval

# Each field is an ambient translation or linear map supported between two material radii.
FRACTIONS=(('0.00035','.13'),('.003','.28'),('.018','.51'),('.055','.82'),
           ('.18','.97'),('.39','.997'),('.015','.986'))
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def weights(z,w):
    # Compact window, including three vanishing derivatives on its endpoints.
    b=4*z*(1-z);d=4*(1-2*z);dd=-8
    return b**4,4*b**3*d/w,(12*b*b*d*d+4*b**3*dd)/(w*w)


def four(Z,origin):
    X=Z.copy();X[:,0]-=origin
    b=np.zeros((*X.shape[:2],1));b[:,0]=1.
    return np.concatenate((b,X),axis=2)


def multiply(Y,z,d,dd):
    out=Y*z[:,None,None]
    out[:,1]+=d[:,None]*Y[:,0]
    out[:,3]+=2*d[:,None]*Y[:,1]+dd[:,None]*Y[:,0]
    out[:,4]+=d[:,None]*Y[:,2]
    return out


class Dictionary:
    def __init__(self,raw):
        self.raw=raw
        self.intervals=[(LEFT+(RIGHT-LEFT)*Q(a),LEFT+(RIGHT-LEFT)*Q(b)) for a,b in FRACTIONS]
        p=np.arange(24)*2*np.pi/24;self.pivots=[]
        for a,b in self.intervals:
            t=np.full(len(p),float((a+b)/2));self.pivots.append(raw.field(t,p)[:,0].mean(axis=0))
        self.size=4*len(self.pivots);self.cache=OrderedDict()

    def eval(self,t,p):
        key=t.shape,np.ascontiguousarray(t).tobytes(),np.ascontiguousarray(p).tobytes()
        if key in self.cache:
            self.cache.move_to_end(key);return self.cache[key]
        base=self.raw.field(t,p);out=[]
        for (a,b),origin in zip(self.intervals,self.pivots,strict=True):
            l,r=float(a),float(b);active=(t>l)&(t<r);u=np.clip((t-l)/(r-l),0.,1.)
            win=[x*active for x in weights(u,r-l)]
            out.append(multiply(four(base,origin),*win))
        pieces=base,np.concatenate(out,axis=2)
        if len(t)<=256:
            self.cache[key]=pieces
            if len(self.cache)>120:self.cache.popitem(last=False)
        return pieces


class Exact:
    def __init__(self,s):
        self.base=s.exact;self.g=s.g
        self.q=[[Q.from_float(float(z)) for z in row] for row in s.q]
        self.origin=[[Q.from_float(float(z)) for z in row] for row in s.g.pivots]

    def directed(self,t,p):
        Z=self.base.directed(t,p);out=[list(z) for z in Z]
        for j,((l,r),o) in enumerate(zip(self.g.intervals,self.origin,strict=True)):
            if not l<t<r:continue
            v,d,dd=weights((t-l)/(r-l),r-l)
            X=[[interval(i==0),*[z-(w if i==0 else 0) for z,w in zip(row,o,strict=True)]] for i,row in enumerate(Z)]
            for i in range(6):
                for a in range(4):
                    val=X[i][a]*v
                    if i==1:val+=d*X[0][a]
                    if i==3:val+=2*d*X[1][a]+dd*X[0][a]
                    if i==4:val+=d*X[2][a]
                    for b,co in enumerate(self.q[4*j+a]):
                        if co:out[i][b]+=val*co
        return out


class PortionAffine:
    def __init__(self,g,exact,q=None):
        self.g=g;self.cap=g.raw;self.w=self.cap.w
        self.b=SimpleNamespace(size=g.size);self.exact=exact
        self.q=np.zeros((g.size,3)) if q is None else np.asarray(q).reshape(g.size,3)
    def with_q(self,q):return PortionAffine(self.g,self.exact,q)
    def columns(self,t,p,kind):return self.g.eval(t,p)[1][:,kind]
    def basis(self,t,p):return self.g.eval(t,p)[1]
    def field(self,t,p):
        t,p=np.broadcast_arrays(t,p);shape=t.shape;t=t.ravel();p=p.ravel();out=[]
        for j in range(0,len(t),192):
            old,b=self.g.eval(t[j:j+192],p[j:j+192]);out.append(old+b@self.q)
        return np.concatenate(out).reshape(*shape,6,3)
    def collapsed(self):return self,Exact(self)
