"""Periodic physical-position BVP on the single cap between both exact moving sleeves."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cholesky, solve_triangular
from scipy.sparse.linalg import LinearOperator, lsmr


def module(name):
    path=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


cap=module('3f95_r262_thick_capsule_sleeves')


def array_sha(a):
    return hashlib.sha256(np.ascontiguousarray(a,dtype='<f8').tobytes()).hexdigest()


def base(body,s,u,t):
    q,z,qs,zs=np.array([body.meridian(.6+x) for x in s]).T[:,:,None]
    angle_prime=np.full(len(s),np.pi/(1-float(cap.E)))
    y=np.minimum(s,1-s)/float(cap.E)
    y=np.clip(y,0,1)
    angle_prime*=y**3*(10-15*y+6*y*y)
    qss=-zs*angle_prime[:,None];zss=qs*angle_prime[:,None]
    f=1+q
    o=body.planar.th0;theta=np.broadcast_to(o+u,(len(s),len(u))).copy()
    rho=body.planar
    for step in range(14):
        j=np.clip(np.searchsorted(rho.knots,theta,side='right')-1,0,len(rho.data)-1)
        p=np.array(rho.data)[j].transpose(2,0,1)
        aa=theta-o+t*.15*(np.array(rho.prefix)[j]+rho.integral(p,theta)
                             -rho.integral(p,rho.knots[j])+cap.spine.curve_functions(theta)[1])
        profile,der,bend=cap.spine.curve_functions(theta)
        rr=1+t*.15*bend+q
        delta=(aa+q*(theta-o)-f*u)/rr
        if np.max(abs(delta))<3e-15:break
        theta-=delta
    if np.max(abs(delta))>1e-13:raise ValueError('parallel registration did not converge')
    co=np.cos(theta);si=np.sin(theta);n=np.stack([co,si,co*0],axis=-1)
    T=np.stack([-si,co,co*0],axis=-1);ez=np.array([0,0,1.])
    def v(a):return a[...,None]
    d=u-(theta-o);tu=f/rr;ts=qs*d/rr
    P=v(1+t*.15*profile+q)*n+v(t*.15*der)*T+v(z)*ez
    V=v(qs)*n+v(zs)*ez+v(qs*d)*T
    U=v(f)*T
    A=v(qss-qs*d*ts)*n+v(zss)*ez+v(qss*d)*T
    B=v(qs)*T-v(qs*d*tu)*n
    D=-v(f*tu)*n
    return (P,V,U,A,B,D),f


def bases(s,u,n,m):
    knots=np.r_[[0.]*5,np.linspace(0,1,n+1),[1.]*5]
    sp=BSpline(knots,np.eye(n+5),5)
    r=[np.asarray(sp(s,nu=i))[:,3:-3].copy() for i in range(3)]
    k=np.arange(1,m+1)
    a=[np.column_stack((np.ones(len(u)) if i==0 else np.zeros(len(u)),
           np.cos(u[:,None]*k+i*np.pi/2)*k**i,
           np.sin(u[:,None]*k+i*np.pi/2)*k**i)) for i in range(3)]
    return r,a


class Grid:
    def __init__(self,body,s,u,t,n,m):
        self.j,self.f=base(body,s,u,t)
        self.r,self.a=bases(s,u,n,m)
        self.shape=(n-1,2*m+1,3)
        self.ij=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        self.s=s;self.u=u
    def apply(self,c,i,j):
        a=self.a[j];r=self.r[i]
        return np.einsum('ijk,lj->ilk',(r@c.reshape(len(c),-1)).reshape(len(r),c.shape[1],3),a,optimize=False)
    def adj(self,Y,i,j):
        r=self.r[i];a=self.a[j]
        return (r.T@np.einsum('ilk,lj->ijk',Y,a,optimize=False).reshape(len(r),-1)).reshape(self.shape)
    def jets(self,c,full=True):
        return [self.j[h]+self.apply(c,*self.ij[h]) for h in (range(6) if full else (1,2))]
    def residual(self,V,U):
        f=self.f
        return np.stack(((V*V).sum(-1)/2-.5,(V*U).sum(-1)/(f*np.sqrt(2)),
                         (U*U).sum(-1)/(2*f*f)-.5),axis=-1)
    def observe(self,c):
        P,V,U,A,B,D=self.jets(c);f=self.f
        h=self.residual(V,U);e,b,g=h.transpose(2,0,1)
        peak=abs(e+g)+np.hypot(e-g,np.sqrt(2)*b)
        at=np.unravel_index(peak.argmax(),peak.shape)
        N=np.cross(V,U);area=np.linalg.norm(N,axis=-1);N/=area[...,None]
        H=np.stack([(X*N).sum(-1) for X in (A,B,D)])
        E=(V*V).sum(-1);F=(U*V).sum(-1);G=(U*U).sum(-1)
        part=(H[0]*G-2*H[1]*F+H[2]*E)/(2*area**2)
        det=(H[0]*H[2]-H[1]**2)/area**2
        K=abs(part)+np.sqrt(np.maximum(0,part**2-det))
        k_at=np.unravel_index(K.argmax(),K.shape)
        width=np.max(P[:,:,0])-np.min(P[:,:,0])
        return dict(peak=float(peak[at]),at=[float(self.s[at[0]]),float(self.u[at[1]])],
                    rms=float(np.sqrt(np.mean(h*h))),K=float(K[k_at]),K_at=[float(self.s[k_at[0]]),float(self.u[k_at[1]])],
                    area_min=float(area.min()),z_min=float(P[:,:,2].min()),width_x=float(width))
    def direction(self,c,reg,maxit,power):
        V,U=self.jets(c,False);f=self.f
        residual=self.residual(V,U)
        weights=np.sqrt(1+power*(np.sum(residual**2,axis=-1)/max(1e-30,np.max(np.sum(residual**2,axis=-1))))**2)[...,None]
        Vt=V;Ut=U/(f*f)[...,None];Ucross=U/(np.sqrt(2)*f)[...,None];Vcross=V/(np.sqrt(2)*f)[...,None]
        ns,nu=V.shape[:2];n,m,_=c.shape;ks=np.r_[0,np.arange(1,(m+1)//2),np.arange(1,(m+1)//2)]
        L=[]
        for k in ks:
            def rr(order):return self.r[order].T@self.r[order]*nu*(1. if k==0 else .5)
            H=rr(1)+(1+k*k)*rr(0)+reg**2*(rr(2)+2*k*k*rr(1)+k**4*rr(0))
            L.append(cholesky(H,lower=True))
        def transform(vec,adj):
            d=np.empty_like(c);x=vec.reshape(c.shape)
            for i,l in enumerate(L):
                d[:,i]=solve_triangular(l if adj else l.T,x[:,i],lower=adj,check_finite=False)
            return d
        def pieces(d):
            ds=self.apply(d,1,0);du=self.apply(d,0,1)
            j=np.stack(((ds*Vt).sum(-1),(ds*Ucross+du*Vcross).sum(-1),(du*Ut).sum(-1)),axis=-1)*weights
            return [j,reg*self.apply(d,2,0),reg*np.sqrt(2)*self.apply(d,1,1),reg*self.apply(d,0,2)]
        def mv(x):return np.stack(pieces(transform(x,False))).ravel()
        def rv(x):
            a,b,mix,d=x.reshape(4,ns,nu,3);a=a*weights
            vs=Vt*a[:,:,0,None]+Ucross*a[:,:,1,None]
            us=Ut*a[:,:,2,None]+Vcross*a[:,:,1,None]
            out=self.adj(vs,1,0)+self.adj(us,0,1)+reg*(self.adj(b,2,0)+np.sqrt(2)*self.adj(mix,1,1)+self.adj(d,0,2))
            return transform(out,True).ravel()
        rhs=np.stack([residual*weights,reg*self.apply(c,2,0),reg*np.sqrt(2)*self.apply(c,1,1),reg*self.apply(c,0,2)]).ravel()
        op=LinearOperator((len(rhs),c.size),matvec=mv,rmatvec=rv,dtype=float)
        rnd=np.random.default_rng(9317);a=rnd.normal(size=c.size);b=rnd.normal(size=len(rhs))
        adj=abs(mv(a)@b-a@rv(b))/max(1.,np.linalg.norm(mv(a))*np.linalg.norm(b))
        if adj>1e-13:raise ArithmeticError('Cap derivative transpose failed')
        sol=lsmr(op,-rhs,atol=1e-9,btol=1e-9,maxiter=maxit)
        return transform(sol[0],False),int(sol[2]),float(adj)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=12);ap.add_argument('--m',type=int,default=10)
    ap.add_argument('--steps',type=int,default=8);ap.add_argument('--lsmr',type=int,default=70)
    ap.add_argument('--phase',type=float,nargs='+',default=[.125,.25,.5,.75,1.])
    ap.add_argument('--out',type=Path,required=True);ap.add_argument('--K',type=float,default=3.407)
    a=ap.parse_args();body=cap.Capsule();out=a.out;out.mkdir(parents=True,exist_ok=True)
    phases=[];old=0.;prev=np.zeros((a.n-1,2*a.m+1,3))
    for t in a.phase:
        def grids(offset,ns,nu):
            s=np.r_[0.,(np.arange(ns)+offset)/ns,1.]
            u=2*np.pi*(np.arange(nu)+offset)/nu
            return Grid(body,s,u,t,a.n,a.m)
        train=grids(.5,2*a.n,4*a.m+3);test=grids(.239,4*a.n+1,8*a.m+9)
        bare=test.observe(prev*0);c=prev*t/old if old else prev.copy()
        if test.observe(c)['K']>a.K:c=prev*0
        rows=[]
        for i in range(a.steps):
            obs=test.observe(c);best=None
            for reg in (.004,.018,.0008):
                dc,steps,adj=train.direction(c,reg,a.lsmr,4 if i<3 else 32)
                for scl in (1.,.5,.25,.125,.0625,.03125,.015625):
                    new=c+scl*dc;v=test.observe(new)
                    if v['K']<=a.K and v['peak']<obs['peak']*(1-1e-5) and (best is None or v['peak']<best[0]['peak']):
                        best=v,new,dict(scale=scl,reg=reg,iteration=steps,adj=adj)
                if best is not None:break
            if best is None:break
            val,c,move=best;rows.append(dict(**val,**move))
        ends=Grid(body,np.array([0.,1.]),test.u,t,a.n,a.m)
        jets=ends.jets(c);seam=max(float(np.max(abs(x-y))) for x,y in zip(jets,ends.j,strict=True))
        np.savez(out/f'phase-{t}.npz',c=c,t=t,n=a.n,m=a.m)
        rec=dict(t=t,bare=bare,after=test.observe(c),accepted=len(rows),seam_C2_sampled=seam,coef=array_sha(c),history=rows)
        print(json.dumps({k:v for k,v in rec.items() if k!='history'}),flush=True)
        phases.append(rec);prev=c;old=t
    (out/'run.json').write_text(json.dumps(dict(phases=phases,script=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),cap=hashlib.sha256(Path(cap.__file__).read_bytes()).hexdigest(),
                            g='complete initial capsule g: ds²+(1+q(s))²du²; two actual .60 sleeves',n=a.n,m=a.m)))


if __name__=='__main__':main()
