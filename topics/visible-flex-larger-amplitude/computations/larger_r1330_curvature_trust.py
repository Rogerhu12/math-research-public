"""A curvature-change trust operator for complete R1330 Cartesian design.

This controls the full symmetric variation of the physical shape operator,
including its off-diagonal component. Its zero right-hand side regularizes
a nonlinear substep; it is not a replacement for actual geometry checks.
"""
import argparse,json,time
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from larger_r1330_cartesian_basis import v
from larger_r1330_open_world import Open
from larger_r1330_metric_projection import assess,check
from larger_r1330_matrix_free import JetMap,WorldJacobian,ReducedFree

class CurvatureChange(WorldJacobian):
    def __init__(self,model,parameters):
        self.model=model;self.n,self.nx=model.n,model.nx
        self.even=JetMap(model.b,model.t,model.u)
        self.odd=JetMap(model.o,model.t,model.u)
        self.shape=(3*self.n*len(model.hs),3*self.nx)
        self.functionals=[];self.time_coefficients=[];self.frames=[]
        W=model.W[model.ii,model.jj]
        for _,X,*_,ce,si in model.states(parameters):
            Z=X[:,model.ii,model.jj]
            I,B,N,gamma=v.local_matrices(Z,W)
            cl=np.linalg.inv(np.linalg.cholesky(I))
            k,ev=np.linalg.eigh(cl@B@cl.swapaxes(-1,-2))
            frame=cl.swapaxes(-1,-2)@ev
            raw=W@frame
            L=np.zeros((3,6,self.n,3));T,U=Z[1:3]
            for row,(a,b) in enumerate(((0,0),(0,1),(1,1))):
                c=np.stack((raw[:,0,a]*raw[:,0,b],
                            raw[:,0,a]*raw[:,1,b]+raw[:,1,a]*raw[:,0,b],
                            raw[:,1,a]*raw[:,1,b]),axis=1)
                kap=.5*(k[:,a]+k[:,b])
                L[row,1]=-np.sum(c*gamma[:,:,0],axis=1)[:,None]*N-kap[:,None]*(2*c[:,0,None]*T+c[:,1,None]*U)
                L[row,2]=-np.sum(c*gamma[:,:,1],axis=1)[:,None]*N-kap[:,None]*(c[:,1,None]*T+2*c[:,2,None]*U)
                for j in range(3):L[row,j+3]=c[:,j,None]*N
                if row==1:L[row]*=np.sqrt(2)
            self.functionals.append(L);self.time_coefficients.append((ce,si))
            self.frames.append(frame)
    def transpose_matrix(self,values):
        values=np.asarray(values);single=values.ndim==1
        if single:values=values[:,None]
        width=values.shape[1]
        values=values.reshape(len(self.functionals),3,self.n,width)
        a=np.zeros((6,self.n,3,width));b=np.zeros_like(a);c=np.zeros_like(a)
        for L,(ce,si),val in zip(self.functionals,self.time_coefficients,values):
            z=np.einsum('rjnc,rnk->jnck',L,val,optimize=True)
            a+=z;b+=ce*z;c+=si*z
        sh=(6,self.even.nt,self.even.nq,3,width)
        out=np.concatenate((self.even.transpose(a.reshape(sh)),self.even.transpose(b.reshape(sh)),self.odd.transpose(c.reshape(sh))),axis=0)
        return out[:,0] if single else out
    def nonlinear_in_fixed_frame(self,parameters):
        rows=[];m=self.model;W=m.W[m.ii,m.jj]
        for (it,X,*_),frame in zip(m.states(parameters),self.frames):
            I,B,*_=v.local_matrices(X[:,m.ii,m.jj],W)
            I=frame.swapaxes(-1,-2)@I@frame
            B=frame.swapaxes(-1,-2)@B@frame
            e,Q=np.linalg.eigh(I)
            inv=(Q/np.sqrt(e)[:,None,:])@Q.swapaxes(-1,-2)
            S=inv@B@inv
            rows.append(np.stack((S[:,0,0],np.sqrt(2)*S[:,0,1],S[:,1,1])).ravel())
        return np.concatenate(rows)

