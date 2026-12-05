"""Physical-input-independent complete positive cylindrical material maps.

The Layer and chain formulas are copied without alteration from the actual
11e92ae10c49f7e251daec2029dd276edad9313f core. No physical rolling module is
imported. A caller supplies a true common-material two-jet evaluator, whose
definition is recorded in every retained source field.
"""
import hashlib
from collections import OrderedDict
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline

PER=2*np.pi
def digest(a):
    h=hashlib.sha256()
    for x in a:
        x=np.ascontiguousarray(x,dtype=np.float64);h.update(str(x.shape).encode());h.update(x.tobytes())
    return h.hexdigest()
def scalar(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    raise TypeError(type(x).__name__)
def gram(W):
    T=W[1:3].transpose(1,0,2)
    return T@T.transpose(0,2,1)
def metric(G,I):
    L=np.linalg.inv(np.linalg.cholesky(G));e=np.linalg.eigvalsh(L@I@L.transpose(0,2,1))
    return dict(minimum=float(e.min()),maximum=float(e.max()),gram=float(np.max(abs(e-1.))))
def unpack(W):
    T=W[1:3].transpose(1,0,2)
    A=np.stack((W[3],W[4],W[4],W[5]),axis=1).reshape(-1,2,2,3)
    return dict(X=W[0],T=T,acc=A)
def pack(F):
    return np.stack((F['X'],F['T'][:,0],F['T'][:,1],F['acc'][:,0,0],F['acc'][:,0,1],F['acc'][:,1,1]))

class Layer:
    def __init__(self,knots,angular,entry_bound):
        k=np.asarray(knots,dtype=float)
        self.k=np.r_[np.repeat(k[0],3),k,np.repeat(k[-1],3)]
        self.nr=len(self.k)-4;self.na=int(angular);self.size=(self.nr-6)*self.na
        self.rad=BSpline(self.k,np.eye(self.nr),3,extrapolate=False)
        self.c=np.zeros((self.size,2));self.entry_bound=float(entry_bound)
        denom=self.k[4:self.nr+3]-self.k[1:self.nr]
        amplitude=np.array([min(denom[j-1],denom[j])*entry_bound/6 for j in range(3,self.nr-3)])
        amplitude=np.nextafter(np.minimum(amplitude,entry_bound/(2*self.na)),0.)
        self.box=np.repeat(amplitude,self.na)[:,None]*np.ones((1,2))
    def tensor_basis(self,x,u):
        X=np.clip(x,self.k[3],self.k[-4]);live=(x>self.k[3])&(x<self.k[-4])
        R=[self.rad(X,nu=k)[:,3:-3]*live[:,None] for k in range(3)]
        t=(u%PER)*self.na/PER;j=np.floor(t).astype(int);v=t-j
        Q=np.column_stack(((1-v)**3,3*v**3-6*v*v+4,-3*v**3+3*v*v+3*v+1,v**3))/6
        Q1=np.column_stack((-.5*(1-v)**2,1.5*v*v-2*v,-1.5*v*v+v+.5,.5*v*v))*self.na/PER
        Q2=np.column_stack((1-v,3*v-2,1-3*v,v))*(self.na/PER)**2
        ii,jj=np.nonzero((R[0]!=0)|(R[1]!=0)|(R[2]!=0))
        ids=(jj[:,None]*self.na+(j[ii,None]+np.arange(-1,3))%self.na).ravel()
        rows=np.repeat(ii,4)
        def mat(a,b):
            return sparse.csr_matrix(((a[ii,jj,None]*b[ii]).ravel(),(rows,ids)),shape=(len(x),self.size))
        return tuple(mat(R[a],b) for a,b in ((0,Q),(1,Q),(0,Q1),(2,Q),(1,Q1),(0,Q2)))
    def jet(self,x,u):
        B,Bx,Bu,Bxx,Bxu,Buu=self.tensor_basis(x,u);c=self.c*np.array([1.,PER])
        v=B@c;J=np.stack((Bx@c,Bu@c),axis=1);J[:,0,0]+=1;J[:,1,1]+=1
        H=np.stack((Bxx@c,Bxu@c,Bxu@c,Buu@c),axis=1).reshape(-1,2,2,2)
        return x+v[:,0],u+v[:,1],J,H
    def certificate(self):
        if np.any(abs(self.c)>self.box*(1+2e-14)):raise ArithmeticError('Layer control box violated')
        C=np.zeros((self.nr,self.na,2));C[3:-3]=self.c.reshape(self.nr-6,self.na,2)
        exact=np.empty(C.shape,dtype=object)
        for ix in np.ndindex(C.shape):exact[ix]=Fraction.from_float(float(C[ix]))
        knots=[Fraction.from_float(float(v)) for v in self.k];maxima=[]
        for axis in (0,1):
            maxima.append(max(abs(3*(exact[j+1,k,axis]-exact[j,k,axis])/(knots[j+4]-knots[j+1]))
                              for j in range(self.nr-1) for k in range(self.na)))
        for axis in (0,1):
            maxima.append(max(self.na*abs(exact[j,k,axis]-exact[j,(k-1)%self.na,axis])
                              for j in range(self.nr) for k in range(self.na)))
        square=sum(v*v for v in maxima)
        if square>=Fraction(69,100)**2:raise ArithmeticError('Exact global derivative bound fails')
        return dict(exact_squared_numerator=str(square.numerator),exact_squared_denominator=str(square.denominator),
            normalized_derivative_entry_maxima=[float(v) for v in maxima],norm_ceiling=[69,100],
            determinant_lower=[961,10000],hard_identity=[float(self.k[3]),float(self.k[-4])])

def compose(S,layers,x,u):
    q=x.copy();a=u.copy();J=np.broadcast_to(np.eye(2),(len(x),2,2)).copy();H=np.zeros((len(x),2,2,2))
    for f in reversed(layers):
        q,a,D,E=f.jet(q,a)
        H=np.einsum('nri,nsj,nijk->nrsk',J,J,E)+np.einsum('nrsj,njk->nrsk',H,D)
        J=J@D
    F=S.eval(q,a)
    A=np.einsum('nri,nsj,nijk->nrsk',J,J,F['acc'])+np.einsum('nrsj,njk->nrsk',H,F['T'])
    return dict(X=F['X'],T=J@F['T'],acc=A,q=q,a=a,J=J)
def tensor(F):return F['T']@F['T'].transpose(0,2,1)
def curvature(F):
    T=F['T'];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    II=-np.einsum('nk,nijk->nij',N,F['acc']);L=np.linalg.inv(np.linalg.cholesky(tensor(F)))
    return np.linalg.eigvalsh(L@II@L.transpose(0,2,1))


class Cached:
    """Retain every new true common-coordinate two-jet of one fixed image."""
    def __init__(self,surface,index,out,counters,definition):
        if not isinstance(definition,str) or not definition:
            raise ValueError('An explicit fixed physical definition is required')
        self.surface=surface;self.index=int(index);self.out=Path(out);self.out.mkdir(exist_ok=True)
        self.counters=counters;self.definition=definition;self.serial=0
        self.memory=OrderedDict();self.saved={};self.baselines={}
        for key in ('new_actual_six_jet_calls','new_actual_six_jet_points','baseline_cache_hits','new_field_cache_hits'):
            self.counters.setdefault(key,0)
    def seed(self,x,u,W):
        W=np.asarray(W)
        if W.shape!=(6,len(x),3) or not np.isfinite(W).all():raise ValueError('A complete retained physical two-jet is required')
        self.baselines[digest((x,u))]=W.copy()
    def restore_cache(self,path):
        path=Path(path)
        with np.load(path) as saved:
            if str(saved['definition'])!=self.definition:raise ArithmeticError('Retained field belongs to a different physical definition')
            key=str(saved['input_key'])
            if digest((saved['x'],saved['u']))!=key:raise ArithmeticError('Retained source point key differs')
        self.saved[key]=path
    def eval(self,x,u):
        x,u=np.broadcast_arrays(np.asarray(x,float),np.asarray(u,float))
        if x.ndim!=1 or not len(x):raise ValueError('Nonempty common material vectors required')
        key=digest((x,u))
        if key in self.baselines:
            self.counters['baseline_cache_hits']+=1
            return unpack(self.baselines[key])
        if key in self.memory:
            self.counters['new_field_cache_hits']+=1
            W=self.memory.pop(key);self.memory[key]=W;return unpack(W)
        if key in self.saved:
            self.counters['new_field_cache_hits']+=1
            with np.load(self.saved[key]) as saved:W=saved['W']
        else:
            F=self.surface.eval(x,u,True);W=pack(F)
            if W.shape!=(6,len(x),3) or not np.isfinite(W).all():raise ArithmeticError('Invalid actual common-material two-jet')
            path=self.out/f'actual-common-frame-{self.index}-{self.serial:04d}.npz';self.serial+=1
            extra={k:F[k] for k in ('native_x','native_u','forward_J') if k in F}
            np.savez_compressed(path,x=x,u=u,W=W,input_key=key,definition=self.definition,**extra)
            self.saved[key]=path;self.counters['new_actual_six_jet_calls']+=1
            self.counters['new_actual_six_jet_points']+=len(x)
        self.memory[key]=W
        while len(self.memory)>12:self.memory.popitem(last=False)
        return unpack(W)
