"""Read the same released meridian by two-sided continuous Sturm matching.

The explicit root index is the number of interior nodes.  Its unwrapped phase
is never reassigned to the closest eigenvalue.  The saved width samples,
branch overlaps, affine ray, coefficients and fifth detuning remain the
source of each initial condition.  A refit is separately labelled from a
frozen read.  No fifth work is extrapolated from a spectral determinant.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import make_interp_spline

from r935_overlap_tracked_primary_modes_and_the_released_fifth_ring import _ring_profile
from r935_longdouble_refined_meridian_and_rotation_fields import LD, _fraction, _json_numbers


class Profile:
    """The actual released physical potential and its three parameter rates."""
    def __init__(self, old, cols, eps, sharp, par, far, step):
        width=float(par[2])
        self.xr=float(np.arccosh(1/eps))
        self.far=far
        self.par=np.asarray(par,dtype=float)
        pieces=[(0.,self.xr-1.1,10*step),
                (self.xr-1.1,self.xr+.85,step),
                (self.xr+.85,far,10*step)]
        xx=np.unique(np.concatenate([
            np.linspace(a,b,max(12,1+int(np.ceil((b-a)/h)))) for a,b,h in pieces]))
        # Interleave independent off-grid points in a single vectorized
        # monotone cap inverse. Only original mesh points define the spline.
        test=xx[:-1]+.413*(xx[1:]-xx[:-1])
        x=np.asarray(np.concatenate([xx,test]),dtype=LD)
        z=np.tanh(x)
        u=1/np.cosh(x)
        ring,inverse=_ring_profile(u,z,eps,width,sharp)
        _,g1,g2,w1,w2=ring
        S,t=u*u,z*z
        a=Fraction(old["profile_a"])
        b,d=(sum(map(Fraction,v))/2 for v in old["static_proof"]["rectangle"])
        p0,p1,p2,p3=map(_fraction,(b,1-b+a-d,3*d-a,-2*d))
        v=((p3*t+p2)*t+p1)*t+p0
        vt=(3*p3*t+2*p2)*t+p1
        vtt=6*p3*t+2*p2
        tx=2*z*S
        txx=2*S*(1-3*t)
        ell=vt*tx/(2*v)
        ellx=(vtt*tx*tx+vt*txx)/(2*v)-2*ell*ell
        ell=ell+g1
        ellx=ellx+g2
        w=2*t-1
        one,zero=np.ones_like(x),np.zeros_like(x)
        prev,curr=(zero,zero,zero),(one,zero,zero)
        rates={}
        for i in range(max(cols)+1):
            T,Tw,Tww=curr
            if i in cols:
                ht=-T+2*S*Tw
                htt=-4*Tw+4*S*Tww
                r1=ht*tx/(i+1)**2
                r2=(htt*tx*tx+ht*txx)/(i+1)**2
                rates[i]=(r1,r2)
                c=LD(par[cols.index(i)])
                ell+=c*r1
                ellx+=c*r2
            nxt=(w,one,zero) if i==0 else (
                2*w*T-prev[0],2*T+2*w*Tw-prev[1],4*Tw+2*w*Tww-prev[2])
            prev,curr=curr,nxt
        vals=[ellx+ell*ell]
        vals.extend([rates[i][1]+2*ell*rates[i][0] for i in cols])
        vals.append(w2+2*ell*w1)
        values=np.asarray(vals,dtype=float).T
        self.probe=make_interp_spline(xx,values[:len(xx)],k=9,axis=0)
        defect=np.max(abs(self.probe(test)-values[len(xx):]),axis=0)
        self.diagnostic=dict(mesh_points=len(xx),step=step,far=far,
            off_mesh_value_and_rate_max=defect.tolist(),cap_inverse=inverse)


def match(profile,j,index,lam,rtol):
    """theta=arg(y+i*y'/j), fixed left Neumann and right decaying state."""
    far=profile.far
    mid=.85 if j in (3,13) else profile.xr-.13
    nu=np.sqrt(j*j-lam)
    if not np.isfinite(nu) or nu<=0:
        raise ArithmeticError("target lies outside the decaying polar sector")
    def rhs(x,state):
        th=state[0]
        co,si=np.cos(th),np.sin(th)
        p=profile.probe(x)
        q=(j*j-(j*j-1)*p[0]-lam)/j
        at=-2*co*si*(q+j)
        out=np.empty(5)
        out[0]=q*co*co-j*si*si
        out[1:4]=at*state[1:4]-(j*j-1)*co*co*p[1:4]/j
        out[4]=at*state[4]-co*co/j
        return out
    left=np.zeros(5)
    right=np.zeros(5)
    right[0]=-np.arctan(nu/j)
    right[4]=j/(2*nu*(j*j+nu*nu))
    # The omitted true polar tail tends to a constant-potential end as
    # O(exp(-2*far)). Varying far reads this truncation independently.
    # Force physical sampling on the compact central and narrow polar
    # interfaces; the exponentially quiet free bands may use longer steps.
    def segment(state,start,end):
        cut=sorted({max(min(v,max(start,end)),min(start,end)) for v in
                    [start,end,1.75,profile.xr-1.,profile.xr+.65]},
                   reverse=end<start)
        total=0
        for a,b in zip(cut,cut[1:]):
            center=(a+b)/2
            step=.035 if profile.xr-1.<=center<=profile.xr+.65 else (.08 if center<1.75 else .35)
            sol=solve_ivp(rhs,(a,b),state,method="DOP853",rtol=rtol,
                          atol=rtol*.002,max_step=step)
            if not sol.success:
                raise ArithmeticError("meridian phase evolution failed: "+sol.message)
            state=sol.y[:,-1]
            total+=int(sol.nfev)
        return state,total
    lv,lc=segment(left,0.,mid)
    rv,rc=segment(right,far,mid)
    d=lv-rv
    phase=float(d[0]+index*np.pi)
    dl=float(d[4])
    if not dl<0:
        raise ArithmeticError("signed energy derivative failed for the unwrapped Sturm phase")
    shift=-phase/dl
    jac=-d[1:4]/dl
    return dict(mode=j,index=int(index),target_lambda=float(lam),match_x=float(mid),
                theta_left=float(lv[0]),theta_right=float(rv[0]),phase=phase,
                phase_lambda=dl,phase_parameters=d[1:4].tolist(),
                local_lambda_correction=float(shift),
                local_lambda_shape_derivative=jac.tolist(),evaluations=lc+rc)


def read_level(old,ring,last,cfg,quality,prev_fit,detuned):
    opt=cfg["search"].get("ring_cauchy",{})
    eps=float(ring["eps"])
    sharp=int(ring["sharpness"])
    cols=list(ring["center_columns"])
    step,far,rtol=map(float,quality)
    def shape(p):
        return Profile(old,cols,eps,sharp,p,far,step)
    def read(profile,indices,lam):
        modes=(3,13) if len(indices)==2 else (3,13,5)
        targets=[0.,0.,float(lam)]
        return [match(profile,j,k,targets[i],rtol)
                for i,(j,k) in enumerate(zip(modes,indices,strict=True))]
    def frozen_eigenvalue(profile,j,k,lam,initial):
        # Strict negativity of D_lambda gives an actual energy bracket. A
        # linear correction alone may be very wrong beyond a separated well.
        eps_abs=max(float(opt.get("absolute_energy_tolerance",5.e-14)),abs(lam)*2.e-7)
        h=max(4*abs(initial["local_lambda_correction"]),4*eps_abs)
        left=right=initial
        best=initial
        direction=1 if initial["phase"]>0 else -1
        def resolved(r):
            return abs(r["phase"])<float(opt.get("phase_tolerance",1.e-9)) and abs(r["local_lambda_correction"])<eps_abs
        for _ in range(10):
            if resolved(best):
                break
            target=lam+direction*h
            if target>=j*j:
                target=(j*j+lam)/2
            other=match(profile,j,k,target,rtol)
            if abs(other["phase"])<abs(best["phase"]):
                best=other
            if direction>0:
                right=other
            else:
                left=other
            if left["phase"]>=0>=right["phase"]:
                break
            h*=3
            if h>j*j:
                break
        bracketed=left["phase"]>=0>=right["phase"]
        if bracketed:
            for _ in range(12):
                if resolved(best):
                    break
                lo,hi=left["target_lambda"],right["target_lambda"]
                target=best["target_lambda"]+best["local_lambda_correction"]
                if not lo<target<hi:
                    target=(lo+hi)/2
                m=match(profile,j,k,target,rtol)
                if abs(m["phase"])<abs(best["phase"]):
                    best=m
                if m["phase"]>0:
                    left=m
                else:
                    right=m
        return dict(accepted=bool(resolved(best)),eigenvalue=best["target_lambda"],
                    phase=best["phase"],last_energy_correction=best["local_lambda_correction"],
                    bracket=([left["target_lambda"],right["target_lambda"]] if bracketed else None),
                    absolute_energy_tolerance=eps_abs)
    def fit(seed,ids,lam):
        p=np.asarray(seed,dtype=float).copy()
        n=len(ids)
        modes=(3,13) if n==2 else (3,13,5)
        normscale=np.asarray([j*j-1 for j in modes],dtype=float)
        tol=float(opt.get("normalized_tolerance",6.e-13))
        if lam:
            tol=min(tol,max(abs(lam)*.015/24,float(opt.get("minimum_tolerance",2.e-15))))
        def entries(pp):
            profile=shape(pp)
            records=read(profile,ids,lam)
            f=np.asarray([r["local_lambda_correction"] for r in records])/normscale
            J=np.asarray([r["local_lambda_shape_derivative"][:n] for r in records])/normscale[:,None]
            return records,f,J,profile.diagnostic
        cap=np.asarray([.12,.12,.025])[:n]
        rows,f,J,info=entries(p)
        hist=[]
        for iteration in range(int(opt.get("newton_steps",9))+1):
            norm=float(max(abs(f)))
            sv=np.linalg.svd(J,compute_uv=False)
            hist.append([norm,float(sv[-1])])
            # A tiny eigenvalue correction at a near-singular phase does
            # not show it is a zero: require small *actual phase* as well.
            phase=max(abs(r["phase"]) for r in rows)
            if norm<=tol and phase<=float(opt.get("phase_tolerance",1.e-9)):
                break
            if iteration==int(opt.get("newton_steps",9)) or sv[-1]<1.e-11*sv[0]:
                break
            dp=np.linalg.solve(J,-f)
            dp/=max(1.,max(abs(dp)/cap))
            for h in (1.,.5,.25,.125,.0625,.03125):
                trial=p.copy()
                trial[:n]+=h*dp
                if not .17<trial[2]<.53 or max(abs(trial[:2]))>.9:
                    continue
                nxt,nf,nJ,ni=entries(trial)
                # For the same fixed nodal indices, scaled phase sign is
                # monotone in energy. Never switch to a closer phase modulo pi.
                if max(abs(nf))<norm and max(abs(r["phase"]) for r in nxt)<=max(1.2*phase,1.e-9):
                    rows,f,J,info,p=nxt,nf,nJ,ni,trial
                    break
            else:
                break
        result=dict(parameters=p.tolist(),indices=list(ids),target_lambda=float(lam),
            accepted=bool(max(abs(f))<=tol and max(abs(r["phase"]) for r in rows)<=
                          float(opt.get("phase_tolerance",1.e-9))),
            history=hist,normalized_tolerance=tol,matches=rows,profile=info)
        if n==3:
            A=np.asarray([r["local_lambda_shape_derivative"] for r in rows])
            if np.linalg.cond(A[:2,:2])<1.e11:
                central=np.linalg.solve(A[:2,:2],-A[:2,2])
                result["central_slopes_at_fixed_primary"]=central.tolist()
                result["fifth_width_slope_at_fixed_primary"]=float(A[2,2]+A[2,:2]@central)
        return result
    output=dict(quality=list(quality),frozen_inputs=[])
    source=last.get("triple")
    if prev_fit is not None:
        seed,ids=prev_fit["parameters"],prev_fit["indices"]
    elif source and "indices" in source:
        seed,ids=source["parameters"],source["indices"]
    else:
        # Reuse the actual primary fits. A missing DCT fifth bracket is not
        # manufactured by changing index; test continuous signed faces with
        # their original measured ring masses and identical central selections.
        candidates=[]
        for row in last.get("width_samples",[]):
            if row.get("accepted"):
                a=fit(row["parameters"],row["indices"],0.)
                if not a["accepted"]:
                    continue
                profile=shape(a["parameters"])
                c5=[(v,match(profile,5,v["index"],0.,rtol))
                    for v in row["overlaps_after"]["5"]]
                candidates.append((a,c5))
        output["continued_primary_faces"]=[dict(fit=a,fifth=[m for _,m in cs]) for a,cs in candidates]
        choices=[]
        for (a,aa),(b,bb) in zip(candidates,candidates[1:]):
            if a["indices"]!=b["indices"]:
                continue
            for (va,ma),(vb,mb) in zip(aa,bb,strict=True):
                if ma["index"]==mb["index"] and ma["phase"]*mb["phase"]<=0:
                    choices.append((min(va["ring_mass"],vb["ring_mass"]),a,b,ma,mb))
        if not choices:
            return dict(**output,status="no resolved same-index continuous fifth crossing"),None
        score,a,b,ma,mb=max(choices,key=lambda item:item[0])
        h=-ma["phase"]/(mb["phase"]-ma["phase"]) if mb["phase"]!=ma["phase"] else .5
        seed=((1-h)*np.asarray(a["parameters"])+h*np.asarray(b["parameters"])).tolist()
        ids=a["indices"]+[ma["index"]]
        output["continued_fifth_bracket"]=dict(mass=score,faces=[ma,mb],parameters=[a["parameters"],b["parameters"]])
    if prev_fit is not None:
        if source and list(source["indices"])!=list(ids):
            return dict(**output,status="the saved continuation changes Sturm indices"),None
        seed=prev_fit["parameters"]
    seen=set()
    def freeze(label,p,lam):
        key=(*map(float,p),float(lam))
        if key in seen:
            return
        seen.add(key)
        g=shape(p)
        matches=read(g,ids,lam)
        if opt.get("solve_frozen_energy",True):
            for r in matches:
                r["continuous_energy"]=frozen_eigenvalue(g,r["mode"],r["index"],r["target_lambda"],r)
        output["frozen_inputs"].append(dict(label=label,parameters=list(p),indices=list(ids),
            target_lambda=float(lam),profile=g.diagnostic,matches=matches))
    if source:
        freeze("source_DCT_resonance",source["parameters"],0.)
    if prev_fit is not None:
        freeze("preceding_Cauchy_resonance",seed,0.)
    for item in detuned:
        if item["indices"]==ids:
            freeze(item["label"],item["parameters"],item["lambda5"])
    triple=fit(seed,ids,0.)
    output["continuous_resonance"]=triple
    output["continuous_detuned"]=[]
    if triple["accepted"]:
        for item in detuned:
            if item["indices"]!=ids or item["lambda5"]==0:
                continue
            output["continuous_detuned"].append(dict(label=item["label"],
                fit=fit(triple["parameters"],ids,item["lambda5"])))
    output["status"]="continuous resonance resolved" if triple["accepted"] else "unresolved continuous resonance"
    return output,triple if triple["accepted"] else None


def main(old,cfg,ring,out):
    start=monotonic_ns()
    excluded=0
    output=dict(identity=cfg["identity"],eps=ring["eps"],ray=ring["ray"],levels=[])
    def emit(label,obj):
        nonlocal excluded
        t=monotonic_ns()
        print("R935_RING_CAUCHY",label,json.dumps(_json_numbers(obj),separators=(",",":"),allow_nan=False),flush=True)
        excluded+=monotonic_ns()-t
    def save():
        nonlocal excluded
        t=monotonic_ns()
        output["exclusive_science_ns"]=t-start-excluded
        out.mkdir(parents=True,exist_ok=True)
        raw=(json.dumps(_json_numbers(output),separators=(",",":"),allow_nan=False)+"\n").encode()
        (out/"summary.tmp").write_bytes(raw)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-t
        return raw
    try:
        levels=[v for v in ring["levels"] if v.get("width_samples")]
        if not levels:
            raise ValueError("source did not record a width face")
        # Prefer the most refined grid containing the actually resolved triple.
        pick=next((v for v in reversed(levels) if v.get("triple",{}).get("fit",{}).get("reached")),levels[-1])
        output["source_grid"]=pick["grid"]
        detuned=[]
        for row in pick.get("detuned",[])+pick.get("same_side_root_refinements",[]):
            measurement=row.get("measurement",{})
            if "work" in measurement and measurement["work"]["restored_full"] is not None:
                work=measurement["work"]
                detuned.append(dict(label="source_detuned",parameters=measurement["actual_parameters"],
                    indices=measurement["indices"],lambda5=work["lambda5"],O5=work["restored_full"]))
        if detuned:
            detuned=[min(detuned,key=lambda e:abs(e["O5"]))]
        output["source_detuned"]=detuned
        prev=None
        for quality in cfg["search"].get("ring_cauchy",{}).get("levels",[
                [.005,15,3.e-11],[.0025,17,8.e-13],[.00125,19,5.e-14]]):
            report,found=read_level(old,ring,pick,cfg,quality,prev,detuned)
            output["levels"].append(report)
            result=report.get("continuous_resonance",{})
            emit("quality",dict(grid=pick["grid"],quality=quality,status=report["status"],
                par=result.get("parameters"),slope=result.get("fifth_width_slope_at_fixed_primary"),
                frozen=[(x["label"],[z["local_lambda_correction"] for z in x["matches"]])
                        for x in report["frozen_inputs"]]))
            if found is not None:
                prev=found
            save()
        output["status"]="finished signed continuous phase reads"
    except (ValueError,ArithmeticError,OverflowError,np.linalg.LinAlgError) as e:
        output["status"]="continuous phase read incomplete"
        output["error"]=repr(e)
    raw=save()
    emit("receipt",dict(exclusive_science_ns=output["exclusive_science_ns"],summary_bytes=len(raw),
                       summary_sha256=hashlib.sha256(raw).hexdigest()))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    for key in ("static","config","ring","out"):
        parser.add_argument("--"+key,type=Path,required=True)
    args=parser.parse_args()
    main(json.loads(args.static.read_text()),json.loads(args.config.read_text()),
         json.loads(args.ring.read_text()),args.out)
