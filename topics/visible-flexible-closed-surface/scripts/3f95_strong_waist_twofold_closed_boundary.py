"""Two-end physical D2 boundary-value relaxation of the complete R395 mixed-harmonic waist.

The two actual flat annuli and their rim jets stay clamped. The inner and
outer equators have free horizontal position and vertical first derivative.
A common correction is used on both reflected halves and all phases.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator, lsmr


spec=importlib.util.spec_from_file_location('d2closed',Path(__file__).with_name('3f95_strong_waist_twofold_closed_wall.py'))
M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
dot=lambda a,b:np.sum(a*b,axis=-1)


class Basis:
    def __init__(self,n,m):
        knots=np.r_[[0.]*5,np.linspace(0,1,n+1),[1.]*5]
        N=len(knots)-6
        H=np.zeros((N,N-4));H[3:-1]=np.eye(N-4);H[-1]=H[-2]
        Z=np.zeros((N,N-5));Z[3:-2]=np.eye(N-5);Z[-2]=Z[-3]/3
        self.B=[BSpline(knots,A,5) for A in (H,H,Z)]
        self.n=n;self.m=m;self.na=1+2*m
        self.ends=np.cumsum([0]+[b.c.shape[1]*self.na for b in self.B])

    def parts(self,x):
        return [x[i:j].reshape(-1,self.na) for i,j in zip(self.ends,self.ends[1:])]

    def axes(self,v,u):
        # q''(1)/q'(1) equals the original signed height's second/first
        # derivative ratio. Odd axial and even horizontal controls thus glue
        # through order two in one coordinate across both equators.
        ratio=2/(2-.045);c=ratio/(4-ratio)
        q=v+c*v*v*(v-1)
        q1=1+c*(3*v*v-2*v);q2=c*(6*v-2)
        r=[(b(q),b(q,1)*q1[:,None],b(q,2)*q1[:,None]**2+b(q,1)*q2[:,None]) for b in self.B]
        k=2*np.arange(1,self.m+1);f=np.exp(1j*np.outer(u,k))
        a=[]
        for j in range(3):
            F=f*(1j*k)**j
            a.append(np.column_stack([np.ones(len(u))*(j==0),F.real,F.imag]))
        # All vectors use the same actual local cylindrical orthonormal frame.
        angular=[]
        for h in range(3):
            one=[]
            for d in range(3):
                g=np.zeros((len(u),self.na,3));g[...,h]=a[d]
                if h<2:
                    if d>=1:g[...,1-h]+=(1 if h==0 else -1)*d*a[d-1]
                    if d==2:g[...,h]-=a[0]
                one.append(g)
            angular.append(one)
        return r,angular


def local(jets,u):
    c,s=np.cos(u),np.sin(u)
    return np.stack([jets[...,0]*c+jets[...,1]*s,-jets[...,0]*s+jets[...,1]*c,jets[...,2]],axis=-1)


class Grid:
    def __init__(self,parent,basis,outer,n,nu,offset):
        self.B=basis
        v=np.unique(np.r_[(np.arange(n)+offset)/n,0.,1.,np.linspace(0,.12,19),
                              np.linspace(.88,1,13),.045,(np.arange(basis.n)+.5)/basis.n])
        u=(np.arange(nu)+offset)*2*np.pi/nu
        self.v,self.u=v,u
        self.r,self.a=basis.axes(v,u)
        self.base=local(parent.half(outer,v,u),u)
        self.e,self.g=[y[:,None] for y in parent.m.target(5 if outer else 2,v)]

    def apply(self,x,orders):
        result=[]
        cc=self.B.parts(x)
        for i,j in orders:
            val=sum(np.einsum('ri,uic->ruc',self.r[h][i]@c,self.a[h][j],optimize=True) for h,c in enumerate(cc))
            result.append(val)
        return np.stack(result)

    def back(self,force,orders):
        out=[]
        for a,r in zip(self.a,self.r):
            z=np.zeros((r[0].shape[1],self.B.na))
            for y,(i,j) in zip(force,orders):
                z+=r[i].T@np.einsum('ruc,uic->ri',y,a[j],optimize=True)
            out.append(z.ravel())
        return np.concatenate(out)

    def state(self,c):
        P,V,U,A,B,C=self.base+self.apply(c,ORD)
        n=np.cross(V,U);d=np.linalg.norm(n,axis=-1)
        n/=d[...,None]
        e,f,g=dot(V,V),dot(V,U),dot(U,U)
        l,b,k=dot(n,A),dot(n,B),dot(n,C)
        x=e/self.e-1;y=f/np.sqrt(self.e*self.g);z=g/self.g-1
        spec=(abs(x+z)+np.hypot(x-z,2*y))*.5
        H=(l*g-2*b*f+k*e)/(2*d*d)
        mod=np.sqrt(np.maximum(0,H*H-(l*k-b*b)/(d*d)))
        peak=np.where(H>=0,H+mod,H-mod)
        return np.stack([x,np.sqrt(2.)*y,z],axis=-1),spec,peak,(V,U,A,B,C,n,e,f,g,l,b,k)

    def report(self,c):
        _,e,k,_=self.state(c)
        def where(a):
            i,j=np.unravel_index(np.argmax(a),a.shape)
            return [float(a[i,j]),float(self.v[i]),float(self.u[j])]
        return dict(gram=where(e),curvature=where(abs(k)))

    def op(self,c,o,kw):
        residual,sp,peak,jets=self.state(c)
        V,U,A,B,C,n,e,f,g,l,b,k=jets
        h=np.sqrt(e);w=np.sqrt(g-f*f/e);s=f/e
        h11=l/e;h12=(b-s*l)/(h*w);h22=(k-2*s*b+s*s*l)/w**2
        ang=.5*np.arctan2(2*h12,h11-h22)
        t0=np.cos(ang);t1=np.sin(ang)
        pos=peak>=0
        x=np.where(pos,t0,-t1);y=np.where(pos,t1,t0)
        p=x/h-y*s/w;q=y/w
        T=p[...,None]*V+q[...,None]*U
        D=p[...,None]**2*A+2*(p*q)[...,None]*B+q[...,None]**2*C
        v0,u0=dot(V,D),dot(U,D);det=e*g-f*f
        ea=(g*v0-f*u0)/det;eb=(e*u0-f*v0)/det
        sign=np.sign(peak)
        dirs=[-ea[...,None]*n-2*(peak*p)[...,None]*T,-eb[...,None]*n-2*(peak*q)[...,None]*T,
              p[...,None]**2*n,(2*p*q)[...,None]*n,q[...,None]**2*n]
        risk=np.maximum(abs(peak)-o.curvature_target,0)
        weight=1+6*(sp/max(np.max(sp),1e-10))**3
        wc=kw*np.sqrt(1+5*(risk/max(np.max(risk),.01))**2)*(risk>0)
        dirs=np.stack([z*(wc*sign)[...,None] for z in dirs])
        eg=np.sqrt(2/(self.e*self.g))
        def forward(x):
            delta=self.apply(x,ORD[1:]);v,u=delta[:2]
            m=np.stack([2*dot(V,v)/self.e,(dot(v,U)+dot(V,u))*eg,2*dot(U,u)/self.g],axis=-1)
            return np.dstack([m*weight[...,None],np.sum(dirs*delta,axis=(0,3))]).ravel()
        def adjoint(y):
            y=y.reshape(*sp.shape,4)
            t,xy,z=np.moveaxis(y[...,:3]*weight[...,None],-1,0)
            fy=dirs*y[None,...,3,None]
            fy[0]+=(2*t/self.e)[...,None]*V+(xy*eg)[...,None]*U
            fy[1]+=(xy*eg)[...,None]*V+(2*z/self.g)[...,None]*U
            return self.back(fy,ORD[1:])
        rhs=-np.dstack([residual*weight[...,None],wc*risk]).ravel()
        def frozen_values(x):
            rr,_,pk,_=self.state(x)
            return np.dstack([rr*weight[...,None],wc*abs(pk)]).ravel()
        return LinearOperator((len(rhs),len(c)),matvec=forward,rmatvec=adjoint),rhs,frozen_values


def solve(parent,basis,outer,o,out):
    grids=[Grid(parent,basis,outer,o.rad+i,o.angles+j,off) for i,j,off in ((0,0,.18),(9,14,.61),(15,24,.82))]
    c=np.zeros(basis.ends[-1]);evaluate=lambda x:[g.report(x) for g in grids]
    def merit(rows):
        return max(max(v['gram'][0],o.merit_weight*max(0,v['curvature'][0]-o.curvature_target)) for v in rows)
    current=evaluate(c)
    print(json.dumps(dict(stage='complete-D2-wall-start',outer=outer,physical=parent.physical_id,rows=current)),flush=True)
    for step in range(o.steps):
        g=grids[step%2];best=None
        for kw in o.curvature_weight:
            op,rhs,values=g.op(c,o,kw)
            if step==0:
                rng=np.random.default_rng(134)
                x=rng.normal(size=len(c));y=rng.normal(size=len(rhs))
                lhs=y@op.matvec(x);r=op.rmatvec(y)@x
                if abs(lhs-r)>2e-9*(1+abs(lhs)+abs(r)):raise ArithmeticError('metric and curvature adjoint')
                jx=op.matvec(x);h=2e-7/max(1,np.max(abs(jx)))
                fd=(values(c+h*x)-values(c-h*x))/(2*h)
                rel=float(np.max(abs(fd-jx))/max(1,np.max(abs(jx))))
                print(json.dumps(dict(stage='actual-D2-linearization',outer=outer,relative_FD=rel,adjoint=abs(lhs-r)/(1+abs(lhs)+abs(r)))),flush=True)
                if rel>5e-5:raise ArithmeticError('metric and curvature finite differences')
            solve=lsmr(op,rhs,damp=o.damp,atol=1e-9,btol=1e-9,maxiter=o.iterations)
            for alpha in (1.,.5,.25,.1,.04,.015,.005):
                trial=c+alpha*solve[0];rows=evaluate(trial);score=merit(rows)
                if score<merit(current)-1e-11 and (best is None or score<best[0]):
                    best=(score,trial,rows,alpha,kw,int(solve[1]),float(solve[6]))
        if best is None:break
        _,c,current,alpha,kw,stop,cond=best
        np.savez_compressed(out,c=c,reference=parent.physical_id,outer=outer,spans=basis.n,modes=basis.m,
                            metric='R395-original-angular-mean',radial='D2-reflected-two-end')
        print(json.dumps(dict(stage='complete-D2-wall-accepted',outer=outer,step=step+1,alpha=alpha,
                          curvature_weight=kw,lsmr_stop=stop,cond=cond,rows=current,
                          file=hashlib.sha256(out.read_bytes()).hexdigest(),coeff=hashlib.sha256(c.tobytes()).hexdigest())),flush=True)
    return current


class Field(M.Outer):
    def __init__(self,shoulder,outer_field=None,inner_field=None,**kwargs):
        super().__init__(shoulder,**kwargs)
        self.children={}
        base_id=self.physical_id
        for side,path in ((True,outer_field),(False,inner_field)):
            if path is None:continue
            with np.load(path,allow_pickle=False) as z:
                basis=Basis(int(z['spans']),int(z['modes']))
                if str(z['reference'])!=base_id or bool(z['outer'])!=side or str(z['metric'])!='R395-original-angular-mean':
                    raise ValueError('foreign BVP boundary, parent or metric')
                c=z['c']
                if c.shape!=(basis.ends[-1],) or not np.isfinite(c).all():raise ValueError('invalid BVP coefficients')
            self.children[side]=basis,c
        if self.children:
            self.descriptor=dict(base=self.descriptor,base_id=base_id,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                corrections={str(k):hashlib.sha256(v[1].tobytes()).hexdigest() for k,v in self.children.items()})
            self.physical_id=hashlib.sha256(json.dumps(self.descriptor,sort_keys=True,separators=(',',':')).encode()).hexdigest()

    def half(self,outer,v,u):
        z=super().half(outer,v,u)
        if outer not in self.children:return z
        basis,c=self.children[outer]
        block=Grid.__new__(Grid);block.B=basis;block.r,block.a=basis.axes(v,u)
        d=block.apply(c,ORD)
        er,et=M.unit_xy(u)
        z+=d[...,0,None]*er+d[...,1,None]*et+d[...,2,None]*np.array([0.,0.,1.])
        return z


def seams(model):
    u=np.array([0.,.18,.73,1.94,3.7,4.75])
    worst=np.zeros(6)
    for h in (0.,.319,np.pi/3):
        for j in range(6):
            pair=[]
            for k,t in ((j,1.),((j+1)%6,0.)):
                x=np.array([t]);Y=model.six(k,x,u,h)
                dat=model.original._data(k,x)
                vr,vz,ar,az=dat[4][0],dat[5][0],dat[8][0],dat[9][0]
                speed=np.hypot(vr,vz)
                pair.append(M.scale(Y,1/speed,-(vr*ar+vz*az)/speed**4))
            worst=np.maximum(worst,np.max(abs(pair[0]-pair[1]),axis=(1,2,3)))
    return worst.tolist()


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('shoulder',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--spans',type=int,default=14);p.add_argument('--modes',type=int,default=8)
    p.add_argument('--rad',type=int,default=35);p.add_argument('--angles',type=int,default=65)
    p.add_argument('--iterations',type=int,default=100);p.add_argument('--steps',type=int,default=5)
    p.add_argument('--flip',type=int,default=-1);p.add_argument('--echo',type=float,nargs=2,default=(.5,.5))
    p.add_argument('--spread',type=float,default=.42);p.add_argument('--damp',type=float,default=.001)
    p.add_argument('--curvature-weight',type=float,nargs='+',default=(.025,.12))
    p.add_argument('--merit-weight',type=float,default=.12);p.add_argument('--curvature-target',type=float,default=2.63)
    o=p.parse_args()
    parent=M.Outer(o.shoulder,*o.echo,flip=o.flip,spread=o.spread)
    basis=Basis(o.spans,o.modes)
    o.out.mkdir(parents=True,exist_ok=True)
    rows=[solve(parent,basis,w,o,o.out/('outer.npz' if w else 'inner.npz')) for w in (True,False)]
    print(json.dumps(dict(stage='complete-D2-both-returns',parent=parent.descriptor,separate_return_observations=rows)),flush=True)
    fields=[o.out/name for name in ('outer.npz','inner.npz')]
    child=Field(o.shoulder,*[f if f.exists() else None for f in fields],inner_echo=o.echo[0],outer_echo=o.echo[1],flip=o.flip,spread=o.spread)
    print(json.dumps(dict(stage='independent-complete-D2-field',six_join_error=seams(child),**M.observe(child,47,93,4))),flush=True)