def check_change(model,world):
    p=np.zeros(model.size);p[:len(world)]=world
    op=CurvatureChange(model,p)
    rng=np.random.default_rng(31337)
    d=rng.normal(size=len(world))
    d/=max(1.,np.linalg.norm(op.forward(d)))
    exact=op.forward(d);errors=[]
    for h in (1e-4,3e-5,1e-5):
        plus=p.copy();minus=p.copy()
        plus[:len(world)]+=h*d;minus[:len(world)]-=h*d
        fd=(op.nonlinear_in_fixed_frame(plus)-op.nonlinear_in_fixed_frame(minus))/(2*h)
        errors.append(float(np.linalg.norm(fd-exact)/max(1.,np.linalg.norm(exact))))
    y=rng.normal(size=len(exact))
    left=float(y@exact);right=float(d@op.transpose(y))
    adj=abs(left-right)/max(1.,abs(left),abs(right))
    print(json.dumps(dict(physicalCurvatureChangeCheck=dict(directional=errors,adjoint=adj))),flush=True)
    if min(errors)>2e-6 or adj>2e-11:raise ArithmeticError((errors,adj))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('grid',type=Path);p.add_argument('--test',type=Path)
    p.add_argument('--modes',type=int,default=4);p.add_argument('--metric',type=int,default=22)
    p.add_argument('--harm',type=int,default=2);p.add_argument('--T',type=int,default=7)
    p.add_argument('--skip',type=int,default=3);p.add_argument('--qskip',type=int,default=2)
    p.add_argument('--steps',type=int,default=3);p.add_argument('--lsmr',type=int,default=180)
    p.add_argument('--trust-curvature',type=float,default=.01)
    p.add_argument('--design-curvature',type=float,default=4.15)
    p.add_argument('--design-diameter',type=float,default=2.60)
    p.add_argument('--peak-growth',type=float,default=1.05)
    p.add_argument('--curvature-target',type=float,default=3.89)
    p.add_argument('--curvature-weight',type=float,default=.05)
    p.add_argument('--radius-target',type=float,default=1.286)
    p.add_argument('--radius-weight',type=float,default=1.5)
    p.add_argument('--prior',type=Path);p.add_argument('--check',action='store_true')
    p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    design=(a.modes,0,a.metric,a.harm)
    m=Open(a.grid,*design,a.T,a.skip,a.qskip,False,fixed_metric_joins=True)
    audit=Open(a.test or a.grid,*design,max(9,a.T+2),2,1,False,fixed_metric_joins=True)
    world=np.zeros(3*m.nx)
    if a.prior:
        with np.load(a.prior,allow_pickle=False) as z:
            old_modes,old_ref,_,_=map(int,z['design'])
            if old_ref!=0 or old_modes>a.modes:
                raise ValueError('Only exact angular zero extension is supported here')
            old_size=3*m.b.radials*old_modes
            original=z['controls'][:3*old_size].reshape(3,3,m.b.radials,old_modes)
            world.reshape(3,3,m.b.radials,a.modes)[...,:old_modes]=original
    if a.check:check_change(m,world)
    geometry=(a.curvature_weight,a.radius_weight,a.curvature_target,a.radius_target)
    reduced=ReducedFree(m,geometry=geometry)
    if a.check:check(reduced,world)
    _,full,_,_,_=reduced.fit(world)
    baseline,_=assess(audit,full,geometry)
    print(json.dumps(dict(initial=baseline,temporaryDesignGuard=dict(curvature=a.design_curvature,diameter=a.design_diameter))),flush=True)
    damping=.003;records=[]
    for it in range(a.steps):
        start=time.monotonic()
        residual,full,minimum,op,oldscale=reduced.fit(world,True)
        curv=CurvatureChange(m,full)
        beta=a.trust_curvature
        diag=1/oldscale**2+beta**2*curv.diagonal()
        scale=1/np.sqrt(np.maximum(diag,1e-13*diag.max()))
        nr=len(residual)
        shape=(nr+curv.shape[0],len(world))
        aug=LinearOperator(shape,matvec=lambda z:np.r_[op@(scale*z),beta*curv.forward(scale*z)],
            rmatvec=lambda z:scale*(op.rmatvec(z[:nr])+beta*curv.transpose(z[nr:])),dtype=float)
        rhs=np.r_[-residual,np.zeros(curv.shape[0])]
        objective=float(residual@residual);accepted=False
        for attempt in range(7):
            solve=lsmr(aug,rhs,damp=np.sqrt(damping),atol=1e-9,btol=1e-9,maxiter=a.lsmr)
            change=scale*solve[0]
            for fraction in (1.,.4,.15):
                trial=world+fraction*change
                try:
                    rr,ff,mm,_,_=reduced.fit(trial)
                    report,_=assess(audit,ff,geometry);value=float(rr@rr)
                    safe=(report['Cmax']<=max(a.design_curvature,baseline['Cmax'])
                          and report['Dmax']<=max(a.design_diameter,baseline['Dmax'])
                          and report['peak']<=baseline['peak']*a.peak_growth)
                    print(json.dumps(dict(iteration=it,attempt=attempt,fraction=fraction,objective=value,
                        oldObjective=objective,audit=report,temporaryGuard=bool(safe))),flush=True)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError):safe=False
                if safe and value<objective:
                    world,full,minimum=trial,ff,mm;baseline=report
                    damping=max(1e-8,.65*damping);accepted=True;break
            if accepted:break
            damping*=4
        records.append(dict(iteration=it,accepted=accepted,elapsed=time.monotonic()-start,
                            damping=damping,lsmrIterations=int(solve[2]),audit=baseline))
        a.out.parent.mkdir(parents=True,exist_ok=True)
        np.savez_compressed(a.out,controls=full,design=design,audit=json.dumps(records),
                            metric_design_not_fixed_metric_refinement=True,
                            temporary_geometry_guard=True)
        print(json.dumps(records[-1]),flush=True)
        if not accepted:break

if __name__=='__main__':main()
