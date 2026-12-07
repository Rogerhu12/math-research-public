"""Complete Cartesian open-clock Jacobian without assembled spatial matrices.

The forward and transpose act on the actual six jets. Curvature positive-part
rows and centered-radius rows remain in every evaluation. No inactive field,
spatial point, phase, or off-diagonal Gram equation is dropped.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import time
import numpy as np
from scipy.sparse.linalg import LinearOperator, lsmr
from larger_r1330_cartesian_basis import v
from larger_r1330_open_world import Open
from larger_r1330_metric_projection import ReducedDesign, check, assess

ORDER=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

class JetMap:
    def __init__(self,basis,t,q):
        self.b=basis
        self.t,self.q=t,q
        self.R,self.A=basis.tables(t,q)
        self.nt,self.nq=len(t),len(q)
    def apply(self,z):
        b=self.b
        c=(np.asarray(z).reshape(3,-1)*b.scale).reshape(3,b.radials,b.modes)
        return np.stack([np.stack([self.R[a]@c[k]@self.A[k][d].T
                         for k in range(3)],axis=-1) for a,d in ORDER])
    def transpose(self,fields):
        fields=np.asarray(fields)
        single=fields.ndim==4
        if single:fields=fields[...,None]
        k=fields.shape[-1]
        b=self.b
        result=np.zeros((3,b.radials,b.modes,k))
        for axis in range(3):
            for j,(a,d) in enumerate(ORDER):
                result[axis]+=np.einsum('ti,tqk,qj->ijk',self.R[a],
                                       fields[j,:,:,axis],self.A[axis][d],optimize=True)
        result=result.reshape(3,-1,k)*b.scale[None,:,None]
        result=result.reshape(b.size,k)
        return result[:,0] if single else result
    def local_cardinal(self,axis,ids):
        ii,jj=np.divmod(ids,self.nq)
        return np.stack([(self.R[a][ii,:,None]*self.A[axis][d][jj,None,:])
                          .reshape(len(ids),-1)*self.b.scale for a,d in ORDER])

class WorldJacobian:
    def __init__(self,model,parameters,weights,geometry):
        self.model=model
        self.even=JetMap(model.b,model.t,model.u)
        self.odd=JetMap(model.o,model.t,model.u)
        self.n,self.nx=model.n,model.nx
        self.shape=(6*model.n*len(model.hs),3*model.nx)
        self.functionals=[]
        self.time_coefficients=[]
        kw,rw,Klim,Rlim=geometry
        Np=self.n
        W=model.W[model.ii,model.jj]
        for it,X,*_,ce,si in model.states(parameters):
            Z=X[:,model.ii,model.jj]
            I,B,N,gamma=v.local_matrices(Z,W)
            invcl=np.linalg.inv(np.linalg.cholesky(I))
            curv,eigen=np.linalg.eigh(invcl@B@invcl.swapaxes(-1,-2))
            vv=invcl.swapaxes(-1,-2)@eigen
            L=np.zeros((6,6,Np,3))
            T,U=Z[1:3]
            for row,(a,b) in enumerate(((0,0),(0,1),(1,1))):
                c0=W[:,0,a]*W[:,0,b]
                c1=W[:,0,a]*W[:,1,b]+W[:,1,a]*W[:,0,b]
                c2=W[:,1,a]*W[:,1,b]
                weight=weights[it]*(np.sqrt(2) if row==1 else 1.)
                L[row,1]=(2*c0[:,None]*T+c1[:,None]*U)*weight[:,None]
                L[row,2]=(c1[:,None]*T+2*c2[:,None]*U)*weight[:,None]
            for j in range(2):
                vector=(W@vv[:,:,j,None])[...,0]
                c=np.stack((vector[:,0]**2,2*vector[:,0]*vector[:,1],
                            vector[:,1]**2),axis=1)
                kap=curv[:,j]
                weight=kw*np.sign(kap)*(abs(kap)>Klim)
                L[3+j,1]=(-np.sum(c*gamma[:,:,0],axis=1)[:,None]*N
                           -kap[:,None]*(2*c[:,0,None]*T+c[:,1,None]*U))
                L[3+j,2]=(-np.sum(c*gamma[:,:,1],axis=1)[:,None]*N
                           -kap[:,None]*(c[:,1,None]*T+2*c[:,2,None]*U))
                for l in range(3):L[3+j,3+l]=c[:,l,None]*N
                L[3+j]*=weight[None,:,None]
            radius=np.linalg.norm(Z[0],axis=1)
            L[5,0]=Z[0]*(rw*(radius>Rlim)/np.maximum(radius,1e-300))[:,None]
            self.functionals.append(L)
            self.time_coefficients.append((ce,si))
    def forward(self,controls):
        A,B,C=np.split(np.asarray(controls).ravel(),3)
        ja,jb,jc=self.even.apply(A),self.even.apply(B),self.odd.apply(C)
        pieces=[]
        for L,(ce,si) in zip(self.functionals,self.time_coefficients):
            y=(ja+ce*jb+si*jc).reshape(6,self.n,3)
            pieces.append(np.einsum('rjnc,jnc->rn',L,y,optimize=True).ravel())
        return np.concatenate(pieces)
    def transpose_matrix(self,values):
        values=np.asarray(values)
        single=values.ndim==1
        if single:values=values[:,None]
        width=values.shape[1]
        values=values.reshape(len(self.functionals),6,self.n,width)
        a=np.zeros((6,self.n,3,width));b=np.zeros_like(a);c=np.zeros_like(a)
        for L,(ce,si),val in zip(self.functionals,self.time_coefficients,values):
            z=np.einsum('rjnc,rnk->jnck',L,val,optimize=True)
            a+=z;b+=ce*z;c+=si*z
        shape=(6,self.even.nt,self.even.nq,3,width)
        out=np.concatenate((self.even.transpose(a.reshape(shape)),
                            self.even.transpose(b.reshape(shape)),
                            self.odd.transpose(c.reshape(shape))),axis=0)
        return out[:,0] if single else out
    def transpose(self,values):
        return self.transpose_matrix(np.asarray(values).ravel())
    def diagonal(self,chunk=192):
        # Exact sum of squares of every original Jacobian column, in small blocks.
        result=np.zeros((3,self.nx))
        axes_size=self.nx//3
        for L,(ce,si) in zip(self.functionals,self.time_coefficients):
            for ids0 in range(0,self.n,chunk):
                ids=np.arange(ids0,min(self.n,ids0+chunk))
                for axis in range(3):
                    block=slice(axis*axes_size,(axis+1)*axes_size)
                    for which,jetmap in enumerate((self.even,self.odd)):
                        cardinal=jetmap.local_cardinal(axis,ids)
                        J=np.einsum('rjn,jnc->rnc',L[:,:,ids,axis],
                                    cardinal,optimize=True)
                        d=np.sum(J*J,axis=(0,1))
                        if which==0:
                            result[0,block]+=d;result[1,block]+=ce*ce*d
                        else:result[2,block]+=si*si*d
        return result.ravel()

class ReducedFree(ReducedDesign):
    def fit(self,world,jacobian=False):
        # The target column matrix is fixed in this particular co-moving model.
        residual,parameters,minimum,_,_=super().fit(world,False)
        if not jacobian:return residual,parameters,minimum,None,None
        raw=WorldJacobian(self.model,parameters,self.weights,self.geometry)
        op=LinearOperator(raw.shape,matvec=lambda z:self.project(raw.forward(z)),
                          rmatvec=lambda z:raw.transpose(self.project(z)),dtype=float)
        diagonal=raw.diagonal()
        for rows,factor in zip(self.rows,self.factors):
            for start in range(0,factor.Q.shape[1],8):
                q=factor.Q[:,start:start+8]
                values=np.zeros((raw.shape[0],q.shape[1]))
                values[rows]=q
                correction=raw.transpose_matrix(values)
                diagonal-=np.sum(correction*correction,axis=1)
        floor=max(1e-14,1e-13*float(diagonal.max()))
        scale=1/np.sqrt(np.maximum(diagonal,floor))
        return residual,parameters,minimum,op,scale

def original_comparison(model,world,geometry):
    parameters=np.zeros(model.size);parameters[:len(world)]=world
    weights=np.ones((len(model.hs),model.n))
    mf=WorldJacobian(model,parameters,weights,geometry)
    # Only used by --compare-small, at the explicit small diagnostic grid.
    model.sh=[b.cardinal(model.t,model.u,model.ii,model.jj) for b in (model.b,model.o)]
    _,_,_,matrix=model.evaluate(parameters,True,weights,geometry)
    matrix=matrix[:,:len(world)]
    rng=np.random.default_rng(20261207)
    x=rng.normal(size=len(world));y=rng.normal(size=matrix.shape[0])
    result=dict(forward=float(np.linalg.norm(mf.forward(x)-matrix@x)
                     /max(1.,np.linalg.norm(matrix@x))),
                transpose=float(np.linalg.norm(mf.transpose(y)-matrix.T@y)
                     /max(1.,np.linalg.norm(matrix.T@y))),
                diagonal=float(np.max(abs(mf.diagonal()
                      -np.asarray(matrix.power(2).sum(axis=0)).ravel())
                      /np.maximum(1.,np.asarray(matrix.power(2).sum(axis=0)).ravel()))))
    del model.sh,matrix
    print(json.dumps(dict(matrixFreeOriginalComparison=result)),flush=True)
    if max(result.values())>1e-10:raise ArithmeticError(result)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('grid',type=Path);p.add_argument('--test',type=Path)
    p.add_argument('--modes',type=int,default=4)
    p.add_argument('--metric',type=int,default=22)
    p.add_argument('--harm',type=int,default=2)
    p.add_argument('--T',type=int,default=7)
    p.add_argument('--skip',type=int,default=3)
    p.add_argument('--qskip',type=int,default=2)
    p.add_argument('--steps',type=int,default=3)
    p.add_argument('--lsmr',type=int,default=300)
    p.add_argument('--prior',type=Path)
    p.add_argument('--compare-small',action='store_true')
    p.add_argument('--design-curvature',type=float,default=3.892)
    p.add_argument('--design-diameter',type=float,default=2.572)
    p.add_argument('--curvature-target',type=float,default=3.89)
    p.add_argument('--curvature-weight',type=float,default=.075)
    p.add_argument('--radius-target',type=float,default=1.286)
    p.add_argument('--peak-growth',type=float,default=1.001)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    design=(args.modes,0,args.metric,args.harm)
    model=Open(args.grid,*design,args.T,args.skip,args.qskip,False)
    audit=Open(args.test or args.grid,*design,max(9,args.T+2),2,1,False)
    world=np.zeros(3*model.nx)
    if args.prior:
        with np.load(args.prior,allow_pickle=False) as state:
            world[:]=state['controls'][:len(world)]
    geom=(args.curvature_weight,1.5,args.curvature_target,args.radius_target)
    if args.compare_small:original_comparison(model,world,geom)
    reduced=ReducedFree(model,geometry=geom)
    full=check(reduced,world)
    baseline,_=assess(audit,full,geom)
    print(json.dumps(dict(initialMetricEliminated=baseline)),flush=True)
    damping=.003;records=[]
    for iteration in range(args.steps):
        start=time.monotonic()
        residual,full,minimum,op,scale=reduced.fit(world,True)
        scaled=LinearOperator(op.shape,matvec=lambda y:op@(scale*y),
                              rmatvec=lambda y:scale*op.rmatvec(y),dtype=float)
        objective=float(residual@residual);accepted=False
        for attempt in range(6):
            solve=lsmr(scaled,-residual,damp=np.sqrt(damping),
                       atol=2e-10,btol=2e-10,maxiter=args.lsmr)
            trial=world+scale*solve[0]
            try:
                rr,ff,mm,_,_=reduced.fit(trial)
                report,_=assess(audit,ff,geom)
                safe=(report['Cmax']<=max(args.design_curvature,baseline['Cmax']+1e-5)
                      and report['Dmax']<=max(args.design_diameter,baseline['Dmax']+1e-5)
                      and report['peak']<=baseline['peak']*args.peak_growth)
                new_objective=float(rr@rr)
                print(json.dumps(dict(trial=attempt,objective=new_objective,
                                      previousObjective=objective,audit=report,
                                      acceptedByTemporaryDesignGuard=bool(safe))),flush=True)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError):
                safe=False
            if safe and new_objective<objective:
                world,full,minimum=trial,ff,mm
                baseline=report;damping=max(1e-8,damping*.6);accepted=True
                break
            damping*=4
        record=dict(iteration=iteration,accepted=accepted,
                    elapsed=time.monotonic()-start,damping=damping,
                    lsmrStop=int(solve[1]),lsmrIterations=int(solve[2]),
                    metricPositiveLower=minimum,audit=baseline)
        records.append(record);print(json.dumps(record),flush=True)
        args.out.parent.mkdir(parents=True,exist_ok=True)
        np.savez_compressed(args.out,controls=full,design=design,
                            audit=json.dumps(records),
                            metric_design_not_fixed_metric_refinement=True)
        if not accepted:break

if __name__=='__main__':main()
