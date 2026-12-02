"""Drive true material movement between the initial and terminal Hodge positions.

The time polynomial uses one common material. All its closing coefficients are
present in the residual throughout. The endpoint objective differentiates a
weighted full-orthogonal Procrustes lower bound including the common shape,
the complete rational rotation, and the position Hodge projection. The first
Cayley coefficient is free and never serves as a substitute for displacement.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr

from r935_nonaxisymmetric_common_reference_for_the_received_rational_rotation import (
    General,positions,
)
from r935_one_material_for_the_full_rational_rotation_polynomial import (
    Spec,at_time,rotation_delta,
)
from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import (
    Basis,dots,mesh,symmetric_cloud,
)
from r935_longdouble_refined_meridian_and_rotation_fields import _fraction,_json_numbers
from r935_matched_quadratic_pole_and_physical_rotation_derivatives import PoleGreenGrid


def procrustes(X,Y,w):
    A=X-w@X
    B=Y-w@Y
    l,sv,r=np.linalg.svd((w[:,None]*A).T@B)
    Q=l@r
    residual=B-A@Q
    e2=dots(residual,residual)
    return float(np.sqrt(max(0.,w@e2))),Q,residual,e2,sv


def choose_weights(X,Y,count):
    w=np.full(len(X),1/len(X))
    best=w.copy()
    value=-1.
    for i in range(count+1):
        d,_,_,e2,_=procrustes(X,Y,w)
        if d>value:
            value,best=d,w.copy()
        mx=float(np.max(e2))
        if mx<=1.e-28 or np.sqrt(mx)-d<1.e-9:
            break
        w*=np.exp(min(4.,1.5+.1*i)*(e2/mx-1))
        w/=sum(w)
    # A positive uniform component preserves a well-conditioned covariance,
    # while convexity of the weights retains the global O(3) lower bound.
    return .995*best+.005/len(best)


def rotation_adjoint(N,D,V,Y):
    # The function paired with Y is (R-I)V = 2*(D*a+N x a)/S,
    # a=N x V, S=D^2+|N|^2. These are ordinary Euclidean adjoints.
    S=D*D+dots(N,N)
    a=np.cross(N,V)
    b=rotation_delta(N,D,V)
    T=2*Y/S[:,:,None]
    ta=D[:,:,None]*T+np.cross(T,N)
    k=2*dots(Y,b)/S
    return np.cross(V,ta)+np.cross(a,T)-k[:,:,None]*N,dots(T,a)-k*D,np.cross(ta,N)


class Endpoint:
    def __init__(self,g,opt):
        self.g=g
        J=g.L+int(opt.get("hodge_extra",8))
        self.bp=Basis(g.z,g.p,J,"polar")
        self.ix=np.unique(np.linspace(0,len(g.z)-1,min(int(opt.get("cloud_z",15)),len(g.z)),dtype=int))
        self.ip=np.unique(np.linspace(0,len(g.p)-1,min(int(opt.get("cloud_p",31)),len(g.p)),dtype=int))
        self.view=Basis(g.z[self.ix],g.p[self.ip],J,"polar")
        self.weight=g.wt[:,None,None]/len(g.p)
        lap=self.bp.degrees*(self.bp.degrees+1)
        self.inv=np.divide(1.,lap,out=np.zeros(len(lap)),where=lap>0)
        zero=np.zeros(g.nc)
        self.base=g.geometry(zero)[0][self.ix[:,None],self.ip]
        self.dX=[]
        for i in range(g.nc):
            c=zero.copy()
            c[i]=1.
            self.dX.append(g.geometry(c)[0][self.ix[:,None],self.ip]-self.base)
        self.dX=np.array(self.dX)
        self.diamw=np.r_[2/(np.arange(1,g.mer+1)**2*np.sqrt(min(g.P[:2]))),
                         2*np.sqrt(2*np.asarray(g.ell)+1)/(1+np.asarray(g.ell))**2]
        self.smooth=float(opt.get("diameter_smoothing",1.e-5))
        self.dual_iters=int(opt.get("dual_iterations",30))

    def cloud(self,co,st):
        g=self.g
        X=self.base+np.tensordot(co[g.cs],self.dX,axes=1)
        N,D=at_time(st[0],1.)
        E,H=st[1:3]
        grad=self.bp.adjoint(None,self.weight*rotation_delta(N,D,E),self.weight*rotation_delta(N,D,H))
        dev=self.view.apply(self.inv*grad)[0]
        return symmetric_cloud(X),symmetric_cloud(X+dev),(N,D,E,H)

    def unfold(self,value):
        # symmetric_cloud appends the z-reflected southern hemisphere.
        n=len(value)//2
        return (value[:n]+value[n:]*np.array([1.,1.,-1.])).reshape(self.base.shape)

    def value(self,co,st,w=None,want_gradient=False):
        g=self.g
        X,F,f=self.cloud(co,st)
        w=choose_weights(X,F,self.dual_iters) if w is None else w
        d,Q,err,_,sv=procrustes(X,F,w)
        c=co[g.cs]
        smooth=np.sqrt(c*c+self.smooth**2)
        diam=float(2.2+self.diamw@smooth)
        ratio=d/diam
        rec=dict(weighted_O3_lower=d,diameter_upper=diam,ratio=ratio,
                 covariance_singular_values=sv.tolist(),det_best_Q=float(np.linalg.det(Q)),
                 dual_weight_range=[float(np.min(w)),float(np.max(w))],cloud_points=len(X))
        if not want_gradient:
            return ratio,rec,w,None
        if d<1.e-13 or sv[-1]<1.e-13*sv[0]:
            raise ArithmeticError("terminal material gradient is singular at the received endpoint")
        # Envelope derivative at the unique full-rank orthogonal factor.
        plus=self.unfold(w[:,None]*err/d)
        minus=self.unfold(-w[:,None]*(err@Q.T)/d)
        adj=self.inv*self.view.adjoint(plus,None,None)
        _,t,p=self.bp.apply(adj)
        N,D,E,H=f
        gn1,gd1,ge=rotation_adjoint(N,D,E,self.weight*t)
        gn2,gd2,gh=rotation_adjoint(N,D,H,self.weight*p)
        an=g.ax.adjoint(gn1+gn2,None,None)
        full=np.zeros_like(N)
        full[:,:,0]=gd1+gd2
        ad=g.polar.adjoint(full,None,None)
        gradient=np.empty(g.size)
        for a,b,v,h in g.rows:
            gradient[a]=an[v]
            gradient[b]=ad[h]
        for i,(de,dh) in enumerate(zip(g.dE,g.dH,strict=True)):
            gradient[g.cs.start+i]=(np.sum((plus+minus)*self.dX[i])+np.sum(ge*de)+np.sum(gh*dh))
        gradient/=diam
        gradient[g.cs]-=d*self.diamw*c/(smooth*diam**2)
        return ratio,rec,w,gradient


    def ball(self,co,st,t,pair=None,want_gradient=False):
        # An ordered actual-position tangent-ball quotient is a necessary
        # upper bound on reach. These sampled inequalities steer the shape,
        # while independent denser samples remain in the geometric output.
        g=self.g
        X=self.base+np.tensordot(co[g.cs],self.dX,axes=1)
        N,D=at_time(st[0],t)
        E,H=st[1:3]
        grad=self.bp.adjoint(None,self.weight*rotation_delta(N,D,E),self.weight*rotation_delta(N,D,H))
        F,T,V=self.view.apply(self.inv*grad)
        F+=X
        T+=E[self.ix[:,None],self.ip]
        V+=H[self.ix[:,None],self.ip]
        normal=np.cross(T,V)
        area=np.sqrt(dots(normal,normal))
        if np.min(area)<1.e-14:
            raise ArithmeticError("sampled Hodge immersion loses material area")
        normal/=area[:,:,None]
        fc=symmetric_cloud(F)
        nc=symmetric_cloud(normal)
        c=co[g.cs]
        smooth=np.sqrt(c*c+self.smooth**2)
        diam=float(2.2+self.diamw@smooth)
        if pair is None:
            best=float("inf")
            for i,(pt,nor) in enumerate(zip(fc,nc,strict=True)):
                v=fc-pt
                sz=dots(v,v)
                den=2*abs(v@nor)
                arr=np.divide(sz,den,out=np.full(len(v),np.inf),where=(sz>1.e-16)&(den>1.e-16))
                j=int(np.argmin(arr))
                if arr[j]<best:
                    best,pair=float(arr[j]),(i,j)
        if pair is None:
            raise ArithmeticError("no finite ordered tangent-ball pair")
        i,j=pair
        v=fc[j]-fc[i]
        h=nc[i]@v
        r=float(v@v/(2*abs(h)*diam))
        if not want_gradient:
            return r,pair,None
        gv=v/(abs(h)*diam)-r*np.sign(h)*nc[i]/abs(h)
        gn=-r*np.sign(h)*v/abs(h)
        pf,nn=np.zeros_like(fc),np.zeros_like(nc)
        pf[i]-=gv
        pf[j]+=gv
        nn[i]=gn
        y=self.unfold(pf)
        un=self.unfold(nn)
        z=(un-dots(un,normal)[:,:,None]*normal)/area[:,:,None]
        yt,yp=np.cross(V,z),np.cross(z,T)
        ac=self.inv*self.view.adjoint(y,yt,yp)
        _,pt,pp=self.bp.apply(ac)
        n1,d1,ge=rotation_adjoint(N,D,E,self.weight*pt)
        n2,d2,gh=rotation_adjoint(N,D,H,self.weight*pp)
        an=g.ax.adjoint(n1+n2,None,None)
        scal=np.zeros_like(N)
        scal[:,:,0]=d1+d2
        ad=g.polar.adjoint(scal,None,None)
        derivative=np.empty(g.size)
        for k,(a,b,iv,ih) in enumerate(g.rows,start=1):
            derivative[a]=t**k*an[iv]
            derivative[b]=t**k*ad[ih]
        for k,(de,dh) in enumerate(zip(g.dE,g.dH,strict=True)):
            derivative[g.cs.start+k]=(np.sum(y*self.dX[k])+np.sum(yt*de[self.ix[:,None],self.ip])+
               np.sum(yp*dh[self.ix[:,None],self.ip])+np.sum(ge*de)+np.sum(gh*dh))
        derivative[g.cs]-=r*self.diamw*c/(smooth*diam)
        return r,pair,derivative


def drive(g,endpoint,x,target,opt,shape_free):
    scale=1/(1+g.degrees)
    scale[g.cs]=float(opt.get("shape_preconditioner",1.))
    use=np.ones(g.size,dtype=bool)
    if not shape_free:
        use[g.cs]=False
    weight=float(opt.get("macro_weight",.75))
    ball_weight=float(opt.get("ball_weight",.5))
    ball_target=float(opt.get("reach_over_diameter",.1))
    times=list(map(float,opt.get("ball_times",[0.,.5,1.])))
    history=[]
    count=int(opt.get("newton",5))
    for iteration in range(count+1):
        K,st=g.residual(x)
        raw=K*g.weight
        kscore=float(np.linalg.norm(raw))
        ratio,measure,w,gradient=endpoint.value(x,st,want_gradient=True)
        gap=min(0.,ratio-target)
        balls=[endpoint.ball(x,st,t,want_gradient=True) for t in times]
        extra=np.asarray([weight*gap]+[ball_weight*min(0.,v[0]-ball_target) for v in balls])
        objective=float(np.hypot(kscore,np.linalg.norm(extra)))
        rec=dict(iteration=iteration,closure_rms=kscore,objective=objective,material=measure,
                 sample_ball_ratios=[dict(time=t,ratio=a[0],ordered_pair=list(a[1])) for t,a in zip(times,balls,strict=True)])
        history.append(rec)
        if iteration==count or (kscore<float(opt.get("closure_stop",2.e-11)) and np.max(abs(extra))<=1.e-9):
            break
        def unpack(v):
            vec=np.zeros(g.size)
            vec[use]=scale[use]*np.asarray(v).ravel()
            return vec
        sm=np.stack([weight*gradient if gap<0 else np.zeros_like(gradient)]+
                    [ball_weight*a[2] if a[0]<ball_target else np.zeros_like(gradient) for a in balls])
        nex=len(extra)
        def mv(v):
            dv=unpack(v)
            return np.r_[(g.jac(st,dv)*g.weight).ravel(),sm@dv]
        def rmv(y):
            yy=np.asarray(y).ravel()
            adj=g.adj(st,yy[:-nex].reshape(K.shape)*g.weight)+yy[-nex:]@sm
            return scale[use]*adj[use]
        A=LinearOperator((raw.size+nex,int(sum(use))),matvec=mv,rmatvec=rmv,dtype=float)
        if iteration==0:
            v=np.sin(np.arange(A.shape[1])*.713+.27)
            u=np.cos(np.arange(A.shape[0])*.512+.37)
            qa,qb=float(mv(v)@u),float(v@rmv(u))
            rec["joint_adjoint_relative_error"]=abs(qa-qb)/max(1.,abs(qa),abs(qb))
            delta=unpack(v)
            delta/=np.linalg.norm(delta)
            eps=1.e-5
            args=[endpoint.value(x+t*delta,g.residual(x+t*delta)[1],w)[0] for t in (-eps,eps)]
            fd=(args[1]-args[0])/(2*eps)
            exact=float(gradient@delta)
            rec["fixed_dual_material_derivative"]=[fd,exact,abs(fd-exact)]
            ball_checks=[]
            for t,a in zip(times,balls,strict=True):
                v0,v1=(endpoint.ball(x+h*delta,g.residual(x+h*delta)[1],t,pair=a[1])[0] for h in (-eps,eps))
                finite=(v1-v0)/(2*eps)
                direct=float(a[2]@delta)
                ball_checks.append([t,finite,direct,abs(direct-finite)])
            rec["fixed_pair_radius_derivatives"]=ball_checks
            if rec["joint_adjoint_relative_error"]>3.e-9 or abs(fd-exact)>3.e-6*max(1.,abs(exact)) or any(
                    row[3]>2.e-5*max(1.,abs(row[2])) for row in ball_checks):
                raise ArithmeticError("material driver differential check failed")
        eq=np.r_[raw.ravel(),extra]
        ls=lsmr(A,-eq,damp=float(opt.get("damping",2.e-7)),atol=3.e-10,btol=3.e-10,
                conlim=1.e12,maxiter=int(opt.get("linear_iterations",125)))
        dx=unpack(ls[0])
        rec["linear"]=[int(ls[1]),int(ls[2]),float(ls[3]),float(ls[4]),float(ls[6])]
        limit=float(opt.get("shape_box",.35))
        accepted=False
        for h in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            z=x+h*dx
            if shape_free:
                z[g.cs]=np.clip(z[g.cs],-limit,limit)
            kk,ss=g.residual(z)
            try:
                r=endpoint.value(z,ss,w)[0]
                rb=[endpoint.ball(z,ss,t)[0] for t in times]
            except ArithmeticError:
                continue
            ee=[weight*min(0.,r-target)]+[ball_weight*min(0.,v-ball_target) for v in rb]
            score=float(np.hypot(np.linalg.norm(kk*g.weight),np.linalg.norm(ee)))
            if score<objective*(1.-2.e-13):
                rec.update(step=h,trial_ratio_same_positive_weights=r,trial_objective=score)
                x=z
                accepted=True
                break
        if not accepted:
            rec["step"]=0.
            break
    return x,history


def main(old,cfg,previous,out):
    start=monotonic_ns()
    excluded=0
    opt=dict(cfg["search"].get("macro_common_material",{}))
    group=int(previous["group"])
    mid=lambda v:sum(map(Fraction,v))/2
    source_metric=dict(a=str(old["profile_a"]),bd=[str(mid(v)) for v in old["static_proof"]["rectangle"]],
        sigma=str(old["sigma"]),q_squared=str(mid(old["mixed_roots"][group]["q_squared"])),
        canonical_seed_ratio=str(mid(old["mixed_roots"][group]["mixed_ratio"])))
    if previous["metric_before"]!=source_metric:
        raise ValueError("common rotation source does not belong to this physical center")
    q=np.sqrt(_fraction(source_metric["q_squared"]))
    sigma=_fraction(source_metric["sigma"])
    P=np.array([float(sigma+q),float(sigma-q),1.])
    prior=max((v for v in previous["levels"] if "coefficients" in v),key=lambda v:v["degree"])
    mer=len(prior.get("meridian_shape",prior.get("material_coefficients",[])))
    if not mer:
        raise ValueError("source common shape is missing")
    ns=int(opt.get("shape_degree",max((v[1] for v in prior.get("normal_shape_modes",[])),default=10)))
    d=int(previous["time_degree"])
    report=dict(identity=cfg["identity"],static=cfg["static"],group=group,metric_before=source_metric,
                time_degree=d,source_identity=previous["identity"],source_degree=prior["degree"],
                initial_diameter_convention="initial material X at t=0",levels=[])
    def emit(label,record):
        nonlocal excluded
        t=monotonic_ns()
        print("R935_MACRO_COMMON",label,json.dumps(_json_numbers(record),separators=(",",":"),allow_nan=False),flush=True)
        excluded+=monotonic_ns()-t
    def save():
        nonlocal excluded
        t=monotonic_ns()
        report["exclusive_science_ns"]=t-start-excluded
        out.mkdir(parents=True,exist_ok=True)
        raw=(json.dumps(_json_numbers(report),separators=(",",":"),allow_nan=False)+"\n").encode()
        (out/"summary.tmp").write_bytes(raw)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-t
        return raw
    try:
        g=PoleGreenGrid(old,cfg,128,7)
        if "normal_shape_modes" in prior:
            old_ns=max((v[1] for v in prior["normal_shape_modes"]),default=1)
            g0=General(g,P,np.array([.37]),np.ones(1),np.array([.29]),prior["degree"],d,mer,old_ns)
            if [g0.shape_basis.keys[i] for i in g0.inds]!=list(map(tuple,prior["normal_shape_modes"])):
                raise ValueError("received nonaxisymmetric shape basis does not match the coefficient list")
            if old_ns!=ns:
                raise ValueError("fix the received nonaxisymmetric common material basis for continuation")
        else:
            g0=Spec(g,P,np.array([.37]),np.ones(1),np.array([.29]),prior["degree"],d,mer)
        seed=g0.pad(np.asarray(prior["coefficients"],dtype=float))
        fixed=None
        targets=list(map(float,opt.get("ratios",[.08,.15,.22,.30])))
        if not targets or any(t<=0 for t in targets) or targets!=sorted(targets):
            raise ValueError("positive ordered material drive targets required")
        for layer,L in enumerate(opt.get("degrees",[prior["degree"],prior["degree"]+8])):
            z,v,p=mesh(int(1.5*L)+5,4*L+10,.023)
            grid=General(g,P,z,v,p,L,d,mer,ns)
            endpoint=Endpoint(grid,opt)
            zz,w,pp=mesh(len(z)+6,len(p)+9,.271)
            hold=General(g,P,zz,w,pp,L,d,mer,ns)
            x=np.array([seed.get(k,0.) for k in grid.pad(np.zeros(grid.size))])
            if fixed is not None:
                x[grid.cs]=fixed
            free=layer<int(opt.get("design_levels",1))
            row=dict(degree=L,design=free,drives=[],initial_holdout=hold.scores(x))
            report["levels"].append(row)
            for target in targets if layer==0 else [targets[-1]]:
                x,hist=drive(grid,endpoint,x,target,opt,free)
                rec=dict(target=target,iterations=hist,holdout=hold.scores(x),
                         actual_first_rotation_derivative=float(grid.pin@x),
                         positions=positions(g,P,L,d,mer,x,ns,opt))
                row["drives"].append(rec)
                row.update(coefficients=x.tolist(),meridian_shape=x[grid.cs][:mer].tolist(),
                    nonaxisymmetric_shape=x[grid.cs][mer:].tolist(),
                    normal_shape_modes=[grid.shape_basis.keys[i] for i in grid.inds])
                emit("material_drive",dict(target=target,degree=L,material=hist[-1]["material"],
                     holdout=rec["holdout"],final_time=rec["positions"]["readings"][-1]))
                save()
            if layer+1>=int(opt.get("design_levels",1)) and fixed is None:
                fixed=x[grid.cs].copy()
            seed=grid.pad(x)
        report["status"]="full polynomial and actual endpoint movement read on a common shape"
    except (ArithmeticError,ValueError,RuntimeError,StopIteration,np.linalg.LinAlgError) as e:
        report.update(status="material continuation incomplete",error=repr(e))
        emit("failure",dict(error=repr(e),completed=[len(v["drives"]) for v in report["levels"]]))
    raw=save()
    emit("receipt",dict(exclusive_science_ns=report["exclusive_science_ns"],summary_bytes=len(raw),
                        summary_sha256=hashlib.sha256(raw).hexdigest()))


if __name__=="__main__":
    a=argparse.ArgumentParser()
    for k in ("static","config","previous","out"):
        a.add_argument("--"+k,type=Path,required=True)
    v=a.parse_args()
    main(*(json.loads(getattr(v,k).read_text()) for k in ("static","config","previous")),v.out)
