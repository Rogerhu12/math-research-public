"""Track the central 3/13 eigenfunctions and the localized fifth polar ring.

All central overlaps are measured on the actual deformed meridian. A fifth
bracket requires one fixed Sturm index and matching primary selections on
both faces. A successful finite spectral fit is followed by the actual-mean
quartic and the one-pole weak fifth work on the same material.
"""
import argparse
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np
from scipy.fft import dct
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.special import expit

from r935_longdouble_refined_meridian_and_rotation_fields import (
    LD, LongDoubleRefinedGrid, RefinedAction, _json_numbers,
)


def _ring_profile(u,z,eps,width,N):
    target=np.log(np.asarray(u,dtype=float)/eps)
    lo=min(-3.,float(np.min(target)-width-1.))
    hi=max(2.,float(np.max(target)+1.))
    def data(t):
        a=2*N*(t+width)
        b=2*N*t
        sa,sb=expit(a),expit(b)
        gamma=np.exp(2*width+(np.logaddexp(0,b)-np.logaddexp(0,a))/N)
        kappa=1+2*(sb-sa)
        loggL=2*(1-sa)
        return gamma,kappa,loggL,sa,sb
    def ode(t,y):
        gamma,_,loggL,_,_=data(t)
        return 2*(gamma-y[0]),2*(gamma*loggL-y[1])
    gi=np.exp(2*width)
    sol=solve_ivp(ode,(lo,hi),[gi,2*gi],method="DOP853",dense_output=True,
                  rtol=6.e-14,atol=2.e-15,max_step=min(.04,2./N))
    if not sol.success:
        raise ArithmeticError("polar average evolution failed")
    # F'=gamma/avg>0. The interpolation is only a seed for actual Newton
    # inversion of the dense monotone average, never the measured profile.
    ts=np.linspace(lo,hi,max(320,int((hi-lo)*80)))
    ss=ts+np.log(sol.sol(ts)[0])/2
    t=np.interp(target,ss,ts)
    for _ in range(5):
        avg,_=sol.sol(t)
        gamma,*_=data(t)
        t-= (t+.5*np.log(avg)-target)*avg/gamma
    avg,avgL=sol.sol(t)
    gamma,kappa,loggL,sa,sb=data(t)
    mismatch=float(np.max(abs(t+.5*np.log(avg)-target)))
    if mismatch>2.e-12 or np.min(avg)<=0:
        raise ArithmeticError("the monotone ring-coordinate inverse was not resolved")
    delta=np.asarray(avg/gamma,dtype=LD)
    tl=np.asarray(-avgL/(2*gamma),dtype=LD)
    kappa=np.asarray(kappa,dtype=LD)
    dl=delta*(-2*tl-np.asarray(loggL,dtype=LD)-(kappa-1)*tl)
    kl=4*N*(np.asarray(sb*(1-sb)-sa*(1-sa),dtype=LD)*tl-
            np.asarray(sa*(1-sa),dtype=LD))
    a0=np.asarray(t-target,dtype=LD)
    a1=-z*(delta-1)
    a2=z*z*delta*(2-(1+kappa)*delta)-u*u*(delta-1)
    l1=-z*dl
    l2=z*z*((2-2*(1+kappa)*delta)*dl-kl*delta*delta)-u*u*dl
    return (a0,a1,a2,l1,l2),dict(max_log_coordinate_residual=mismatch,
        minimum_positive_slope=float(np.min(gamma/avg)),ode_evaluations=int(sol.nfev))


