"""Fixed rotational metric for one true moving waist, with an exact static open inner wall."""
import importlib.util
from pathlib import Path
import argparse, json, hashlib
import numpy as np
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix, kron, vstack
from scipy.sparse.linalg import lsmr, LinearOperator
def mod(n):
    spec=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj
O=mod('3f95_short_waist_single_outer');J=mod('3f95_short_waist_grip_arc_lsmr')
tensor=mod('3f95_short_waist_tensor_maps')
class Space:
    def __init__(self,m,spans,ks):
        self.m=m;self.ks=np.array(ks);self.arc=J.M.Arc(m)
        self.core=m.rf-m.ri;self.L=2*(self.core+self.arc.edges[1]);self.spans=spans
        knots=np.r_[np.zeros(5),np.linspace(0,1,spans+1),np.ones(5)]
        self.bs=BSpline(knots,np.eye(len(knots)-6)[:,3:-3],5)
        self.nr=self.bs.c.shape[1];self.nu=2*len(ks)+1
        a=self.bs(.5);Q=np.stack([np.outer(a,J.fs(np.array([u]),self.ks,0)[0]).ravel() for u in [0.,np.pi/3]])
        self.P0=Q.T@np.linalg.inv(Q@Q.T);self.Q=Q
    def pin(self,c):return c-self.P0@(self.Q@c)
    def factors(self,j,t):
        ac=self.arc;w=self.m.flat;h=1e-5
        if j==5:x=ac.length(j,t)-ac.edges[5]+self.core
        if j==0:x=ac.length(j,t)+self.L/2
        if j==4:x=w*t-(self.m.ri-1)
        if j==1:x=self.L-self.core+w*t
        if j in (2,3):
            return [csr_matrix((len(t),self.nr)) for _ in range(3)]
        sp=ac.speed(j,t);spp=(ac.speed(j,t+h)-ac.speed(j,t-h))/(2*h)
        active=(x>=0)&(x<=self.L);z=np.clip(x/self.L,0,1)
        rr=self.bs(z);rs=self.bs(z,1)/self.L;rss=self.bs(z,2)/self.L**2
        return [csr_matrix(np.where(active[:,None],a,0)) for a in (rr,J.vec(sp,rs),J.vec(sp**2,rss)+J.vec(spp,rs))]

