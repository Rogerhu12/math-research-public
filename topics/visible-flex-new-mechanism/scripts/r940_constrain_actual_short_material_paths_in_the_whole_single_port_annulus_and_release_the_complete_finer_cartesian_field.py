"""Constrain true cross-annulus material paths in the high single-port static problem."""
from pathlib import Path
import hashlib
import io
import json
import sys
import time
import zipfile
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator, lsmr
from scipy.special import roots_legendre
from metric_jacobian import CommonMetricResidual
from geometry_jacobian import CompleteGeometryResidual
import seed
import parent

A,B=parent.A,parent.B
SPEC=parent.SPEC
SHAPES=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
OLD_SHA="3a9a4dcf9b6a0a9eeae88d2a7507143b3857683226b2f7bddcb891463f259ef0"

def old_controls():
    raw=Path("parent.zip").read_bytes()
    assert len(raw)==3083522 and hashlib.sha256(raw).hexdigest()==OLD_SHA
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        key=next(k for k in archive.namelist() if k.endswith("complete-movable-single-shoulder-coefficients.npz"))
        return np.load(io.BytesIO(archive.read(key)))["coef"]

class Basis:
    def __init__(self,nr,nmode):
        self.lo=A+.025*(B-A);self.hi=B-.025*(B-A)
        knots=np.r_[[self.lo]*6,np.linspace(self.lo,self.hi,nr)[1:-1],[self.hi]*6]
        self.sp=BSpline(knots,np.eye(len(knots)-6),5,extrapolate=False)
        self.k=np.arange(1,nmode+1);self.scale=1/(1+np.r_[0,self.k,self.k]**2/18)
        self.shape=(len(knots)-12,2*nmode+1,3)
    def radial(self,r,j):
        return np.nan_to_num(self.sp(r,nu=j)[:,3:-3])
    def angular(self,u,j):
        t=u[:,None]*self.k+j*np.pi/2
        return np.c_[np.full(len(u),float(j==0)),np.cos(t)*self.k**j,np.sin(t)*self.k**j]*self.scale
    def grid(self,r,u):
        rr=[self.radial(r,j) for j in range(3)];uu=[self.angular(u,j) for j in range(3)]
        return [(rr[m],uu[n]) for m,n in SHAPES]
    def path_tangent_matrix(self,r,u,slope):
        def row(a,b):return (a[:,:,None]*b[:,None,:]).reshape(len(r),-1)
        return row(self.radial(r,1),self.angular(u,0))+slope[:,None]*row(self.radial(r,0),self.angular(u,1))

def forward(block,co):
    return np.stack([np.einsum("ij,jkc,lk->ilc",r,co,u,optimize=True) for r,u in block],-2)
def transpose(block,l):
    return sum(np.einsum("ij,ilc,lk->jkc",r,l[...,j,:],u,optimize=True) for j,(r,u) in enumerate(block)).ravel()

OLD=Basis(12,6);NEW=Basis(23,10)

class World:
    def __init__(self,old):
        self.old=old.reshape(OLD.shape)
    def eval(self,r,u,new):
        return seed.field(r[:,None],u[None,:],SPEC)+forward(OLD.grid(r,u),self.old)+forward(NEW.grid(r,u),new.reshape(NEW.shape))
    def grid(self,r,u):
        return seed.field(r[:,None],u[None,:],SPEC)+forward(OLD.grid(r,u),self.old),NEW.grid(r,u)

def candidates(world,new,edges,u,shifts,quadrature):
    # Positive quadrature along actual smooth material segments. All endpoint indices wrap on S^1.
    x,w=roots_legendre(quadrature);x=(1+x)/2;w=w/2
    dr=np.diff(edges);du=2*np.pi/len(u)
    costs=np.zeros((len(dr),len(u),len(shifts)))
    for j,k in enumerate(shifts):
        slope=k*du/dr
        for t,g in zip(x,w):
            r=edges[:-1]+t*dr; angles=u+t*k*du
            W=world.eval(r,angles,new)
            speed=np.linalg.norm(W[...,1,:]+slope[:,None,None]*W[...,2,:],axis=-1)
            costs[...,j]+=g*dr[:,None]*speed
    # Compute all source-to-best-terminal shortest broken paths across the full radial range.
    future=np.zeros(len(u));choices=[]
    ids=np.arange(len(u))[:,None]
    ends=(ids+shifts[None,:])%len(u)
    for row in costs[::-1]:
        all_costs=row+future[ends]
        ix=np.argmin(all_costs,axis=1);choices.append(shifts[ix]);future=np.min(all_costs,axis=1)
    choices=np.array(choices[::-1])
    starts=np.arange(len(u))
    indexes=[starts.copy()]
    for jumps in choices:indexes.append(indexes[-1]+jumps[indexes[-1]%len(u)])
    return u[0]+np.array(indexes).T*du,future

