"""Polar work on the true Cauchy-selected ring with two-ended meridian fields.

The cap eigenvalues and eigenfunctions come from actual continuous shooting
on the same frozen shape. All nonzero forced angular fields solve their
original variable-coefficient ODE with an equatorial Neumann condition and
a regular polar Robin tail. A resonant complement adds its true eigenmode
and the continuous orthogonality integral. Different radial/angular source
meshes are read on identical material coefficients, affine tensor and ray.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np
from scipy.integrate import solve_bvp, solve_ivp
from scipy.interpolate import make_interp_spline

from r935_continuous_sturm_phase_and_the_released_ring_width import Profile, match
from r935_longdouble_refined_meridian_and_rotation_fields import LD, _json_numbers
from r935_overlap_tracked_primary_modes_and_the_released_fifth_ring import ReleasedGrid, RingWork


class ContinuousMode:
    def __init__(self,prof,j,k,target,rtol):
        self.j,self.k=j,k
        lam=float(target)
        hist=[]
        best=None
        for _ in range(8):
            r=match(prof,j,k,lam,rtol)
            corr=r["local_lambda_correction"]
            hist.append([lam,r["phase"],corr])
            if best is None or abs(corr)<abs(best[1]):
                best=lam,corr,r
            if abs(corr)<1.e-15 or (_>=3 and abs(corr)>3*abs(best[1])):
                break
            lam+=np.clip(corr,-.02,.02)
        self.lam,err,r=best
        if abs(err)>2.e-9 or abs(r["phase"])>1.e-7:
            raise ArithmeticError("unresolved continuous eigenfunction branch")
        self.mid=r["match_x"]
        nu=np.sqrt(j*j-self.lam)
        def rhs(x,v):
            a=v[0]
            c,s=np.cos(a),np.sin(a)
            q=(j*j-(j*j-1)*prof.probe(x)[0]-self.lam)/j
            return [q*c*c-j*s*s,(j+q)*c*s]
        self.parts=[]
        for a,b,initial in ((0.,self.mid,[0.,0.]),(prof.far,self.mid,[-np.arctan(nu/j),0.])):
            cut=sorted({max(min(v,max(a,b)),min(a,b)) for v in
                        [a,b,1.75,prof.xr-1.,prof.xr+.65]},reverse=b<a)
            sections=[]
            for lo,hi in zip(cut,cut[1:]):
                xc=(lo+hi)/2
                h=.025 if prof.xr-1.<=xc<=prof.xr+.65 else (.06 if xc<1.75 else .25)
                sol=solve_ivp(rhs,(lo,hi),initial,method="DOP853",dense_output=True,
                              rtol=rtol,atol=.002*rtol,max_step=h)
                if not sol.success:
                    raise ArithmeticError("continuous eigenfunction evolution failed")
                initial=sol.y[:,-1]
                sections.append((min(lo,hi),max(lo,hi),sol.sol))
            self.parts.append(sections)
        a=self.parts[0][-1][2](self.mid)
        b=self.parts[1][-1][2](self.mid)
        self.shift=a[1]-b[1]
        self.scale=1.
        # Shared continuous normalization on all source grids. Far tail is
        # exponentially small; the independent phase/source qualities reread it.
        nodes,ww=np.polynomial.legendre.leggauss(20)
        cuts=np.linspace(0.,prof.far,1+int(np.ceil(prof.far/.06)))
        xq=((cuts[:-1,None]+cuts[1:,None])/2+(cuts[1:,None]-cuts[:-1,None])*nodes/2)
        vals=self.read(xq.ravel())[0].reshape(xq.shape)
        integral=np.sum((cuts[1:]-cuts[:-1])*(vals*vals@ww)/2)
        end=self.read(np.array([prof.far]))[0][0]
        self.scale=float(1/np.sqrt(integral+end*end/(2*nu)))
        self.record=dict(mode=j,index=k,target=target,eigenvalue=self.lam,
            matched_energy_correction=err,phase=r["phase"],energy_history=hist,
            independent_shape_phase_jump=float(a[0]-b[0]+k*np.pi),normalization=self.scale,
            constrained_parameter_derivatives=r["local_lambda_shape_derivative"])

    def read(self,x):
        x=np.asarray(x,dtype=float)
        vals=np.empty(x.shape)
        derivatives=np.empty(x.shape)
        for side,sections in enumerate(self.parts):
            which=(x<=self.mid) if side==0 else (x>self.mid)
            for lo,hi,sol in sections:
                pick=which&(x>=lo-1.e-14)&(x<=hi+1.e-14)
                if not np.any(pick):
                    continue
                th,loga=sol(x[pick])
                amp=np.exp(loga+(self.shift if side else 0.))*self.scale
                if side:
                    amp*=(-1)**self.k
                vals[pick]=amp*np.cos(th)
                derivatives[pick]=self.j*amp*np.sin(th)
        return vals,derivatives


class TwoEndGrid(ReleasedGrid):
    def install(self,profile,modes,opt):
        self.profile,self.cm,self.opt=profile,modes,opt
        self._known=[]
        self._particular={}
        self.bvp_log=[]
        self.exact_mode={}
        for j,mode in modes.items():
            y,dy=mode.read(self.x)
            y,dy=np.asarray(y,dtype=LD),np.asarray(dy,dtype=LD)
            self._remember(y,dy)
            self.exact_mode[j]=(mode.lam,y,np.array(mode.record["constrained_parameter_derivatives"])/(j*j-1))

    def _remember(self,beta,dbeta):
        # ODE reconstructions may call the derivative on either the original
        # solution or a constant multiple, for instance -y/j in first_field.
        if np.max(abs(beta))>0:
            index=int(np.argmax(abs(beta)))
            self._known.append((beta,np.asarray(dbeta,dtype=LD),index))

    def mode(self,j,i):
        if j in self.exact_mode:
            if i!=self.cm[j].k:
                raise ArithmeticError("requested a different continuous Sturm eigenfunction")
            return self.exact_mode[j]
        return super().mode(j,i)

    def derivative(self,v,parity):
        if parity==1 and hasattr(self,"_known"):
            a=np.asarray(v,dtype=LD)
            for b,d,i in reversed(self._known):
                if a is b:
                    return d
                scale=a[i]/b[i]
                if scale and np.max(abs(a-scale*b))<=15*np.finfo(LD).eps*abs(a[i]):
                    return scale*d
        return super().derivative(v,parity)

    def _two_end(self,j,rhs,border):
        rhs=np.asarray(rhs,dtype=LD)
        key=j,border,hashlib.sha256(rhs.tobytes()).hexdigest()
        if key in self._particular:
            return self._particular[key]
        gridx=np.asarray(self.x,dtype=float)
        end=float(self.length)
        # The physical rhs is meridian-even. Its interpolation and pole
        # extrapolation use the actual preceding fields on this source grid.
        nside=min(12,len(gridx))
        ext=np.r_[-gridx[:nside][::-1],gridx]
        force=make_interp_spline(ext,np.r_[np.asarray(rhs[:nside][::-1],dtype=float),
                                           np.asarray(rhs,dtype=float)],k=9)
        amp=max(float(np.max(abs(rhs))),1.e-30)
        weight=min(j-.35,2.25)
        x=np.unique(np.r_[0.,gridx,end])
        def sample(x):
            val=force(np.minimum(x,gridx[-1]))
            # Continuous, power-decaying exit over the final half cell.
            return val*np.exp(-max(1.,weight)*np.maximum(0.,x-gridx[-1]))/amp
        if border:
            mode=self.cm[j]
            ydisc=mode.read(gridx)[0]
            scale=np.linalg.norm(ydisc)
            ynodes=ydisc/scale
            # The multiplier multiplies the supplied *discrete unit* y.
            def eigen(x):
                return mode.read(x)[0]/scale
        def fun(x,Y,*param):
            w=np.exp(weight*x)
            pot=j*j-(j*j-1)*self.profile.probe(x)[:,0]
            y=eigen(x) if border else 0.
            source=sample(x)
            if border:
                source=source-param[0][0]*y
            rate=2*weight*Y[1]+(pot-weight*weight)*Y[0]-w*source
            if border:
                return np.vstack((Y[1],rate,Y[0]*y/w))
            return np.vstack((Y[1],rate))
        def jac(x,Y,*param):
            pot=j*j-(j*j-1)*self.profile.probe(x)[:,0]
            dim=3 if border else 2
            a=np.zeros((dim,dim,len(x)))
            a[0,1]=1.
            a[1,0]=pot-weight*weight
            a[1,1]=2*weight
            if border:
                y=eigen(x)
                a[2,0]=np.exp(-weight*x)*y
                b=np.zeros((3,1,len(x)))
                b[1,0]=np.exp(weight*x)*y
                return a,b
            return a
        def bc(A,B,*param):
            edges=[A[1]-weight*A[0],B[1]+(j-weight)*B[0]]
            return np.array(edges+[A[2],B[2]] if border else edges)
        guess=np.zeros((3 if border else 2,len(x)))
        opts=dict(tol=float(self.opt.get("bvp_tolerance",8.e-8)),
                  max_nodes=int(self.opt.get("max_bvp_nodes",18000)),
                  bc_tol=float(self.opt.get("boundary_tolerance",1.e-11)))
        sol=solve_bvp(fun,bc,x,guess,p=np.zeros(1) if border else None,fun_jac=jac,**opts)
        if not sol.success:
            raise ArithmeticError("polar BVP failed in mode "+str(j)+": "+sol.message)
        soly=sol.sol(gridx)
        ew=np.exp(-weight*gridx)
        beta=np.asarray(amp*ew*soly[0],dtype=LD)
        dbeta=np.asarray(amp*ew*(soly[1]-weight*soly[0]),dtype=LD)
        self._remember(beta,dbeta)
        mult=LD(amp*sol.p[0]) if border else LD(0)
        dctdef=self._residual(j,beta,rhs-(mult*np.asarray(ynodes,dtype=LD) if border else 0))
        stat=dict(mode=j,border=bool(border),weighted_source_scale=amp,nodes=len(sol.x),
                  max_collocation_defect=float(max(sol.rms_residuals)),iterations=int(sol.niter),
                  original_DCT_relative_defect=float(np.linalg.norm(np.asarray(dctdef,dtype=float))/
                      max(1.e-30,np.linalg.norm(np.asarray(rhs,dtype=float)))),
                  relative=float(max(sol.rms_residuals)),polar_boundary_length=end)
        self.bvp_log.append(stat)
        value=beta,mult,stat
        self._particular[key]=value
        return value

    def solve_regular(self,j,rhs):
        return self._two_end(j,rhs,False)[0]

    def solve_bordered(self,j,lam,y,rhs):
        want=self.exact_mode[j][1]
        want=want/np.sqrt(np.sum(want*want,dtype=LD))
        if np.max(abs(want-y))>1.e-10:
            raise ArithmeticError("border mode and continuously shot mode disagree")
        return self._two_end(j,rhs,True)

def polar_grams(work,x,q):
    P=np.array([LD(work.sigma)+q,LD(work.sigma)-q,LD(1)])
    scale=np.sqrt(P)
    X,Y=work.reference_fields(P)[:2]
    E,G=work._dot(X,X),work._dot(Y,Y)
    den=(E,np.sqrt(E*G),G)
    V=work.first[3]+x*work.first[13]
    W=work.second(work.strain(V,V,P,True))
    ring_x=work.g.profile.xr
    masks={"whole":np.ones(work.g.n,dtype=bool),"central":work.g.x<=ring_x-1,
           "ring":abs(work.g.x-ring_x)<=1.15,"polar_tail":work.g.x>=ring_x+1.15}
    result={}
    for label,a,b in (("ODE",(V[:2]*scale),(W[:2]*scale)),
                      ("differentiated_positions",work._position_derivatives(V[5])*scale,
                       work._position_derivatives(W[5])*scale)):
        readings=[]
        for degree,f in enumerate((a,b),start=1):
            tx,tp=f
            arr=[2*work._dot(X,tx),work._dot(X,tp)+work._dot(Y,tx),2*work._dot(Y,tp)]
            if degree==2:
                arr=[v+w for v,w in zip(arr,(work._dot(a[0],a[0]),
                        work._dot(a[0],a[1]),work._dot(a[1],a[1])),strict=True)]
            ratios=[abs(v/w) for v,w in zip(arr,den,strict=True)]
            readings.append({k:[float(np.max(r[mask])) for r in ratios] for k,mask in masks.items()})
        result[label]=readings
    return result


def geometry(old,cols,eps,N,start,ids,target,quality,opt):
    h,far,rtol=quality
    par=np.asarray(start,dtype=float).copy()
    modes=[3,13,5]
    targets=[0.,0.,target]
    hist=[]
    for _ in range(int(opt.get("shape_iterations",6))+1):
        pr=Profile(old,cols,eps,N,par,far,h)
        records=[match(pr,j,k,v,rtol) for j,k,v in zip(modes,ids,targets,strict=True)]
        f=np.array([r["local_lambda_correction"] for r in records])
        A=np.array([r["local_lambda_shape_derivative"] for r in records])
        hist.append(dict(parameters=par.tolist(),phase=[r["phase"] for r in records],lambda_corrections=f.tolist()))
        if max(abs(f[:2]))<1.e-10 and abs(f[-1])<max(2.e-14,abs(target)*.0003):
            break
        if max(abs(f))>.05 or _==int(opt.get("shape_iterations",6)):
            break
        delta=np.linalg.solve(A,-f)
        if max(abs(delta))>.002:
            raise ArithmeticError("continued endpoint would leave the received local material chart")
        if np.array_equal(par+delta,par):
            break
        par+=delta
    actual={j:ContinuousMode(pr,j,k,v,rtol) for j,k,v in zip(modes,ids,targets,strict=True)}
    if abs(actual[5].lam-target)>max(2.e-13,.03*abs(target)) or (
            target and target*actual[5].lam<=0):
        raise ArithmeticError("continuous fifth detuning did not reach its requested side")
    return par,pr,actual,dict(quality=list(quality),fit_history=hist,profile=pr.diagnostic,
        fixed_parameters=par.tolist(),modes={str(j):m.record for j,m in actual.items()})


def main(old,cfg,ring,cont,out):
    start=monotonic_ns()
    excluded=0
    opt=cfg["search"].get("two_end_ring",{})
    eps=float(ring["eps"])
    N=int(ring["sharpness"])
    cols=list(ring["center_columns"])
    report=dict(identity=cfg["identity"],eps=eps,ray=ring["ray"],center_columns=cols,targets=[])
    def emit(label,v):
        nonlocal excluded
        t=monotonic_ns()
        print("R935_TWO_END_RING",label,json.dumps(_json_numbers(v),separators=(",",":"),allow_nan=False),flush=True)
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
        level=next(v for v in reversed(cont["levels"]) if v.get("continuous_resonance",{}).get("accepted"))
        raw=next(v for v in reversed(ring["levels"]) if v.get("triple",{}).get("measurement",{}).get("work"))
        dom=level["continuous_resonance"]
        primary=raw["triple"]["measurement"]
        ids=dom["indices"]
        if ids!=raw["triple"]["indices"] or ring["eps"]!=cont["eps"] or ring["ray"]!=cont["ray"]:
            raise ValueError("source artifacts do not track the same released material")
        old_anchor=[primary["ray"]["spectral_equatorial_ratio"],abs(primary["work"]["q"])]
        predicted=primary["work"]["predicted_detuning"]
        quality=opt.get("shape_quality",[.00055,21.,3.e-14])
        grids=opt.get("grids",[[384,9,192],[576,10,256],[768,11,384]])
        design=opt.get("design_grid",grids[-1])
        actual_order=[design]+[q for q in grids if list(q)!=list(design)]
        mults=opt.get("detuning_multipliers",[.5,1.,2.])
        report.update(received_continuous_parameters=dom["parameters"],received_raw_prediction=predicted,
                      material_sturm_indices=ids)
        for mult in mults:
            target=mult*predicted
            par,pr,modes,shape=geometry(old,cols,eps,N,dom["parameters"],ids,target,quality,opt)
            result=dict(multiplier=mult,target=target,shape=shape,readings=[])
            report["targets"].append(result)
            frozen=None
            for n,L,nang in actual_order:
                g=TwoEndGrid(old,cfg,n,L)
                g.ring(par,cols,eps,N)
                g.install(pr,modes,opt)
                work=RingWork(g,nang,[3,13,5],ids,Fraction(old["sigma"]))
                data=work.data([5])
                if not data["roots"]:
                    raise ArithmeticError("the two-ended quartic has no resolved mixed root")
                e3=modes[3].read(np.array([0.]))[0][0]
                e13=modes[13].read(np.array([0.]))[0][0]
                anchor=old_anchor if frozen is None else [frozen["physical_ratio"],frozen["q"]]
                def key(r):
                    k=r["x"]*e13/e3
                    return abs(k-anchor[0])/(.001+abs(anchor[0]))+abs(np.sqrt(r["s"])-anchor[1])/.02
                ray=min(data["roots"],key=key)
                effective_ratio=float(ray["x"]*e13/e3)
                if effective_ratio*anchor[0]<=0:
                    raise ArithmeticError("the two-ended quartic leaves the original real principal ray")
                if frozen is None:
                    frozen=dict(q=float(np.sqrt(ray["s"])),physical_ratio=effective_ratio,
                                primary_L2_x=float(ray["x"]),design_grid=[n,L,nang])
                    result["frozen_affine_material"]=frozen
                value=work.one_pole(LD(frozen["primary_L2_x"]),LD(frozen["q"]))
                stats=g.bvp_log
                reading=dict(grid=[n,L,nang],ray_reread=dict(ratio=effective_ratio,q=float(np.sqrt(ray["s"])),
                             L2_x=float(ray["x"]),all_real=[[v["x"],v["s"]] for v in data["roots"]]),
                         quartic_reciprocity=data["quartic_reciprocity"],work=value,
                         physical_grams=polar_grams(work,LD(frozen["primary_L2_x"]),LD(frozen["q"])),
                         boundary_problems=len(stats),max_two_end_collocation=max(x["relative"] for x in stats),
                         max_unmodified_DCT_operator_defect=max(x["original_DCT_relative_defect"] for x in stats),
                         boundary_problems_by_mode=stats)
                result["readings"].append(reading)
                emit("frozen",dict(target=target,actual_lambda=modes[5].lam,grid=[n,L,nang],
                     O5=value["restored_full"],product=value["pole_subtracted_product"],
                     regular=value["regular"],cubic5=value["cubic5"],ratio=value["normalized_square_ratio"],
                     root=reread(ray,e3,e13),bvp=reading["max_two_end_collocation"]))
                save()
        report["status"]="continuous meridian endpoints and fixed-affine-source refinements measured"
    except (ArithmeticError,ValueError,OverflowError,StopIteration,np.linalg.LinAlgError) as e:
        report["status"]="two-ended physical reading incomplete"
        report["error"]=repr(e)
    raw=save()
    emit("receipt",dict(exclusive_science_ns=report["exclusive_science_ns"],summary_bytes=len(raw),
                       summary_sha256=hashlib.sha256(raw).hexdigest()))


def reread(ray,e3,e13):
    return [float(ray["x"]*e13/e3),float(np.sqrt(ray["s"]))]


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("static","config","ring","continuous","out"):
        p.add_argument("--"+k,type=Path,required=True)
    a=p.parse_args()
    main(*(json.loads(getattr(a,k).read_text()) for k in ("static","config","ring","continuous")),a.out)