class ReleasedGrid(LongDoubleRefinedGrid):
    def ring(self,par,pair,eps,N):
        c=np.zeros(len(self.basis),dtype=LD)
        c[pair]=np.asarray(par[:2],dtype=LD)
        self.set(c)
        width=float(par[2])
        key=eps,width,N
        # Reusing a width across the primary Newton steps leaves its exact
        # cap unchanged; set() has already cleared all physical inverses.
        if getattr(self,"_last_ring",None)!=key:
            self._ring_terms,self.ring_diagnostic=_ring_profile(self.u,self.z,eps,width,N)
            self._last_ring=key
        a0,a1,a2,dl1,dl2=self._ring_terms
        oldl=self.l
        self.V*=np.exp(a0)
        self.l=oldl+a1
        self.potential+=a2+self.l*self.l-oldl*oldl
        self.rho=self.u*self.V
        self.rhox=self.rho*(self.l-self.z)
        self.dp=np.vstack(((self.d2+2*self.l*self.d1)[pair],dl2+2*self.l*dl1))


class RingWork(RefinedAction):
    def one_pole(self,x,q):
        g=self.g
        P=np.asarray([LD(self.sigma)+q,LD(self.sigma)-q,1],dtype=LD)
        V=self.first[3]+x*self.first[13]
        W=self.second(self.strain(V,V,P,True))
        U,units,rep=self.response(self.strain(V,W,P))
        Q=self._pure(W,P)
        Qx=2*self._dot_p(W[3],W[1],P)
        physical=4*np.arccos(LD(-1))*np.sqrt(P[0]*P[1])
        def reading(direction,base):
            E4=self._bilinear(V,direction,P)
            gx=2*(self._dot_p(V[3],direction[1],P)+
                  self._dot_p(V[1],self._angular_rate(direction[0]),P))
            if base:
                E4=self._sum_strains(E4,Q)
                gx+=Qx
            Z=self._fourth(E4,gx)
            E5=self._sum_strains(self._bilinear(V,Z,P),self._bilinear(W,direction,P))
            d=self._primary_density(E5,3,physical)+x*self._primary_density(E5,13,physical)
            return g.dx*np.sum(d,dtype=LD),g.dx*np.sum(abs(d),dtype=LD)
        reg,absolute=reading(U,True)
        unit,_=reading(units[5],False)
        a=LD(rep["5"]["rhs_projection"])
        lam=LD(rep["5"]["eigenvalue"])
        residue=a*unit
        product=lam*reg+residue
        return dict(x=float(x),q=float(q),regular=float(reg),absolute_regular=float(absolute),
                    unit=float(unit),cubic5=float(a),lambda5=float(lam),residue=float(residue),
                    pole_subtracted_product=float(product),
                    restored_full=(float(product/lam) if abs(lam)>LD("1e-15") else None),
                    predicted_detuning=(float(-residue/reg) if reg else None),
                    normalized_square_ratio=(float(unit/(24*a)) if a else None),
                    expected_square_ratio=float(-3*physical),
                    projections=rep,sampled_axis=self.radius_check(float(q)))


def _states(grid,j,indices,ref,center_mask,ring_mask):
    lo,hi=min(indices),max(indices)
    vals,vec=eigh(grid.matrix(j),subset_by_index=(lo,hi),check_finite=False,driver="evr")
    r=np.asarray(ref,dtype=float)
    nr=np.linalg.norm(r[center_mask])
    records=[]
    for idx in indices:
        y=vec[:,idx-lo]
        core=np.linalg.norm(y[center_mask])
        overlap=abs(float(y[center_mask]@r[center_mask]))/max(1.e-100,nr)
        records.append(dict(index=idx,raw_eigenvalue=float(vals[idx-lo]),
            center_overlap=overlap,center_cosine=overlap/max(core,1.e-100),
            center_mass=float(core*core),ring_mass=float(y[ring_mask]@y[ring_mask])))
    return records


