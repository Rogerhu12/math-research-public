"""Fit a full periodic Cartesian displacement on a thick torus with an open fixed grip."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix,diags,hstack,kron,vstack,eye
from scipy.sparse.linalg import splu

R=3.5
H=1/256
TAU=2*np.pi

def basis(x,n,d):
    knots=np.arange(-5,n+6,dtype=float)/n
    coef=np.eye(n)[np.arange(n+5)%n]
    return csr_matrix(BSpline(knots,coef,5)(np.remainder(x,1),nu=d)/TAU**d)

def distance(x,at):
    return abs((x-at+.5)%1-.5)

def free_indices(n,m):
    tc=((np.arange(n)-2)/n)%1;vc=((np.arange(m)-2)/m)%1
    # Suppress each basis product whose closed support meets the prescribed H.
    locked=(distance(tc,0)<=H/TAU+3/n+1e-14)[:,None]&(distance(vc,.5)<=3/16+3/m+1e-14)[None,:]
    return np.flatnonzero(~locked.ravel())

def desc(x):
    return hashlib.sha256(np.asarray(x,dtype="<f8").tobytes()).hexdigest()

def rot(x):
    return np.stack((-x[:,1],x[:,0],0*x[:,0]),axis=-1)

def element_dot(x,y):
    return np.einsum('ij,ij->i',x,y)

class Grid:
    def __init__(self,n,m,nt,nv,offset,free):
        self.fr=free
        t=(np.arange(nt)+offset[0])/nt;v=(np.arange(nv)+offset[1])/nv
        self.t,self.v=np.meshgrid(t*TAU,v*TAU,indexing='ij');self.t=self.t.ravel();self.v=self.v.ravel()
        T=[basis(t,n,d) for d in range(3)];V=[basis(v,m,d) for d in range(3)]
        self.M={(a,b):kron(T[a],V[b],format='csr')[:,free] for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))}
        c=np.cos(self.v);s=np.sin(self.v);z=np.zeros(self.v.size);f=R+c
        self.base=[np.c_[f,z,s],np.c_[z,f,z],np.c_[-s,z,c],np.c_[-f,z,z],np.c_[z,-s,z],np.c_[-c,z,-s]]
        self.f=f
    def jets(self,x):
        q=x.reshape(3,-1).T
        w,v,u,a,b,d=[M@q for M in self.M.values()]
        return [old+new for old,new in zip(self.base,(w,v+rot(w),u,a+2*rot(v)+rot(rot(w)),b+rot(u),d))]
    def strain(self,x):
        p,v,w,*_=self.jets(x)
        e=element_dot(v,v)/self.f**2-1
        b=element_dot(v,w)/self.f
        g=element_dot(w,w)-1
        peak=abs(.5*(e+g))+np.hypot(.5*(e-g),b)
        return np.r_[e,np.sqrt(2)*b,g],peak
    def jac(self,x):
        _,v,w,*_=self.jets(x)
        p,pt,pv=list(self.M.values())[:3]
        def dt(c):
            r,a,z=c.T
            return hstack((pt.multiply(r[:,None])+p.multiply(a[:,None]),
                           pt.multiply(a[:,None])-p.multiply(r[:,None]),pt.multiply(z[:,None])),format="csr")
        def dv(c):
            return hstack([pv.multiply(k[:,None]) for k in c.T],format="csr")
        return vstack((dt(2*v/self.f[:,None]**2),dt(np.sqrt(2)*w/self.f[:,None])+dv(np.sqrt(2)*v/self.f[:,None]),dv(2*w)),format="csr")
    def observe(self,x):
        p,v,w,a,b,d=self.jets(x)
        r,pk=self.strain(x)
        N=np.cross(v,w);area=np.sqrt(element_dot(N,N));N/=area[:,None]
        E=element_dot(v,v);F=element_dot(v,w);G=element_dot(w,w)
        h=element_dot(N,a);k=element_dot(N,b);l=element_dot(N,d);det=E*G-F*F
        trace=(G*h-2*F*k+E*l)/(2*det)
        curv=abs(trace)+np.sqrt(np.maximum(0,trace**2-(h*l-k*k)/det))
        rho=np.hypot(p[:,0],p[:,1]);nxy=element_dot(p[:,:2],N[:,:2])
        W=(1-R/rho)*nxy+p[:,2]*N[:,2]
        ix=int(np.argmax(pk));ik=int(np.argmax(curv))
        return dict(peak=float(pk[ix]),at=[float(self.t[ix]),float(self.v[ix])],rms=float(np.sqrt(np.mean(r*r))),
                    curvature=float(curv[ik]),K_at=[float(self.t[ik]),float(self.v[ik])],support=float(W.min()),area=float(area.min()))

def material_rows(n,m,free):
    p=kron(basis(np.array([.5,0.]),n,0),basis(np.array([0.]),m,0),format='csr')[:,free]
    return hstack((p,csr_matrix((2,2*len(free)))),format='csr')

def main(o):
    out=o.out;out.mkdir(parents=True,exist_ok=False)
    n,m=o.n,o.m;free=free_indices(n,m);N=3*len(free)
    tr=Grid(n,m,2*n,2*m,(.5,.5),free)
    test=Grid(n,m,3*n+1,3*m+1,(.173,.391),free)
    constraints=material_rows(n,m,free)
    x=np.zeros(N)
    if o.warm:
        with np.load(o.warm,allow_pickle=False) as a:
            if tuple(a['space'])!=(n,m) or desc(a['x'])!=str(a['coefficient']):raise ValueError('Unexpected parent position')
            x=a['x'].copy()
    J=tr.jac(x);z=np.random.default_rng(331).normal(size=N)
    rr=[tr.strain(x+v*z)[0] for v in (-.00001,.00001)]
    err=float(np.max(abs((rr[1]-rr[0])/.00002-J@z)))
    if err>3e-8:raise ArithmeticError(('wrong full two-dimensional physical Jacobian',err))
    print(json.dumps(dict(stage='actual_torus_J',space=[n,m],active_variables=N,FD=err,grip_meridian_chord=2*np.sin(3*np.pi/8))),flush=True)
    trail=[]
    for target in o.displacements:
        target=np.array([target,0.])
        for iteration in range(o.steps):
            r,e=tr.strain(x);peak=max(e.max(),.003);wt=.15+np.minimum(1.,e/peak)**o.power
            J=tr.jac(x);W=np.tile(wt,3)
            mat=J.T@J.multiply(W[:,None])+o.damping*eye(N)
            rhs=-J.T@(W*r)
            lu=splu(mat.tocsc())
            v=lu.solve(rhs);z=lu.solve(constraints.T.toarray())
            h=v+z@np.linalg.solve(constraints@z,target-constraints@x-constraints@v)
            # The first update introduces this phase's exact two constraints.
            force=max(abs(target-constraints@x))>1e-9
            scales=[1.] if force else [1.,.5,.25,.125,.0625]
            trials=[]
            for f in scales:
                y=x+f*h;rnew,enew=tr.strain(y)
                merit=np.mean(np.tile(wt,3)*rnew**2)
                trials.append((merit,f,y,enew.max()))
            score,f,y,maxerr=min(trials,key=lambda row:row[0])
            if not force and score>=np.mean(W*r**2)*(1-1e-10):break
            x=y
        data=dict(delta=float(target[0]),constraints=(constraints@x).tolist(),training=tr.observe(x),independent=test.observe(x),coefficient=desc(x))
        if max(abs(target-constraints@x))>1e-9:raise ArithmeticError('Width constraint changed')
        print(json.dumps(dict(stage='true_clamped_thick_torus_phase',**data)),flush=True)
        trail.append(data)
        np.savez(out/('phase-%0.6f.npz'%target[0]),x=x,space=[n,m],coefficient=desc(x),delta=target[0])
    (out/'actual.json').write_text(json.dumps(dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),space=[n,m],steps=o.steps,
       damping=o.damping,power=o.power,phases=trail),separators=(',',':'))+'\n')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True);parser.add_argument('--n',type=int,default=24);parser.add_argument('--m',type=int,default=16)
    parser.add_argument('--steps',type=int,default=8);parser.add_argument('--damping',type=float,default=.00001)
    parser.add_argument('--power',type=int,default=2);parser.add_argument('--warm',type=Path)
    parser.add_argument('--displacements',type=float,nargs='+',default=[.015,.04,.08,.14,.22,.32,.40,.48])
    main(parser.parse_args())
