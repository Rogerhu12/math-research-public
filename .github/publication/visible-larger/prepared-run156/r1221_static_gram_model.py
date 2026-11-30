#!/usr/bin/env python3
"""Run156 static full-Cartesian annular solve and one frozen rotational metric.
No position window, surrogate surface, preflight, or modified old run is used.
All training, doubled checks, rejected steps, and full budgets are original.
"""
from __future__ import annotations
import math
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix,hstack
from scipy.sparse.linalg import LinearOperator,lsmr
from numpy.polynomial.legendre import leggauss
import r1221_run156_seed as seed

SQRT2=math.sqrt(2.)

class StripeBasis:
    def __init__(self,order,intervals):
        self.order=int(order);self.intervals=int(intervals)
        self.lo,self.hi=seed.FLAT,seed.ACTIVE_END
        self.knots=np.r_[np.repeat(self.lo,4),
            np.linspace(self.lo,self.hi,self.intervals+1)[1:-1],np.repeat(self.hi,4)]
        self.nb=len(self.knots)-4
        self.nf=2*self.order+1
        self.size=self.nb*self.nf
        self.spline=BSpline(self.knots,np.eye(self.nb),3,extrapolate=False)
    def radial(self,w,derivative=0):
        w=np.asarray(w,float);span=self.hi-self.lo
        x=np.clip((w-self.lo)/span,0,1)
        inside=((w>self.lo)&(w<self.hi)).astype(float)
        e=64*(x**3-3*x**4+3*x**5-x**6)*inside
        ep=64*(3*x*x-12*x**3+15*x**4-6*x**5)*inside/span
        epp=64*(6*x-36*x*x+60*x**3-30*x**4)*inside/span**2
        ww=np.clip(w,self.lo,self.hi)
        s0=self.spline(ww,nu=0)
        if derivative==0:return csr_matrix(e[:,None]*s0)
        s1=self.spline(ww,nu=1)
        if derivative==1:return csr_matrix(ep[:,None]*s0+e[:,None]*s1)
        s2=self.spline(ww,nu=2)
        return csr_matrix(epp[:,None]*s0+2*ep[:,None]*s1+e[:,None]*s2)
    def matrices(self,q,w,second=True):
        q=np.asarray(q,float).ravel();w=np.asarray(w,float).ravel()
        r0=self.radial(w,0);r1=self.radial(w,1)
        r2=self.radial(w,2) if second else None
        fourier=[np.ones_like(q)];fq=[np.zeros_like(q)];fqq=[np.zeros_like(q)]
        for k in range(1,self.order+1):
            co,si=np.cos(k*q),np.sin(k*q)
            fourier.extend((co,si));fq.extend((-k*si,k*co))
            fqq.extend((-k*k*co,-k*k*si))
        def tensor(radial,values):
            return hstack([radial.multiply(v[:,None]) for v in values],format='csr')
        ans=[tensor(r0,fourier),tensor(r0,fq),tensor(r1,fourier)]
        if second:ans += [tensor(r0,fqq),tensor(r1,fq),tensor(r2,fourier)]
        return ans

class Field:
    def __init__(self,basis,coeff=None):
        self.basis=basis
        self.coeff=np.zeros((basis.size,3)) if coeff is None else np.asarray(coeff,float).copy()
    def prolonged(self,basis):
        # This is only the initialization of the next full approximation space.
        w=np.unique(np.r_[np.linspace(seed.FLAT,seed.ACTIVE_END,8*max(self.basis.nb,basis.nb)+1),
                         self.basis.knots,basis.knots])
        old=self.basis.radial(w).toarray();new=basis.radial(w).toarray()
        c0=self.coeff.reshape(self.basis.nf,self.basis.nb,3)
        c1=np.zeros((basis.nf,basis.nb,3))
        for i in range(min(self.basis.nf,basis.nf)):
            c1[i]=np.linalg.lstsq(new,old@c0[i],rcond=1e-13)[0]
        out=Field(basis,c1.reshape(-1,3))
        return out

class FixedGrid:
    def __init__(self,basis,q,w,second=True):
        self.q,self.w=np.broadcast_arrays(np.asarray(q,float),np.asarray(w,float))
        self.q=self.q.ravel();self.w=self.w.ravel()
        self.base=tuple(np.asarray(x).reshape(-1,3) for x in seed.seed_jet(self.q,self.w))
        self.mats=basis.matrices(self.q,self.w,second)
    def evaluate(self,coeff):
        return tuple(self.base[i]+m@coeff for i,m in enumerate(self.mats))