def run(old,cfg,out,eps,ray):
    begin,excluded=monotonic_ns(),0
    opt=cfg["search"].get("released_ring",{})
    N=int(opt.get("sharpness",40))
    doc=dict(identity=cfg["identity"],static=cfg["static"],eps=eps,ray=ray,sharpness=N,
             levels=[],status="continuing")
    def io(fn):
        nonlocal excluded
        now=monotonic_ns()
        try:
            return fn()
        finally:
            excluded+=monotonic_ns()-now
    def emit(label,value):
        io(lambda:print("R935_RELEASED_RING",eps,ray,label,
                        json.dumps(_json_numbers(value),separators=(",",":"),allow_nan=False),flush=True))
    def save():
        doc["exclusive_science_ns"]=monotonic_ns()-begin-excluded
        def write():
            out.mkdir(parents=True,exist_ok=True)
            raw=(json.dumps(_json_numbers(doc),separators=(",",":"),allow_nan=False)+"\n").encode()
            (out/"summary.tmp").write_bytes(raw)
            (out/"summary.tmp").replace(out/"summary.json")
        io(write)
    frozen=None
    previous_ids=None
    try:
        old_ray=old["mixed_roots"][ray]
        canonical=float(sum(map(Fraction,old_ray["mixed_ratio"]))/2)
        old_q=float(np.sqrt(float(sum(map(Fraction,old_ray["q_squared"]))/2)))
        doc["original_ray"]=dict(canonical_ratio=canonical,q=old_q)
        for nn,L,angles in opt.get("grids",[[384,9,192],[576,10,256],[768,11,384]]):
            g=ReleasedGrid(old,cfg,nn,L)
            base=[g.closest(j) for j in (3,13)]
            if base[0]!=0:
                raise ArithmeticError("reference threefold ground was not selected")
            refs={j:g.mode(j,i)[1] for j,i in zip((3,13),base,strict=True)}
            vals,vec=eigh(g.matrix(5),subset_by_index=(0,17),check_finite=False,driver="evr")
            if vals[-1]<=0:
                raise ArithmeticError("reference fifth negative count unresolved")
            fifth_center=int(np.sum(vals<0))
            refs[5]=vec[:,min(fifth_center,len(vals)-1)]
            A=np.array([g.mode(j,i)[2] for j,i in zip((3,13),base,strict=True)])
            if previous_ids is None:
                pair=list(max(itertools.combinations(range(min(6,len(g.basis))),2),
                              key=lambda ix:abs(np.linalg.det(A[:,ix]))))
            else:
                pair=doc["center_columns"]
            doc["center_columns"]=pair
            center_mask=g.x<=max(.8,min(2.4,float(np.arccosh(1/eps))-1.1))
            ring_x=float(np.arccosh(1/eps))
            ring_mask=abs(g.x-ring_x)<=1.15
            scans={3:list(range(0,3)),13:list(range(max(0,base[1]-1),base[1]+4)),
                   5:list(range(max(0,fifth_center-1),fifth_center+4))}
            def track():
                states={str(j):_states(g,j,ii,refs[j],center_mask,ring_mask)
                        for j,ii in scans.items()}
                ids=[max(states[str(j)],key=lambda a:a["center_overlap"])["index"] for j in (3,13)]
                return ids,states
            level=dict(grid=[nn,L,angles],unmodified_primary_indices=base,
                expected_sharp_separated_primary_indices=[base[0],base[1]+1],
                central_fifth_negative_count=fifth_center,
                center_overlap_x_limit=float(max(g.x[center_mask])),
                ring_window=[ring_x-1.15,ring_x+1.15],width_samples=[],detuned=[])
            doc["levels"].append(level)
            spec_tol=float(opt.get("normalized_tolerance",3.e-11))
            def fit(seed,ids,target=None):
                par=np.asarray(seed,dtype=float).copy()
                modes=(3,13) if target is None else (3,13,5)
                nr=len(modes)
                target_v=np.zeros(nr)
                if target is not None:
                    target_v[2]=target/24
                tol=spec_tol
                if target is not None and target!=0:
                    tol=min(tol,max(float(opt.get("minimum_normalized_tolerance",3.e-17)),
                                    .015*abs(target)/24))
                history=[]
                for iteration in range(int(opt.get("fit_iterations",14))+1):
                    g.ring(par,pair,eps,N)
                    f,A=g.equations(modes,ids[:nr])
                    f-=target_v
                    norm=float(np.max(abs(f)))
                    J=A[:,:nr]
                    sv=np.linalg.svd(J,compute_uv=False)
                    history.append([norm,float(sv[-1])])
                    if norm<tol:
                        break
                    if iteration==int(opt.get("fit_iterations",14)) or sv[-1]<=1.e-12*sv[0]:
                        break
                    dp=np.linalg.solve(J,-f)
                    caps=np.asarray([.18,.18,.025])[:nr]
                    dp/=max(1.,float(np.max(abs(dp)/caps)))
                    for h in (1.,.5,.25,.125,.0625,.03125,.015625):
                        pp=par.copy()
                        pp[:nr]+=h*dp
                        if not .17<pp[2]<.53 or max(abs(pp[:2]))>.9:
                            continue
                        g.ring(pp,pair,eps,N)
                        ff,_=g.equations(modes,ids[:nr])
                        if max(abs(ff-target_v))<norm:
                            par=pp
                            break
                    else:
                        break
                g.ring(par,pair,eps,N)
                f,_=g.equations(modes,ids[:nr])
                return par,dict(normalized=(f-target_v).tolist(),history=history,
                    reached=bool(max(abs(f-target_v))<tol),target=target,normalized_tolerance=tol,
                    coordinate_inverse=g.ring_diagnostic)
            def prim(width,guess):
                pp=[guess[0],guess[1],width]
                g.ring(pp,pair,eps,N)
                ids0,before=track()
                pp,fitrec=fit(pp,ids0)
                ids1,after=track()
                good=fitrec["reached"] and ids0==ids1
                return dict(parameters=pp.tolist(),indices=ids0,tracked_after=ids1,fit=fitrec,
                    overlaps_before=before,overlaps_after=after,accepted=bool(good))
            def measure(par,indices,anchor):
                g.ring(par,pair,eps,N)
                work=RingWork(g,angles,[3,13,5],indices,Fraction(old["sigma"]))
                data=work.data([5])
                options=data["roots"]
                if not options:
                    return dict(unresolved="no admissible mixed ray",quartic=data)
                def dist(r):
                    return abs(r["spectral_equatorial_ratio"]-anchor[0])/(.015+abs(anchor[0]))+abs(np.sqrt(r["s"])-anchor[1])/.02
                rr=min(options,key=dist)
                q=float(np.sqrt(rr["s"]))
                if anchor[0]*rr["spectral_equatorial_ratio"]<=0:
                    return dict(unresolved="the tracked mixed ray was not resolved",quartic=data)
                value=work.one_pole(LD(rr["x"]),LD(q))
                return dict(ray=rr,work=value,all_real_roots=[
                    [v["spectral_equatorial_ratio"],v["s"]] for v in options],
                    quartic_reciprocity=data["quartic_reciprocity"],
                    actual_parameters=list(map(float,par)),indices=indices)
            if frozen is not None:
                g.ring(frozen["parameters"],pair,eps,N)
                ids_now,states=track()
                reread=dict(parameters=frozen["parameters"],indices=frozen["indices"],
                            primary_overlap_indices=ids_now,overlaps=states)
                if ids_now==frozen["indices"][:2]:
                    work=RingWork(g,angles,[3,13,5],frozen["indices"],Fraction(old["sigma"]))
                    # Exactly the same physical q and the same equatorially
                    # normalized primary ratio; the L2 basis changes with grid.
                    eq={j:float(np.sqrt(LD(2)/g.n)*np.sum(dct(work.y[j],type=4,norm="ortho")))
                        for j in (3,13)}
                    hold_x=frozen["canonical_ratio"]*eq[3]/eq[13]
                    reread["fixed_affine_work"]=work.one_pole(LD(hold_x),LD(frozen["q"]))
                level["unrefitted_previous_material"]=reread
                emit("fixed_previous",dict(indices=ids_now,work=reread.get("fixed_affine_work")))
            widths=sorted(set(float(v) for v in opt.get("widths",[.265,.285,.305,.32,.335,.35,.365])))
            seed=[0.,0.] if frozen is None else frozen["parameters"][:2]
            for width in widths:
                row=prim(width,seed)
                level["width_samples"].append(row)
                if row["accepted"]:
                    seed=row["parameters"][:2]
                emit("primary_width",dict(n=nn,width=width,ids=row["indices"],
                     accepted=row["accepted"],fifth=[(a["index"],a["raw_eigenvalue"],a["ring_mass"])
                            for a in row["overlaps_after"]["5"]]))
            brackets=[]
            for a,b in zip(level["width_samples"],level["width_samples"][1:]):
                if not(a["accepted"] and b["accepted"] and a["indices"]==b["indices"]):
                    continue
                for va,vb in zip(a["overlaps_after"]["5"],b["overlaps_after"]["5"],strict=True):
                    if va["index"]==vb["index"] and va["raw_eigenvalue"]*vb["raw_eigenvalue"]<=0:
                        brackets.append((min(va["ring_mass"],vb["ring_mass"]),a,b,va,vb))
            level["fifth_brackets"]=[dict(widths=[a["parameters"][2],b["parameters"][2]],
                        primary_indices=a["indices"],fifth_index=va["index"],
                        largest_ring_mass_at_both_faces=all(v["ring_mass"]>=max(z["ring_mass"] for z in row["overlaps_after"]["5"])-1.e-12 for row,v in ((a,va),(b,vb))),
                        faces=[va["raw_eigenvalue"],vb["raw_eigenvalue"]],min_ring_mass=score)
                        for score,a,b,va,vb in brackets]
            if not brackets:
                level["status"]="no fixed-index fifth crossing between two resolved primary fits"
                save()
                continue
            score,a,b,va,vb=max(brackets,key=lambda t:t[0])
            ids=a["indices"]+[va["index"]]
            if previous_ids is not None and ids!=previous_ids:
                level["status"]="new grid selects a different Sturm state; retained without merging"
                save()
                continue
            previous_ids=ids
            s=-va["raw_eigenvalue"]/(vb["raw_eigenvalue"]-va["raw_eigenvalue"])
            seed=(1-s)*np.asarray(a["parameters"])+s*np.asarray(b["parameters"])
            pp,fitrec=fit(seed,ids,0.)
            track_ids,states=track()
            level["triple"]=dict(parameters=pp.tolist(),indices=ids,fit=fitrec,
                                 tracked_after=track_ids,overlaps=states)
            if not fitrec["reached"] or track_ids!=ids[:2]:
                level["status"]="triple spectrum or central branch unresolved"
                save()
                continue
            anchor=[canonical,old_q] if frozen is None else [frozen["canonical_ratio"],frozen["q"]]
            meas=measure(pp,ids,anchor)
            level["triple"]["measurement"]=meas
            if "work" not in meas:
                level["status"]=meas["unresolved"]
                save()
                continue
            pred=meas["work"]["predicted_detuning"]
            base_anchor=[meas["ray"]["spectral_equatorial_ratio"],abs(meas["work"]["q"])]
            picked=meas
            if pred is not None and pred!=0:
                limit=float(opt.get("outer_detuning",.035))
                for target in sorted({float(np.sign(pred)*min(limit,abs(pred)*v))
                        for v in opt.get("detuning_multipliers",[.3,1.,3.])}):
                    par,fr=fit(pp,ids,target)
                    real,ost=track()
                    state=dict(parameters=par.tolist(),fit=fr,primary_overlap_indices=real)
                    if fr["reached"] and real==ids[:2]:
                        state["measurement"]=measure(par,ids,base_anchor)
                    level["detuned"].append(state)
                eligible=[row["measurement"] for row in level["detuned"] if
                    "work" in row.get("measurement",{}) and
                    row["measurement"]["work"]["lambda5"]*pred>0]
                eligible.sort(key=lambda m:m["work"]["lambda5"])
                level["same_side_actual_intervals"]=[
                    dict(lambdas=[a["work"]["lambda5"],b["work"]["lambda5"]],
                         product_faces=[a["work"]["pole_subtracted_product"],b["work"]["pole_subtracted_product"]],
                         parameters=[a["actual_parameters"],b["actual_parameters"]])
                    for a,b in zip(eligible,eligible[1:]) if
                    a["work"]["pole_subtracted_product"]*b["work"]["pole_subtracted_product"]<=0]
                level["same_side_root_refinements"]=[]
                for left,right in zip(eligible,eligible[1:]):
                    wa,wb=left["work"],right["work"]
                    if wa["pole_subtracted_product"]*wb["pole_subtracted_product"]>0:
                        continue
                    refined=[]
                    for _ in range(int(opt.get("root_steps",6))):
                        la,lb=wa["lambda5"],wb["lambda5"]
                        fa,fb=wa["pole_subtracted_product"],wb["pole_subtracted_product"]
                        if fa==0 or fb==0 or fb==fa:
                            break
                        h=float(np.clip(-fa/(fb-fa),.12,.88))
                        trial=(1-h)*np.asarray(left["actual_parameters"])+h*np.asarray(right["actual_parameters"])
                        target=(1-h)*la+h*lb
                        par,fr=fit(trial,ids,target)
                        actual,_=track()
                        record=dict(parameters=par.tolist(),fit=fr,primary_overlap_indices=actual,
                                    parent_lambdas=[la,lb],parent_products=[fa,fb])
                        level["same_side_root_refinements"].append(record)
                        if not fr["reached"] or actual!=ids[:2]:
                            break
                        next_m=measure(par,ids,base_anchor)
                        record["measurement"]=next_m
                        if "work" not in next_m:
                            break
                        wn=next_m["work"]
                        if not la<wn["lambda5"]<lb:
                            break
                        refined.append(next_m)
                        if wn["pole_subtracted_product"]*fa<=0:
                            right,wb=next_m,wn
                        else:
                            left,wa=next_m,wn
                    eligible=eligible+refined
                    break
                finite=[m for m in eligible if m["work"]["restored_full"] is not None]
                if finite:
                    picked=min(finite,key=lambda m:abs(m["work"]["restored_full"]))
            frozen=dict(parameters=picked["actual_parameters"],indices=ids,q=picked["work"]["q"],
                        canonical_ratio=picked["ray"]["spectral_equatorial_ratio"])
            level.update(selected=frozen,status="actual fixed-index ring and physical response measured")
            emit("triple",dict(n=nn,ids=ids,parameters=pp.tolist(),fit=fitrec,work=meas["work"],
                  selected=frozen,same_side=level.get("same_side_actual_intervals",[])))
            save()
        doc["status"]="finished finite shaping and fixed-input rereads; inspect actual spectra, work and thickness"
    except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as err:
        doc["status"]="finite ring reading incomplete"
        doc["error"]=repr(err)
        emit("failure",doc["error"])
    finally:
        save()
        raw=(out/"summary.json").read_bytes()
        emit("receipt",dict(exclusive_science_ns=doc["exclusive_science_ns"],
             summary_sha256=hashlib.sha256(raw).hexdigest(),summary_bytes=len(raw)))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("static","config","out"):
        p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--eps",type=float,required=True)
    p.add_argument("--ray",type=int,choices=(0,1,2),required=True)
    a=p.parse_args()
    run(json.loads(a.static.read_text()),json.loads(a.config.read_text()),a.out,a.eps,a.ray)