class Paths:
    def __init__(self,world,edges,labels,nq):
        x,w=roots_legendre(nq);x=(x+1)/2;w=w/2
        dr=np.diff(edges)
        ds=np.diff(labels,axis=1)
        rr=np.broadcast_to(edges[:-1][None,:,None]+x*dr[None,:,None],(len(labels),len(dr),nq))
        uu=labels[:,:-1,None]+ds[...,None]*x
        slope=np.broadcast_to((ds/dr)[...,None],rr.shape)
        self.mass=np.broadcast_to(dr[None,:,None]*w,rr.shape).reshape(len(labels),-1)
        r,u,v=rr.ravel(),uu.ravel(),slope.ravel()
        W=seed.field(r,u,SPEC)
        self.base=W[:,1]+v[:,None]*W[:,2]+OLD.path_tangent_matrix(r,u,v)@world.old.reshape(-1,3)
        self.M=NEW.path_tangent_matrix(r,u,v)
        self.labels=labels
    def values(self,new,weights):
        vel=self.base+self.M@new.reshape(-1,3)
        speed=np.linalg.norm(vel,axis=1)
        length=(self.mass*speed.reshape(self.mass.shape)).sum(axis=1)
        fac=np.sqrt(weights/len(length))
        residual=fac*np.minimum(0.,length-8.)
        loc=self.mass.ravel()[:,None]*vel/np.maximum(speed[:,None],1e-12)
        pos=loc.reshape((*self.mass.shape,3));mb=self.M.reshape((*self.mass.shape,-1))
        jac=np.einsum("nqm,nqc->nmc",mb,pos,optimize=True).reshape(len(length),-1)
        return residual,fac*(length<8.)[:,None]*jac,length

class Layout:
    def __init__(self,world,nr,nu,jitter,hardnu,hardnv,phases):
        q=np.linspace(0,1,nr);q[1:-1]+=jitter*np.sin(np.arange(1,nr-1)*1.61)/nr
        self.r=A+(B-A)*q;self.u=(np.arange(nu)+jitter)*2*np.pi/nu
        self.base,self.block=world.grid(self.r,self.u)
        self.guide=np.broadcast_to(self.r[:,None],(nr,nu))
        self.hard=[parent.hard_sites(hardnu,hardnv,t) for t in phases]
        self.w=np.zeros(nr);dr=np.diff(self.r);self.w[:-1]+=dr/2;self.w[1:]+=dr/2
    def build(self,new,paths):
        W=self.base+forward(self.block,new.reshape(NEW.shape))
        m=CommonMetricResidual(W,1,self.w)
        gs=[]
        for j,(hx,hn) in enumerate(self.hard):
            gs.append(CompleteGeometryResidual(W,self.guide,hx,hn,radius=1.,outward_sign=1,
                      diameter_limit=10. if j==0 else None,weights=dict(focal=2.,pencil=.1,rank=.07,ordinary=7.,opposite=8.,diameter=7.)))
        residual,path_jac,lengths=paths.values(new,2.)
        mf=2.;gf=(2/len(gs))**.5
        parts=[mf*m.residual().ravel(),residual]+[gf*g.residual() for g in gs]
        cuts=np.r_[0,np.cumsum(list(map(len,parts)))]
        rr=np.concatenate(parts)
        def jvp(d):
            dW=forward(self.block,d.reshape(NEW.shape))
            return np.concatenate([mf*m.jvp(dW).ravel(),path_jac@d]+[gf*g.jvp(dW) for g in gs])
        def vjp(y):
            l=m.vjp(mf*y[:cuts[1]].reshape(m.residual().shape))
            for j,g in enumerate(gs):
                l+=g.vjp(gf*y[cuts[j+2]:cuts[j+3]])[0]
            return transpose(self.block,l)+path_jac.T@y[cuts[1]:cuts[2]]
        eig=np.linalg.eigvalsh(m.B)
        rec=dict(cost=float(rr@rr/2),gram_max=float(abs(eig).max()),gram_rms=float(np.mean(eig**2)**.5),
            minimum_true_test_path=float(lengths.min()),mean_test_path=float(lengths.mean()),
            max_abs_k=gs[0].records["max_abs_k"],rank=gs[0].records["minimum_actual_gram_eigenvalue"],
            ordinary=max(max(g.records["ordinary_-1"],g.records["ordinary_1"]) for g in gs),
            opposite=max(max(g.records["opposite_-1"],g.records["opposite_1"]) for g in gs),
            point_D=gs[0].records["point_D"],inside_D=gs[0].records["inside_ball_D"])
        return rr,LinearOperator((len(rr),new.size),matvec=jvp,rmatvec=vjp,dtype=float),rec,W