def sample_grid(order,intervals,doubled=False):
    nq=max(48,4*order+8)*(2 if doubled else 1)
    segments=[0,seed.FLAT,seed.H,seed.H+seed.EDGE,
        seed.H+seed.LARC-seed.EDGE,seed.H+seed.LARC,
        seed.ACTIVE_END,seed.W]
    radial=[]
    for lo,hi in zip(segments[:-1],segments[1:]):
        count=max(8,int(math.ceil((3*intervals+16)*(hi-lo)/seed.W)))
        count*=2 if doubled else 1
        radial.extend(np.linspace(lo,hi,count+1))
    # Keep every inherited grid point and add every true clock subinterval.
    for lo,hi in zip(seed.SCIENTIFIC_JOIN_STATIONS[:-1],seed.SCIENTIFIC_JOIN_STATIONS[1:]):
        if hi>lo:radial.extend(np.linspace(lo,hi,(16 if doubled else 8)+1))
    w=np.unique(np.asarray(radial,float))
    q=np.arange(nq)*2*math.pi/nq
    qq,ww=np.meshgrid(q,w,indexing='xy')
    return qq.ravel(),ww.ravel(),{"angular_nodes":nq,"radial_nodes":len(w),"points":len(qq.ravel())}

class Metric:
    def __init__(self,intervals=16,coeff=None):
        self.basis=StripeBasis(0,intervals)
        self.coeff=np.zeros((self.basis.nb,3)) if coeff is None else np.asarray(coeff,float).copy()
        self.frozen=False
    def angular_basis(self,w,m=None):
        w=np.asarray(w,float).ravel()
        result=(self.basis.radial(w) if m is None else m).copy()
        rows=np.repeat(np.arange(len(w)),np.diff(result.indptr))
        last=result.indices==result.shape[1]-1
        x=np.clip((self.basis.hi-w)/(self.basis.hi-self.basis.lo),0.,1.)
        result.data[last]*=x[rows[last]]
        return result
    def at(self,w,coeff=None):
        w=np.asarray(w,float).ravel()
        m=self.basis.radial(w)
        actual=self.coeff if coeff is None else coeff
        pars=m@actual
        pars[:,0]=self.angular_basis(w,m)@actual[:,0]
        eb,gb=seed.reference_metric(w)
        with np.errstate(over='ignore',invalid='ignore'):
            sqg=np.sqrt(gb)*np.exp(pars[:,0])
            sqe=np.sqrt(eb)*np.exp(pars[:,2])
            b=np.sqrt(eb)*pars[:,1]
        return sqg,sqe,b,np.sqrt(eb),m
    def pathlength(self,coeff=None):
        joins=np.unique(np.r_[0,seed.FLAT,self.basis.knots,seed.H,
            seed.H+seed.EDGE,seed.H+seed.LARC-seed.EDGE,seed.H+seed.LARC,
            seed.ACTIVE_END,seed.W,seed.SCIENTIFIC_JOIN_STATIONS])
        gx,gw=leggauss(48)
        w=np.concatenate([(b-a)*(gx+1)/2+a for a,b in zip(joins[:-1],joins[1:]) if b>a])
        weights=np.concatenate([(b-a)*gw/2 for a,b in zip(joins[:-1],joins[1:]) if b>a])
        _,sqe,_,_,m=self.at(w,coeff)
        value=float(np.dot(weights,sqe)+seed.CAP_R)
        derivative=np.asarray(m.T@(weights*sqe)).ravel()
        return value,derivative
    def freeze(self,path_goal=3.04):
        # This explicit scalar choice is part of initial metric design, BEFORE freezing.
        # It does not assert that any surface realizes the resulting metric.
        before,_=self.pathlength()
        if not np.isfinite(before):raise FloatingPointError("Nonfinite original metric before freeze")
        shift=0.
        if before<path_goal:
            original=self.coeff.copy()
            lo,hi=0.,1.
            def at(x):
                c=original.copy();c[:,2]+=x
                return self.pathlength(c)[0]
            while at(hi)<path_goal:
                hi*=2
                if hi>64:raise FloatingPointError("Positive metric path design overflow")
            for _ in range(64):
                mid=(lo+hi)/2
                if at(mid)<path_goal:lo=mid
                else:hi=mid
            shift=hi
            self.coeff[:,2]+=shift
        after,_=self.pathlength()
        if not np.isfinite(after) or not np.all(np.isfinite(self.coeff)):
            raise FloatingPointError("Nonfinite original target cannot be frozen")
        self.frozen=True;self.coeff.setflags(write=False)
        return {"before_freeze_pathlength":before,"explicit_prefreeze_log_E_bump":shift,
                "frozen_pathlength":after,"design_path_goal":path_goal,
                "metric_realization_claimed":False}

