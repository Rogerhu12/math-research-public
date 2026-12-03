"""Full nonlinear negative Cauchy piece of the single returned mirror-axis material.

This module consumes the actual controls of the shared-clock design. The
uniform angular fields are the whole evolved waist and are needed at the left
edge of the middle. A pair of symmetry-axis traces is not substituted for
the physical ring. The evolving coordinates are displacements from the true
untruncated arclength waist. No prior negative shoulder field is reused.
"""

from contextlib import contextmanager
from fractions import Fraction
from collections import deque
from itertools import pairwise
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from scipy.signal import resample

import r938_true_mild_negative_shoulder_outlet_for_the_mixed_polar_cap as old


R, B, EPS = .31, .21, .04
HIGH = 1 / R
HALF = (1-B)*np.pi/(2*(HIGH-B))


@contextmanager
def true_waist_constants():
    original = old.K_HIGH, old.K_LOW, old.SWITCH, old.EPS
    old.K_HIGH, old.K_LOW, old.SWITCH, old.EPS = HIGH, B, HALF, EPS
    try:
        yield
    finally:
        old.K_HIGH, old.K_LOW, old.SWITCH, old.EPS = original


def waist_jet(u, order):
    """Physical XY quadrature at actual arclength labels, with exact junctions."""
    u = np.mod(np.asarray(u), 2*np.pi)
    knots = [0., np.pi, 2*np.pi, *u]
    for j in range(3):
        for sign in (-1, 1):
            for off in (-EPS, 0., EPS):
                knot = j*np.pi + sign*HALF + off
                if 0 <= knot <= 2*np.pi:
                    knots.append(knot)
    u0 = np.unique(knots)
    x, w = leggauss(order)
    width = np.diff(u0)/2
    samples = (u0[:-1] + width)[:, None] + width[:, None]*x
    with true_waist_constants():
        _, angle = old.initial_waist(samples.ravel(), order)
        kap, at = old.initial_waist(u, order)
    tang = np.stack((-np.sin(angle), np.cos(angle)), axis=-1).reshape(len(width), order, 2)
    increment = width[:, None]*np.einsum("q,cqj->cj", w, tang)
    primitive = np.vstack((np.zeros(2), np.cumsum(increment,axis=0)))
    origin = primitive[np.searchsorted(u0,np.pi)]/2
    xy = primitive[np.searchsorted(u0,u)] - origin
    fixed = np.column_stack((xy, np.full(len(u),.01)))
    e = np.column_stack((-np.sin(at),np.cos(at),np.zeros(len(u))))
    n = np.column_stack((-np.cos(at),-np.sin(at),np.zeros(len(u))))
    return fixed, e, kap[:,None]*n, kap, float(np.linalg.norm(primitive[-1]))