class Grid(J.Grid):
    operator=tensor.operator
    def __init__(self,S,ns,nu,off,check=False):
        self.S=S;self.B=[];self.init=[];self.g=[];self.labels=[];self.block=[]
        self.u=2*np.pi*(np.arange(nu)+off)/nu;uu=self.u;h=1.4e-5
        for j in (5,0,1,4):
            if j in (1,4):
                # Only the moving side of the exact stationary collar. Shape fiducials are wholly on the other side.
                frac=S.core/S.m.flat;nj=max(6,ns//4);x=(np.arange(nj)+off)/nj*frac
                t=x if j==1 else 1-x
            else:t=(np.arange(ns)+off)/ns
            P=lambda t,u:S.m.chart(j,t,u,0,False)
            cen=P(t,uu);tp=P(t+h,uu);tm=P(t-h,uu);up=P(t,uu+h);um=P(t,uu-h)
            A=(tp+tm-2*cen)/h**2;B=(P(t+h,uu+h)-P(t+h,uu-h)-P(t-h,uu+h)+P(t-h,uu-h))/(4*h*h);D=(up+um-2*cen)/h**2
            r,z,AA,BB,C,rs,zs,As,Bs,Cs=S.m.base(j,t);ep=S.m.eps;cu=np.cos(3*uu)[None,:];su=np.sin(3*uu)[None,:]
            radial=np.stack([np.cos(uu),np.sin(uu),0*uu],axis=-1);tan=np.stack([-np.sin(uu),np.cos(uu),0*uu],axis=-1);ez=np.array([0,0,1.])
            V=(rs[:,None]+ep*As[:,None]*cu)[...,None]*radial+(ep*Bs[:,None]*su)[...,None]*tan+(zs[:,None]+ep*Cs[:,None]*cu)[...,None]*ez
            U=(ep*8*BB[:,None]*su)[...,None]*radial+r[:,None,None]*tan+(-3*ep*C[:,None]*su)[...,None]*ez
            self.init.append([cen,V,U,A,B,D]);e,g=S.m.target(j,t)
            self.g.append([np.repeat(e,nu),np.repeat(g,nu)])
            rr=S.factors(j,t);ub=[csr_matrix(J.fs(uu,S.ks,b)) for b in range(3)]
            self.B.append([(rr[a],ub[b]) for a,b in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])
            tv,uv=np.meshgrid(t,uu,indexing='ij');self.labels+=list(zip(np.full(tv.size,j),tv.ravel(),uv.ravel()));self.block.append((j,t))
        self.B=[tensor.Maps(x) for x in zip(*self.B,strict=True)]
        self.init=[np.concatenate([a.reshape(-1,3) for a in col]) for col in zip(*self.init,strict=True)]
        E,G=[np.concatenate(arr) for arr in zip(*self.g,strict=True)];self.l=1/np.sqrt(E);self.m=1/np.sqrt(G);self.b=np.zeros_like(E)
    def compare(self,c):
        p=self.init[0]+self.B[0]@c
        # Hausdorff comparison with the plus/minus rotation, sampling all moving and all static pieces in each position.
        co=.5;si=np.sqrt(3)/2
        q=p@np.array([[co,si,0],[-si,co,0],[0,0,1]])
        static=np.concatenate([self.S.m.chart(j,np.arange(18)/18,np.linspace(0,2*np.pi,92,endpoint=False)) for j in (2,3)]).reshape(-1,3)
        ss=np.r_[p,static];oo=np.r_[q,static]
        # Mesh set comparison on sparse angular grids may inflate the distance; it is only a trial diagnostic.
        return dict(held_sample=float(max(cKDTree(ss).query(oo)[0].max(),cKDTree(oo).query(ss)[0].max())),D_sample=2*np.linalg.norm(ss,axis=-1).max())
def main():
    a=argparse.ArgumentParser();a.add_argument('--spans',type=int,default=16);a.add_argument('--degree',type=int,default=13);a.add_argument('--sample',type=int,default=24)
    a.add_argument('--angles',type=int,default=72);a.add_argument('--steps',type=int,default=15);a.add_argument('--out',type=Path,required=True)
    a.add_argument('--warm',type=Path);o=a.parse_args()
    model=O.Outer();S=Space(model,o.spans,np.arange(1,o.degree+1));g=Grid(S,o.sample,o.angles,.25);w=Grid(S,o.sample+9,o.angles+24,.125)
    c=np.zeros((S.nr*S.nu,3));o.out.mkdir(parents=True,exist_ok=True)
    if o.warm:
        y=np.load(o.warm);assert np.array_equal(y['roots'],model.bs) and float(y['eps'])==model.eps
        old=Space(model,int(y['spans']),y['ks']);oc=y['c'].reshape(old.nr,old.nu,3)
        if S.spans%old.spans or not np.array_equal(S.ks[:len(old.ks)],old.ks):raise ValueError('requested spaces do not nest')
        full=np.pad(oc,((3,3),(0,0),(0,0)));bb=BSpline(old.bs.t,full,5)
        for x in np.unique(S.bs.t)[1:-1]:
            if np.min(abs(old.bs.t-x))>1e-12:bb=bb.insert_knot(x)
        inds=np.r_[0,np.arange(1,len(old.ks)+1),1+len(S.ks)+np.arange(len(old.ks))]
        c.reshape(S.nr,S.nu,3)[:,inds,:]=bb.c[3:-3]
    start=w.evaluate(c);print('seed',json.dumps(start,default=float),w.compare(c),flush=True)
    row=[]
    for it in range(o.steps):
        tr,res,v,u,peak=g.evaluate(c,True);cur=w.evaluate(c);best=None
        for wt,reg,niter in ((25,.02,160),(100,.06,220),(8,.15,220),(1.,.35,220)):
            op,sw,scale=g.operator(v,u,1+wt*(peak/tr['peak'])**4,reg)
            # Keep the actual positions of two points on the moving equatorial parallel.
            # The remainder of the parallel and all angular tangent values are free.
            def fwd(x):return op.matvec((S.pin(x.reshape(c.shape)*scale[:,None])/scale[:,None]).ravel())
            def back(z):return (S.pin(op.rmatvec(z).reshape(c.shape)/scale[:,None])*scale[:,None]).ravel()
            real=LinearOperator(op.shape,matvec=fwd,rmatvec=back,dtype=float)
            if it==0 and wt==25:
                rng=np.random.default_rng(70);e=rng.normal(size=op.shape[1]);b=rng.normal(size=op.shape[0]);assert abs(e@real.rmatvec(b)-real.matvec(e)@b)<2e-8
            d=S.pin(lsmr(real,np.r_[-(sw[:,None]*res).ravel(),np.zeros(c.size)],atol=2e-9,btol=2e-9,maxiter=niter)[0].reshape(c.shape)*scale[:,None])
            for alpha in (1,.65,.4,.25,.15,.08,.04,.02,.01):
                cand=c+alpha*d;q=g.evaluate(cand);r=w.evaluate(cand)
                if max(q['K'],r['K'])>2.685 or q['peak']>=tr['peak'] or r['peak']>=cur['peak']:continue
                if best is None or r['peak']<best[0]['peak']:best=r,cand,alpha
            if best:break
        if best is None:break
        r,c,alpha=best;row.append(r);print('accepted',it+1,alpha,json.dumps(r,default=float),flush=True)
        np.savez(o.out/'field.npz',c=c,spans=o.spans,ks=S.ks,eps=model.eps,roots=model.bs)
    end=w.evaluate(c);comp=w.compare(c)
    data=dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),roots=model.bs,eps=model.eps,seed=start,accepted=len(row),history=row,final=end,comparison=comp,
              coeff=hashlib.sha256(c.tobytes()).hexdigest(),g='diagonal angular mean of the fixed uncorrected outer sheet, stationary interior marks exact')
    (o.out/'actual.json').write_text(json.dumps(data,default=float));print('final',json.dumps({k:v for k,v in data.items() if k!='history'},default=float),flush=True)
if __name__=='__main__':main()