def spectral_metric(jets,metric,w):
    _,fq,fw,*_=jets
    sqg,sqe,b,_,_=metric.at(w)
    u=fq/sqg[:,None]
    v=(fw-b[:,None]*u)/sqe[:,None]
    a=np.einsum('ij,ij->i',u,u)-1
    c=np.einsum('ij,ij->i',v,v)-1
    off=np.einsum('ij,ij->i',u,v)
    trace=(a+c)/2;rad=np.sqrt(((a-c)/2)**2+off*off)
    norm=np.maximum(abs(trace+rad),abs(trace-rad))
    invalid=int(np.count_nonzero(~np.isfinite(norm)))
    k=int(np.argmax(np.where(np.isfinite(norm),norm,-np.inf))) if invalid<len(norm) else 0
    return {"maximum_relative_operator_error":float(norm[k]) if invalid==0 else None,
        "invalid_point_count":invalid,"finite":invalid==0,
        "worst_q":None,"worst_w":float(np.asarray(w).ravel()[k]),
        "frobenius_rms":float(np.sqrt(np.mean(a*a+2*off*off+c*c))),
        "point_count":len(norm)},norm

def local_geometry(jets):
    _,fq,fw,fqq,fqw,fww=jets
    normal=np.cross(fq,fw);area=np.linalg.norm(normal,axis=1)
    n=normal/np.maximum(area,1e-300)[:,None]
    g=np.einsum('ij,ij->i',fq,fq)
    e=np.einsum('ij,ij->i',fw,fw)
    f=np.einsum('ij,ij->i',fq,fw)
    det=e*g-f*f
    b11=np.einsum('ij,ij->i',n,fqq)
    b12=np.einsum('ij,ij->i',n,fqw)
    b22=np.einsum('ij,ij->i',n,fww)
    with np.errstate(divide='ignore',invalid='ignore',over='ignore'):
        tr=(e*b11+g*b22-2*f*b12)/det
        kk=(b11*b22-b12*b12)/det
        rad=np.sqrt(np.maximum(0,tr*tr/4-kk))
        curv=np.maximum(abs(tr/2+rad),abs(tr/2-rad))
    return n,{"max_abs_principal_curvature":float(np.max(curv)),
        "min_area":float(np.min(area)),
        "min_gram_determinant":float(np.min(det)),
        "finite":bool(np.all(np.isfinite(curv)) and np.all(np.isfinite(area)))}