class NegativeMaterial:
    """The actual negative piece from the shared clock controls, in intrinsic t."""
    def __init__(self, controls, order=24):
        self.T, self.peak = np.asarray(controls,float)[:2]
        if not .16-1e-12 <= self.T <= .405+1e-12 or not .33-1e-12 <= self.peak <= .98+1e-12:
            raise ValueError("The negative input does not belong to the released physical design")
        self.edges = np.array([0., .045, .09, .91, 1.])
        s = Polynomial([0,0,0,0,35,-84,70,-20])
        y = Polynomial([0,1])
        a = (y/2)**2
        b = ((1+y)/2)**2
        law = [a,(1-s)*b+s,Polynomial([1]),1-s]
        self.gate = [Polynomial([0]),s,Polynomial([1]),Polynomial([1])]
        self.law = law
        self.primitives = [q.integ(lbnd=0) for q in law]
        self.dx = np.diff(self.edges)
        self.sums = np.r_[0.,np.cumsum([h*f(1.) for h,f in zip(self.dx,self.primitives,strict=True)])]
        self.unit = self.sums[-1]
        self.nodes,self.weights = leggauss(order)
        self.pbase = [1.]
        for x0,x1 in pairwise(self.edges):
            self.pbase.append(self.pbase[-1] + self.T*self._integral(x0,x1))

    def velocity(self,x):
        x=np.asarray(x,float)
        j=np.clip(np.searchsorted(self.edges[1:],x,side="right"),0,3)
        out = np.empty(x.shape);der=np.empty(x.shape)
        for i in range(4):
            take = j==i
            z=(x[take]-self.edges[i])/self.dx[i]
            u=self.peak*(self.sums[i]+self.dx[i]*self.primitives[i](z))/self.unit
            ux=self.peak*self.law[i](z)/self.unit
            g=self.gate[i](z);gx=self.gate[i].deriv()(z)/self.dx[i]
            out[take]=B*(u+g*(np.sin(u)-u))
            der[take]=B*((1+g*(np.cos(u)-1))*ux+gx*(np.sin(u)-u))
        return out,der

    def _integral(self,a,b):
        if a==b:
            return 0.
        x=(a+b)/2+(b-a)*self.nodes/2
        return (b-a)/2*(self.weights@self.velocity(x)[0])

    def at(self,t):
        x=float(np.clip(t/self.T,0,1))
        i=min(np.searchsorted(self.edges[1:],x,side="right"),3)
        v,vx=self.velocity(np.array([x]))
        return self.pbase[i]+self.T*self._integral(self.edges[i],x),float(v[0]),float(vx[0]/self.T)

    def initial_speed_estimate(self):
        # Start from the circular low-sector scale only. Angular disturbances
        # can change the actual speeds; every dealiased RK stage is checked.
        return np.sqrt(B*self.peak/(self.T*self.unit))/(B*np.cos(self.peak))

    def fixed_input_error(self, state):
        ts = state["negative_t"]
        prof=np.array([self.at(t) for t in ts])
        if abs(ts[0])>2e-13 or abs(ts[-1]-self.T)>2e-12:
            raise ValueError("The archived negative cut differs")
        err=[float(np.max(abs(prof[:,0]-state["negative_p"]))),
             float(np.max(abs(prof[:,1]-state["negative_v"])))]
        if max(err)>3e-8:
            raise ArithmeticError("The restored p or p' differs from the selected axis material")
        return err


def fields(y,profile):
    p,_,ddp=profile
    L,M=y[:,0],y[:,1]
    if np.min(L)<=0 or not np.isfinite(y).all():
        raise ArithmeticError("The sampled positive circumferential chart failed on the full angle")
    m=M/p**2
    return L/p,m,(p*m*m-ddp)/L


class SmallerStep(ArithmeticError):
    pass