def main(out):
    out.mkdir(parents=True,exist_ok=True);start=time.perf_counter()
    old=old_controls();world=World(old);new=np.zeros(np.prod(NEW.shape))
    train=Layout(world,38,56,0.,32,8,[0.,.9,seed.end])
    held=Layout(world,65,107,.32,51,10,[0.,.46,1.45,2.49,seed.end])
    edges=np.linspace(A,B,19); angles=np.arange(48)*2*np.pi/48
    oldpaths=[];history=[];check=None
    for epoch in range(3):
        labels,prices=candidates(world,new,edges,angles,np.arange(-5,6),4)
        oldpaths.extend(labels[::2]);paths=Paths(world,edges,np.array(oldpaths),8)
        base_len=paths.values(new,1.)[2]
        for k in range(5):
            rr,J,stats,W=train.build(new,paths)
            if check is None:
                rng=np.random.default_rng(637879)
                d=rng.normal(size=new.size);d/=np.linalg.norm(d)
                y=rng.normal(size=len(rr));check=abs(y@J.matvec(d)-J.rmatvec(y)@d)/max(1,abs(y@J.matvec(d)))
                assert check<1e-8,check
            ans=lsmr(J,-rr,damp=.055 if epoch==0 else .04,atol=3e-4,btol=3e-4,maxiter=44)
            d=ans[0]
            displacement=forward(train.block,d.reshape(NEW.shape))[...,0,:]
            norm=np.max(np.linalg.norm(displacement,axis=-1))
            d*=min(1.,.23/max(norm,1e-15))
            accept=None
            for scale in [1.,.55,.3,.16,.08,.04]:
                trial=new+scale*d
                r1,J1,st,W1=train.build(trial,paths)
                if r1@r1 < rr@rr*(1-1e-8):
                    accept=scale;new=trial;break
            history.append(dict(epoch=epoch,k=k,alpha=accept,iterations=ans[2],baseline=stats))
            if accept is None:break
        hc=np.linspace(A,B,24);hu=(np.arange(69)+.31)*2*np.pi/69
        lab,pr=candidates(world,new,hc,hu,np.arange(-7,8),5)
        hp=Paths(world,hc,lab[np.argsort(pr)[:18]],12)
        _,_,st,W=held.build(new,hp)
        print("NEW_TRUE_SHORTEST_PATHS_AND_HELD_ANNULUS",epoch,json.dumps(st),flush=True)
        history.append(dict(epoch=epoch,held=st,old_paths_minimum_at_entry=float(base_len.min())))
        np.savez_compressed(out/("held-world-and-new-paths-%d.npz"%epoch),r=held.r,u=held.u,six=W,new_controls=new,old_controls=old,
            source_edges=edges,source_paths=oldpaths,held_edges=hc,held_paths=lab,finite_path_prices=pr,retained_angles=angles)
    summary=dict(seconds=time.perf_counter()-start,adjoint_relative=check,variables=new.size,history=history)
    (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("FULL_RING_PATH_COUPLED_RETURN",json.dumps(summary))
if __name__=="__main__":main(Path(sys.argv[1]))