class Problem:
    def __init__(self,field,metric,design,parameters):
        self.field,self.metric,self.design,self.parameters=field,metric,bool(design),parameters
        q,w,self.shape=sample_grid(field.basis.order,field.basis.intervals)
        self.grid=FixedGrid(field.basis,q,w,False)
        self.n=len(q);self.nc=field.basis.size;self.nm=metric.basis.nb if design else 0
        self.nvar=3*(self.nc+self.nm)
    def prepare(self,c,mc=None,weights=None):
        f,fq,fw=self.grid.evaluate(c)
        sqg,sqe,b,sqeb,m=self.metric.at(self.grid.w,mc)
        u=fq/sqg[:,None];v=(fw-b[:,None]*u)/sqe[:,None]
        uu=np.einsum('ij,ij->i',u,u);vv=np.einsum('ij,ij->i',v,v)
        uv=np.einsum('ij,ij->i',u,v)
        raw=np.stack((uu-1,SQRT2*uv,vv-1),axis=1)
        if weights is None:
            nn=np.linalg.norm(raw,axis=1)
            rms=max(float(np.sqrt(np.mean(nn*nn))),1e-14)
            weights=np.minimum(16.,np.sqrt(1+(nn/rms)**2))/math.sqrt(self.n)
        path,dp=self.metric.pathlength(mc)
        deficit=max(0.,self.parameters["design_path_goal"]-path) if self.design else 0.
        pw=self.parameters["design_path_residual_weight"]
        rr=np.r_[(weights[:,None]*raw).ravel(),pw*deficit]
        return {"r":rr,"raw":raw,"weights":weights,"u":u,"v":v,"uu":uu,
                "vv":vv,"uv":uv,"sqg":sqg,"sqe":sqe,"b":b,"sqeb":sqeb,
                "m":m,"ma":self.metric.angular_basis(self.grid.w,m),
                "path":path,"dp":dp,"deficit":deficit,
                "cost":float(np.dot(rr,rr)/2)}
    def linearization(self,context,damping):
        t=context;u,v=t["u"],t["v"];sg,se,b=t["sqg"],t["sqe"],t["b"]
        weights=t["weights"];m=t["m"];ma=t["ma"]
        bq,bw=self.grid.mats[1:3]
        ratio=b/se;kappa=t["sqeb"]/se
        aq=np.stack((2*u/sg[:,None],
            SQRT2*(v-u*ratio[:,None])/sg[:,None],
            -2*v*ratio[:,None]/sg[:,None]),axis=1)
        aw=np.stack((np.zeros_like(u),SQRT2*u/se[:,None],2*v/se[:,None]),axis=1)
        q2=bq.multiply(bq);w2=bw.multiply(bw);qw=bq.multiply(bw)
        blocks=np.zeros((self.nc+self.nm,3,3))
        ws=weights*weights
        for i in range(3):
            for j in range(i,3):
                val=(q2.T@(ws*np.sum(aq[:,:,i]*aq[:,:,j],axis=1))
                    +w2.T@(ws*np.sum(aw[:,:,i]*aw[:,:,j],axis=1))
                    +qw.T@(ws*np.sum(aq[:,:,i]*aw[:,:,j]+aw[:,:,i]*aq[:,:,j],axis=1)))
                blocks[:self.nc,i,j]=np.asarray(val).ravel()
                blocks[:self.nc,j,i]=blocks[:self.nc,i,j]
        if self.design:
            da=np.stack((-2*t["uu"],SQRT2*(-t["uv"]+ratio*t["uu"]),2*ratio*t["uv"]),axis=1)
            db=np.stack((np.zeros(self.n),-SQRT2*kappa*t["uu"],-2*kappa*t["uv"]),axis=1)
            dc=np.stack((np.zeros(self.n),-SQRT2*t["uv"],-2*t["vv"]),axis=1)
            dd=(da,db,dc);profile_bases=(ma,m,m)
            for i in range(3):
                for j in range(i,3):
                    products=profile_bases[i].multiply(profile_bases[j])
                    blocks[self.nc:,i,j]=np.asarray(products.T@(ws*np.sum(dd[i]*dd[j],axis=1))).ravel()
                    blocks[self.nc:,j,i]=blocks[self.nc:,i,j]
            if t["deficit"]>0:
                blocks[self.nc:,2,2]+=(self.parameters["design_path_residual_weight"]*t["dp"])**2
        blocks+=damping*damping*np.eye(3)[None,:,:]
        ev=np.linalg.eigvalsh(blocks)
        jitter=np.maximum(0.,1e-14*np.maximum(1,np.max(ev,axis=1))-np.min(ev,axis=1))
        chol=np.linalg.cholesky(blocks+jitter[:,None,None]*np.eye(3)[None,:,:])
        def right(y):
            return np.linalg.solve(np.swapaxes(chol,1,2),np.asarray(y).reshape(-1,3)[...,None])[...,0].ravel()
        def transpose(x):
            return np.linalg.solve(chol,np.asarray(x).reshape(-1,3)[...,None])[...,0].ravel()
        def physical_mat(x):
            arr=np.asarray(x).reshape(-1,3)
            du=(bq@arr[:self.nc])/sg[:,None]
            dv=((bw@arr[:self.nc])-b[:,None]*du)/se[:,None]
            prow=0.
            if self.design:
                par=m@arr[self.nc:]
                par[:,0]=ma@arr[self.nc:,0]
                dv+=ratio[:,None]*u*par[:,0,None]-kappa[:,None]*u*par[:,1,None]-v*par[:,2,None]
                du-=u*par[:,0,None]
                if t["deficit"]>0:
                    prow=-self.parameters["design_path_residual_weight"]*float(np.dot(t["dp"],arr[self.nc:,2]))
            rr=np.stack((2*np.sum(u*du,axis=1),
                SQRT2*np.sum(v*du+u*dv,axis=1),2*np.sum(v*dv,axis=1)),axis=1)
            return np.r_[(weights[:,None]*rr).ravel(),prow]
        def physical_transpose(y):
            z=np.asarray(y)[:-1].reshape(-1,3)*weights[:,None]
            gu=2*u*z[:,0,None]+SQRT2*v*z[:,1,None]
            gv=SQRT2*u*z[:,1,None]+2*v*z[:,2,None]
            gq=(gu-ratio[:,None]*gv)/sg[:,None]
            gw=gv/se[:,None]
            gc=np.asarray(bq.T@gq+bw.T@gw)
            if not self.design:return gc.ravel()
            vu=np.sum(gv*u,axis=1)
            par=np.stack((-np.sum(gu*u,axis=1)+ratio*vu,-kappa*vu,-np.sum(gv*v,axis=1)),axis=1)
            gm=np.asarray(m.T@par)
            gm[:,0]=ma.T@par[:,0]
            if t["deficit"]>0:
                gm[:,2]-=float(np.asarray(y)[-1])*self.parameters["design_path_residual_weight"]*t["dp"]
            return np.vstack((gc,gm)).ravel()
        nrows=len(t["r"])
        def mv(y):
            x=right(y)
            return np.r_[physical_mat(x),damping*x]
        def rmv(y):
            return transpose(physical_transpose(np.asarray(y)[:nrows])+damping*np.asarray(y)[nrows:])
        op=LinearOperator((nrows+self.nvar,self.nvar),matvec=mv,rmatvec=rmv,dtype=float)
        return op,right,np.r_[-t["r"],np.zeros(self.nvar)],{
            "kind":"exact per-feature Cartesian 3x3 physical normal block",
            "blocks":len(blocks),"preconditioner_jitter_max":float(np.max(jitter)),
            "physical_damping":float(damping),"physical_model_unchanged":True}