def second_angular(values):
    n=len(values)
    modes=-np.arange(n//2+1,dtype=float)**2
    shape=(-1,)+(1,)*(values.ndim-1)
    return np.fft.irfft(np.fft.rfft(values,axis=0)*modes.reshape(shape),n=n,axis=0)


def flow(y,profile,step,cfl):
    p,v,_=profile;n0=len(y)
    dense=resample(y[:,:2],3*n0//2,axis=0)
    if np.min(dense[:,0])<=0 or not np.isfinite(dense).all():
        raise SmallerStep(f"Dense RK stage lost L positivity, minimum {np.min(dense[:,0])}")
    _,md,nd=fields(dense,profile)
    if profile[2]<-1e-10:
        raise ArithmeticError("Restored negative piece changed curvature sign")
    speed=float(np.max((abs(md)+np.sqrt(max(0.,profile[2])/p))/dense[:,0]))
    if speed*step*n0/(2*np.pi)>cfl:
        raise SmallerStep(f"Dealiased speed {speed} gives CFL {speed*step*n0/(2*np.pi)} above {cfl}")
    n=resample(nd,n0)
    m=y[:,1]/p**2
    Y=np.empty_like(y)
    Y[:,0]=old.derivative(m)+v*n
    Y[:,1]=p*old.derivative(n)
    Y[:,2]=p*n
    e,T,N=(y[:,j:j+3] for j in (3,6,9))
    Y[:,3:6]=m[:,None]*N
    Y[:,6:9]=n[:,None]*N
    Y[:,9:12]=-m[:,None]*e-n[:,None]*T
    Y[:,12:15]=T
    return Y,speed


def diagnostics(y,prof,gamma,e0,ee0):
    p,v,vv=prof
    ell,m,n=fields(y,prof)
    e,T,N,Z=(y[:,j:j+3] for j in (3,6,9,12))
    Xu=e0+old.derivative(Z)
    Xuu=ee0+second_angular(Z)
    def nrm(a):
        return float(np.max(np.linalg.norm(a,axis=-1)))
    orth=np.stack((e,T,N),axis=2)
    physical_error=[nrm(Xu-p*e),nrm(old.derivative(e)+v*T-p*ell[:,None]*N),
        nrm(old.derivative(T)-v*e-p*m[:,None]*N),nrm(old.derivative(N)+p*(ell[:,None]*e+m[:,None]*T))]
    idx=[0,len(Z)//4]
    relative=Xu/p
    return dict(radial_frame_angular_check=physical_error,
                radial_frame_assisted_Gram=[float(np.max(abs(np.sum(T*T,axis=1)-1))),
                     float(np.max(abs(np.sum(T*relative,axis=1)))),
                     float(np.max(abs(np.sum(relative*relative,axis=1)-1)))],
                orthogonality=float(np.max(abs(np.swapaxes(orth,1,2)@orth-np.eye(3)))),
                direct_angular_second_and_frame_difference=nrm(Xuu+p*v*T-p*p*ell[:,None]*N),
                angular_corner_M=float(np.max(abs(m[idx]))),minimum_L=float(np.min(y[:,0])),
                W_u_minus_M=float(np.max(abs(old.derivative(y[:,2])-y[:,1]))),
                algebraic_gauss=float(np.max(abs(ell*n-m*m+vv/p))),
                actual_angular_positions=(gamma[idx]+Z[idx]).tolist())


def independent_outlet(hist,dt,profile,gamma,e0,ee0):
    p=profile[0]
    X=hist[-1];Xu=e0+old.derivative(X);Xuu=ee0+second_angular(X)
    reads=[]
    def dot(a,b):return np.sum(a*b,axis=-1)
    for stride in (1,2):
        Y=[hist[-1-i*stride]-X for i in range(5)]
        h=dt*stride
        Xt=(-48*Y[1]+36*Y[2]-16*Y[3]+3*Y[4])/(12*h)
        Xtt=(-104*Y[1]+114*Y[2]-56*Y[3]+11*Y[4])/(12*h*h)
        Xtu=old.derivative(Xt)
        cross=np.cross(Xt,Xu);area=np.linalg.norm(cross,axis=1)
        E,F,G=dot(Xt,Xt),dot(Xt,Xu)/p,dot(Xu,Xu)/p**2
        ok=area>1e-12
        principal=None
        if np.any(ok):
            no=cross[ok]/area[ok,None]
            e,f,g=dot(no,Xtt[ok]),dot(no,Xtu[ok])/p,dot(no,Xuu[ok])/p**2
            det=(area[ok]/p)**2
            hmean=(E[ok]*g-2*F[ok]*f+G[ok]*e)/(2*det)
            K=(e*g-f*f)/det
            principal=float(np.max(abs(hmean)+np.sqrt(np.maximum(0.,hmean*hmean-K))))
        reads.append(dict(stride=stride,actual_relative_Gram=[float(np.max(abs(a))) for a in (E-1,F,G-1)],
                          relative_area_min=float(np.min(area/p)),principal_peak=principal))
    return reads


def develop(state, nangle, panels, order, cfl=.65, on_ring=None, on_reject=None):
    """Integrate one selected negative piece, returning every retained true circle."""
    if nangle%8 or nangle<128 or not 12<=panels<=512 or not 12<=order<=96 or not .1<=cfl<=1.:
        raise ValueError("Unsupported full-ring resolution")
    prof=NegativeMaterial(state["controls"],order=max(20,order))
    identity=prof.fixed_input_error(state)
    u=2*np.pi*np.arange(nangle)/nangle
    gamma,e0,ee0,kappa,closure=waist_jet(u,order)
    T=np.zeros_like(e0);T[:,2]=1.
    N=np.cross(T,e0)
    y=np.column_stack((kappa,np.zeros((nangle,2)),e0,T,N,np.zeros_like(e0)))
    knots_x={Fraction(j,panels) for j in range(panels+1)}
    knots_x.update((Fraction(9,200),Fraction(9,100),Fraction(91,100)))
    xs=np.array(sorted(knots_x),float)
    ts=prof.T*xs
    steps=0;discarded_stages=0;fixed=prof.initial_speed_estimate();knots=[];reports=[]
    def snapshot(t):
        pr=prof.at(t)
        ell,m,n=fields(y,pr)
        knots.append((t,pr,y[:,12:15].copy(),y[:,3:6].copy(),y[:,6:9].copy(),y[:,9:12].copy(),
                      np.column_stack((ell,m,n))))
        diag=diagnostics(y,pr,gamma,e0,ee0)
        diag["t"]=float(t);reports.append(diag)
    snapshot(0.)
    if on_ring is not None:
        on_ring(0,knots[-1],reports[-1],u,gamma,e0,ee0,steps,discarded_stages)
    for left,right in pairwise(ts):
        # Each saved outlet has nine genuine constant-step samples in the
        # preceding panel. They give two independent radial step sizes.
        count=max(8,int(np.ceil((right-left)*nangle*fixed/(2*np.pi*cfl))))
        attempted=0;start=y.copy()
        while True:
            h=(right-left)/count
            y=start.copy();stack=deque([y[:,12:15].copy()],maxlen=9)
            highest=0.;calls=0
            try:
                for j in range(count):
                    t=left+j*h
                    p0,pm,p1=prof.at(t),prof.at(t+h/2),prof.at(t+h)
                    calls+=1;k1,v1=flow(y,p0,h,cfl)
                    calls+=1;k2,v2=flow(y+h*k1/2,pm,h,cfl)
                    calls+=1;k3,v3=flow(y+h*k2/2,pm,h,cfl)
                    calls+=1;k4,v4=flow(y+h*k3,p1,h,cfl)
                    highest=max(highest,v1,v2,v3,v4)
                    y=y+h*(k1+2*k2+2*k3+k4)/6
                    stack.append(y[:,12:15].copy())
                break
            except SmallerStep as exc:
                discarded_stages+=calls
                if on_reject is not None:
                    on_reject(dict(panel_start=float(left),panel_end=float(right),stage_t=float(t),
                                   attempted_uniform_substeps=count,discarded_stage_calls=calls,
                                   total_discarded_stages=discarded_stages,reason=str(exc)))
                if attempted>=10:
                    raise ArithmeticError("Full negative development cannot resolve this fixed interval") from exc
                attempted+=1;count*=2
        steps+=count;snapshot(right)
        reports[-1]["accepted_uniform_substeps"]=count
        reports[-1]["rejected_panel_attempts"]=attempted
        reports[-1]["maximum_dealiased_stage_speed"]=highest
        reports[-1]["maximum_observed_CFL"]=h*nangle*highest/(2*np.pi)
        reports[-1]["independent_position"]=independent_outlet(stack,h,prof.at(right),gamma,e0,ee0)
        if on_ring is not None:
            on_ring(len(knots)-1,knots[-1],reports[-1],u,gamma,e0,ee0,steps,discarded_stages)
    t,p,Z,e,T,N,S=map(np.asarray,zip(*knots,strict=True))
    X=gamma[None]+Z
    final=reports[-1];ids=[0,nangle//4];ar=np.arange(2)
    oldrad=state["negative_rad"][-1];oldz=state["negative_z"][-1]
    ax=X[-1,ids]
    final["registered_axes_position_difference"]=[
        float(np.max(abs(ax[ar,ar]-oldrad))),float(np.max(abs(ax[:,2]-oldz)))]
    final["registered_axes_shape_difference"]=[
        float(np.max(abs(S[-1,ids,0]-state["negative_ell"][-1]))),
        float(np.max(abs(S[-1,ids,2]-state["negative_n"][-1])))]
    slope=p[-1,1];qrad=p[-1,0];m_u=old.derivative(S[-1,:,1])[ids]
    a0=qrad*S[-1,ids,0]
    gain=np.sqrt(1-slope*slope)/a0
    gt=-np.sqrt(1-slope*slope)*m_u/a0**2
    gtt=-2*slope*gt/qrad
    final["actual_axis_radii"]=ax[ar,ar].tolist()
    final["actual_axis_heights"]=ax[:,2].tolist()
    final["actual_axis_angles"]=np.arctan2(T[-1,ids,ar],T[-1,ids,2]).tolist()
    final["actual_axis_gain_value_t_tt"]=np.vstack((gain,gt,gtt)).tolist()
    frames=dict(negative_outlet_axis_gain=np.vstack((gain,gt,gtt)),t=t,p=p,u=u,true_waist=gamma,true_waist_u=e0,true_waist_uu=ee0,
                displacement_from_true_waist=Z,X=X,e=e,T=T,N=N,shape=S,
                controls=np.asarray(state["controls"],float))
    status=dict(actual_steps=steps,angular=nangle,radial_panels=len(ts)-1,initial_quadrature=order,
                inherited_fixed_material_difference=identity,initial_full_waist_closure=closure,
                initial_noncircular_CFL_guess=float(fixed),discarded_stage_evaluations=discarded_stages,all_rings=reports,whole_negative_accuracy_certified=False)
    return frames,status



def main():
    import argparse
    import hashlib
    import io
    import json
    from pathlib import Path
    import time
    import traceback
    import zipfile

    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("config","parent","out"):
        parser.add_argument("--"+key,type=Path,required=True)
    opt=parser.parse_args();cfg=json.loads(opt.config.read_bytes());out=opt.out
    out.mkdir(exist_ok=True,parents=True);start=time.perf_counter_ns()
    def digest(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()
    def meta(path):
        return dict(name=path.name,bytes=path.stat().st_size,sha256=digest(path))
    doc=dict(status="entered",levels=[],source_sha256=digest(Path(__file__)),
             old_negative_PDE_reintegrations=0,entire_fixed_g_closed_XYZ=False,
             all_angle_spindle_join=False,whole_reach=False,distinct_unmarked_images=False)
    def save():
        doc["science_ns"]=time.perf_counter_ns()-start
        file=out/"summary.tmp";file.write_text(json.dumps(doc,allow_nan=False)+"\n")
        file.replace(out/"summary.json")
    save()
    try:
        spec=cfg["parent"];sfile=opt.parent/"summary.json"
        if digest(sfile)!=spec["summary_sha256"]:raise ValueError("Different shared-clock return")
        parent=json.loads(sfile.read_bytes());row=parent["levels"][spec["source_level"]]
        chosen=row["checkpoint"];file=opt.parent/chosen["name"]
        if chosen!=spec["files"][0] or meta(file)!=chosen:raise ValueError("Different finalized shared-axis controls")
        with np.load(file,allow_pickle=False) as src:state={k:src[k].copy() for k in src.files}
        if not np.array_equal(state["controls"],np.array(row["controls"])):raise ValueError("Physical controls changed")
        pars=parent["material_parameters"]
        if (pars["waist_R"],pars["waist_b"],pars["waist_smoothing"],pars["waist_halfheight"])!=(R,B,EPS,.01):
            raise ValueError("Different physical waist")
        doc["inherited"]=dict(run=spec["run"],job=spec["job"],source_level=spec["source_level"],
            controls=state["controls"].tolist(),fixed_T=float(state["controls"][0]),fixed_peak=float(state["controls"][1]),
            prior_axis_constraints_pass=row["physical"]["sampled_axis_constraints_pass"],
            prior_axis_target_error=row["physical"]["endpoint_angle_radial_radius_height_max"],
            prior_front_coverage_margin=row["physical"]["negative_margins"]["fronts"])
        previous=None
        for index,settings in enumerate(cfg["levels"]):
            rec=dict(level=index,settings=settings,completed_rings=0,accepted_steps=0,rejections=[])
            doc["levels"].append(rec);save()
            prefix=out/f"full-negative-{index}-live-prefix.zip"
            rec["recoverable_prefix"]=prefix.name
            def reject(info):
                rec["rejections"].append(info);save()
            def persist(j,ring,diagnostic,u,gamma,e0,ee0,steps,discarded):
                t,pr,Z,e,T,N,sh=ring
                # Append and close each ZIP central directory before publishing
                # the completed count. All previous physical rings survive a
                # failure in a later stage or during aggregate-file creation.
                data=dict(t=np.array(t),p=np.array(pr),displacement=Z,e=e,T=T,N=N,shape=sh)
                if j==0:
                    data.update(u=u,true_waist=gamma,true_waist_u=e0,true_waist_uu=ee0,
                                controls=state["controls"])
                buf=io.BytesIO();np.savez_compressed(buf,**data)
                with zipfile.ZipFile(prefix,"w" if j==0 else "a",compression=zipfile.ZIP_STORED) as arc:
                    arc.writestr(f"ring-{j:04d}.npz",buf.getvalue())
                rec.update(completed_rings=j+1,accepted_steps=steps,discarded_stage_evaluations=discarded,
                           latest_completed_diagnostic=diagnostic)
                rec["maximum_dealiased_stage_speed"]=max(rec.get("maximum_dealiased_stage_speed",0.),
                    diagnostic.get("maximum_dealiased_stage_speed",0.))
                save()
            arrays,report=develop(state,settings["angular"],settings["radial_panels"],settings["waist_order"],
                                 cfg.get("cfl",.65),persist,reject)
            dest=out/f"full-negative-{index}.npz";tmp=out/f"full-negative-{index}.tmp.npz"
            np.savez_compressed(tmp,**arrays);tmp.replace(dest)
            rec.update(checkpoint=meta(dest),whole_negative=report,final=report["all_rings"][-1])
            if previous is not None:
                prior_at=previous["u"]
                if len(arrays["u"])%len(prior_at):raise ValueError("Independent angles do not have nested physical labels")
                stride=len(arrays["u"])//len(prior_at)
                if np.max(abs(arrays["u"][::stride]-prior_at))>3e-14:raise ValueError("Physical label addresses changed")
                rec["outlet_change_at_common_labels"]={k:float(np.max(np.linalg.norm(arrays[k][-1,::stride]-previous[k][-1],axis=-1)))
                    for k in ("X","e","T","N","shape")}
                rec["outlet_gain_jets_change"]=np.max(abs(arrays["negative_outlet_axis_gain"]-previous["negative_outlet_axis_gain"]),axis=1).tolist()
            # All retained rings, waist, controls and independent readings now
            # reside in the checked aggregate and summary; release the duplicate
            # live archive only after the completed checkpoint is persisted.
            rec["recoverable_prefix"]=None;save()
            prefix.unlink()
            previous=arrays
            print("FULL_NEGATIVE_SHARED_AXES",json.dumps(dict(level=index,map=rec["checkpoint"],
                      outlet=rec["final"],refinement=rec.get("outlet_change_at_common_labels"),
                      gain_change=rec.get("outlet_gain_jets_change")),allow_nan=False),flush=True)
        doc["status"]="returned complete new negative circles on two resolutions of the same material";save()
    except Exception as exc:
        doc.update(status="partial",error=repr(exc),traceback=traceback.format_exc())
        for level in doc["levels"]:
            path=level.get("recoverable_prefix")
            if path and (out/path).exists():level["recoverable_prefix_state"]=meta(out/path)
        save();raise


if __name__=="__main__":
    main()