def fit_stage(field,metric,design,stage,parameters,geometry,on_iteration):
    if design and metric.frozen:raise RuntimeError("Attempt to change a frozen original metric")
    problem=Problem(field,metric,design,parameters)
    c=field.coeff.copy();mc=metric.coeff.copy()
    damping=float(stage.get("resume_damping",parameters["initial_damping"]))
    records=[]
    start_iteration=int(stage.get("resume_start_iteration",0))
    for iteration in range(start_iteration,int(stage["iterations"])):
        ctx=problem.prepare(c,mc if design else None)
        op,right,rhs,pre=problem.linearization(ctx,damping)
        sol=lsmr(op,rhs,atol=stage["linear_tolerance"],btol=stage["linear_tolerance"],
                 maxiter=stage["linear_iterations"],conlim=1e14)
        step=right(sol[0]).reshape(-1,3)
        accepted=False;trials=[]
        for backtrack in range(parameters["line_search_steps"]):
            alpha=2.**(-backtrack)
            cc=c+alpha*step[:problem.nc]
            mm=mc+alpha*step[problem.nc:] if design else mc
            try:
                trial=problem.prepare(cc,mm if design else None,ctx["weights"])
                rec={"alpha":alpha,"cost":trial["cost"],"pathlength":trial["path"]}
                if np.isfinite(trial["cost"]) and trial["cost"]<ctx["cost"]:
                    geo=geometry(cc)
                    rec["actual_geometry"]=geo
                    if geo["feasible"]:
                        accepted=True;c,mc=cc,mm;rec["accepted"]=True
                        trials.append(rec);break
                rec["accepted"]=False
                trials.append(rec)
            except (ValueError,FloatingPointError,OverflowError,np.linalg.LinAlgError) as exc:
                trials.append({"alpha":alpha,"accepted":False,"actual_exception":type(exc).__name__+": "+str(exc)})
        damping=max(1e-10,damping*.6) if accepted else min(1e4,damping*8)
        field.coeff[:]=c
        if design:metric.coeff[:]=mc
        actual=problem.prepare(c,mc if design else None)
        rec={"iteration":iteration,"design_metric":bool(design),"accepted":accepted,
            "training_cost":actual["cost"],
            "training_frobenius_max":float(np.max(np.linalg.norm(actual["raw"],axis=1))),
            "route_pathlength":actual["path"],"route_design_deficit":actual["deficit"],
            "linear_stop":int(sol[1]),"linear_iterations":int(sol[2]),
            "linear_normr":float(sol[3]),"linear_normar":float(sol[4]),
            "linear_norma":float(sol[5]),"linear_conda":float(sol[6]),
            "physical_step_norm":float(np.linalg.norm(step)),"next_damping":float(damping),
            "preconditioner":pre,"trials":trials}
        records.append(rec)
        on_iteration(rec,field,metric)
    return {"stage":stage,"train_shape":problem.shape,"iterations":records,
            "accepted_count":sum(r["accepted"] for r in records),
            "worker_iteration_start":start_iteration,
            "worker_iteration_suffix_complete":len(records)==int(stage["iterations"])-start_iteration}
