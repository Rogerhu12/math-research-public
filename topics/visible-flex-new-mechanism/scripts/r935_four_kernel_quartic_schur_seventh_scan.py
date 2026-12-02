"""Four-kernel quartic Schur coefficient for the leading balanced seventh work.

The center and every trial profile satisfy four numerical zero-eigenvalue
equations on the specified grid. Each row is a separate candidate metric.
No time-dependent metric variation or closed isometric family is produced.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np

from r935_longdouble_refined_meridian_and_rotation_fields import (
    LD, LongDoubleRefinedGrid, RefinedAction, _json_numbers,
)


class SchurWorks(RefinedAction):
    def _pair_ld(self, strain, j):
        g = self.g
        E, J, G = self._parts(strain, j)
        y = self.y[j]
        mat = j*y*(E+(g.potential-1)*G)/2+(g.l*y-self.ys[j])*J
        return g.dx*np.sum(mat/(g.V*g.u**2), dtype=LD)

    def _mixed_field(self, V, Y, tensor, highest):
        previous = self.even
        self.even = tuple(range(0, highest+1, 2))
        try:
            return self.second(self.strain(V, Y, tensor))
        finally:
            self.even = previous

    def _covector_derivative(self, V, W, Y, tensor, highest, tests):
        dW = self._mixed_field(V, Y, tensor, highest)
        dT = self._sum_strains(self._bilinear(Y, W, tensor),
                               self._bilinear(V, dW, tensor))
        return {j:LD(j*j-1)*self._pair_ld(dT,j)/j for j in tests}

    def schur(self, ray, extra):
        k, ell = extra
        x, q = LD(ray["x"]), np.sqrt(LD(ray["s"]))
        V = self.first[3]+x*self.first[13]
        tensor = np.array([LD(self.sigma)+q, LD(self.sigma)-q, LD(1)])
        W = self.second(self.strain(V, V, tensor, True))
        T = self._bilinear(V, W, tensor)
        A = {j:self._pair_ld(T,j) for j in (3,13,k,ell)}
        weights = {j:(j*j-1)*A[j]*A[j] for j in extra}
        if min(weights.values()) <= 0:
            raise ArithmeticError("a secondary coupling vanishes at this selected ray")
        s0 = weights[k]/(weights[k]+weights[ell])
        # Positive lambda_k=eps*s, negative lambda_l=-eps*(1-s).
        # A restored unit has beta=y, but V_j has beta=-y/j.
        v = {k:-k*A[k]/s0, ell:ell*A[ell]/(1-s0)}
        S = v[k]*self.first_field(k)+v[ell]*self.first_field(ell)
        tests = (13,k,ell)
        # All 3/13 x 21/29 modes in W(V,S) lie below or at 44.
        hS = self._covector_derivative(V, W, S, tensor, 13+max(extra)+2, tests)
        hK = self._covector_derivative(V, W, self.first[13], tensor, 28, tests)
        Hss = sum(v[j]*hS[j] for j in extra)
        Hks = hS[13]
        Hsk = sum(v[j]*hK[j] for j in extra)
        Hkk = hK[13]
        if Hkk == 0:
            raise ArithmeticError("the primary angular Hessian vanishes")
        correction = Hks*Hks/Hkk
        chi = Hss-correction
        phys = 16*np.arccos(LD(-1))*np.sqrt(tensor[0]*tensor[1])
        orth = sum(v[j]*LD(j*j-1)*A[j]/j for j in extra)
        return dict(x=float(x),q=float(q),squared_q=float(q*q),
            primary_cubic={str(j):float(A[j]) for j in (3,13)},
            secondary_cubic={str(j):float(A[j]) for j in extra},
            balanced_s=float(s0), limiting_secondary={str(j):float(v[j]) for j in extra},
            secondary_orthogonality=float(orth),
            H_ss=float(Hss),H_ks=float(Hks),H_sk=float(Hsk),H_kk=float(Hkk),
            H_kk_from_primary_quartic=float(ray["Pxx"]),
            H_kk_discrepancy=float(Hkk-LD(ray["Pxx"])),
            reciprocity_Hks_minus_Hsk=float(Hks-Hsk),
            relative_reciprocity=float(abs(Hks-Hsk)/max(LD(1),abs(Hks),abs(Hsk))),
            angular_schur_term=float(correction),chi=float(chi),
            chi_relative_to_terms=float(chi/max(LD(1),abs(Hss)+abs(correction))),
            physical_multiplier=float(phys),predicted_eps2_O7=float(phys*chi),
            angular_channel_max=13+max(extra)+2,axis_geometry=self.radius_check(float(q)))


def _decimal_list(x):
    return [np.format_float_scientific(LD(v), precision=np.finfo(LD).precision+2,
                                       unique=False, trim="k") for v in x]


def _fit(grid, modes, indices, initial, normal, opts):
    c = np.asarray(initial, dtype=LD).copy()
    history = []
    tol = float(opts.get("schur_fit_tolerance", 3.e-18))
    for iteration in range(int(opts.get("schur_fit_iterations",10))+1):
        grid.set(c)
        residual, jac = grid.equations(modes,indices)
        norm = float(np.max(np.abs(residual)))
        projected = jac@normal
        svals = np.linalg.svd(projected,compute_uv=False)
        history.append(dict(normalized_inf=norm,min_projected_singular=float(svals[-1])))
        if norm<=tol:
            return c, dict(converged=True,iterations=iteration,normalized=residual.tolist(),
                           tolerance=tol,history=history)
        if iteration == int(opts.get("schur_fit_iterations",10)) or svals[-1] <= 0:
            break
        dc = normal@np.linalg.solve(projected, -residual)
        for step in (1.,.5,.25,.125,.0625,.03125):
            candidate = c+LD(step)*dc.astype(LD)
            try:
                grid.set(candidate)
                rr,_ = grid.equations(modes,indices)
            except ArithmeticError:
                continue
            if float(np.max(np.abs(rr))) < norm:
                c = candidate
                break
        else:
            break
    grid.set(c)
    return c, dict(converged=False,normalized=grid.equations(modes,indices)[0].tolist(),
                   tolerance=tol,history=history)


def _read_observation(doc, default_eps=None):
    # Select a simultaneous actual action/same-input fifth reading. The
    # caller supplies each ray's archive independently; never infer O7 by
    # comparing the two rays to one another.
    hits, epsilons = [], []
    def visit(obj, count=0, selected=False):
        if isinstance(obj,list):
            for value in obj:
                visit(value,count,selected)
        elif isinstance(obj,dict):
            count = obj.get("count",obj.get("n",count))
            if selected and "epsilon" in obj:
                epsilons.append(obj["epsilon"])
            if "rotation_action" in obj and "x" in obj:
                act = obj["rotation_action"].get("actions",{}).get("seventh")
                if act:
                    hits.append((int(count),obj,act))
            for name,value in obj.items():
                if isinstance(value,(dict,list)):
                    visit(value,count,selected or "selected" in name)
    visit(doc)
    if not hits:
        raise ValueError("no physical seventh action found in the supplied comparison archive")
    count,obj,act = max(hits,key=lambda row:row[0])
    eps = epsilons[0] if epsilons else default_eps
    if eps is None:
        raise ValueError("the comparison archive needs its actual raw epsilon")
    return dict(count=count,x=float(obj["x"]),raw_epsilon=float(eps),
                seventh_direct=act["direct"]["signed"],
                seventh_stationary=act["stationary"]["signed"],
                eps2_O7=float(eps)**2*act["stationary"]["signed"],
                restored_fifth=obj.get("restored_full_work"))


def run(old, received, cfg, out, group, observed, continuation=None):
    started, excluded = monotonic_ns(), 0
    modes,indices = received["modes"],received["indices"]
    if modes[:2] != [3,13] or len(modes) != 4:
        raise ValueError("the received four-mode center must begin with 3,13")
    opts = cfg["search"]
    count,length,angles = opts.get("schur_grid",[256,7,192])
    doc = dict(identity=cfg["identity"],group=group,grid=[count,length,angles],
               modes=modes,indices=indices,static=cfg["static"],rows=[],
               numerical_brackets=[],observations=observed,status="continuing")
    def io(fn):
        nonlocal excluded
        t = monotonic_ns()
        try:
            return fn()
        finally:
            excluded += monotonic_ns()-t
    def save():
        doc["exclusive_science_ns"] = monotonic_ns()-started-excluded
        def write():
            out.mkdir(parents=True,exist_ok=True)
            raw=(json.dumps(_json_numbers(doc),separators=(",",":"),allow_nan=False)+"\n").encode()
            (out/"summary.tmp").write_bytes(raw)
            (out/"summary.tmp").replace(out/"summary.json")
        io(write)
    def emit(label,value):
        io(lambda:print("R935_QUARTIC_SCHUR",group,label,
                        json.dumps(_json_numbers(value),separators=(",",":"),allow_nan=False),flush=True))

    try:
        grid=LongDoubleRefinedGrid(old,cfg,count,length)
        c0=np.asarray(received["source_coefficients"],dtype=LD)
        if continuation is None:
            grid.set(c0)
            _,A=grid.equations(modes,indices)
            _,sing,Vh=np.linalg.svd(A,full_matrices=True)
            if sing[-1] <= 1.e-12*sing[0]:
                raise ArithmeticError("the four spectral coordinates lose rank at the source")
            normal=Vh[:4].T
            center,fit=_fit(grid,modes,indices,c0,normal,opts)
            if not fit["converged"]:
                doc["center_fit"]=fit
                raise ArithmeticError("the four-kernel center did not reach its declared spectral tolerance")
            _,A=grid.equations(modes,indices)
            _,sing,Vh=np.linalg.svd(A,full_matrices=True)
            normal=Vh[:4].T
            tangent=Vh[4:].copy()
            for column in tangent:
                if column[np.argmax(abs(column))]<0:
                    column *= -1
            if not 0<=group<len(tangent):
                raise ValueError("group is the zero-based index in the four-spectrum tangent space")
            direction=tangent[group]
            doc.update(source_coefficients=received["source_coefficients"],center_fit=fit,
                       center_coefficients=_decimal_list(center),normal_chart=normal.tolist(),
                       direction=direction.tolist(),tangent_null_error=float(np.max(np.abs(A@direction))),
                       center_spectral_singular_values=sing.tolist())
        else:
            prior,digest=continuation
            if (prior["group"]!=group or prior["grid"]!=[count,length,angles] or
                    prior["modes"]!=modes or prior["indices"]!=indices or
                    prior["source_coefficients"]!=received["source_coefficients"]):
                raise ValueError("the continuation archive belongs to a different grid, group or profile")
            center=np.asarray(prior["center_coefficients"],dtype=LD)
            normal=np.asarray(prior["normal_chart"],dtype=float)
            direction=np.asarray(prior["direction"],dtype=float)
            tangent=np.eye(len(center))-normal@normal.T
            if (normal.shape!=(len(center),4) or direction.shape!=center.shape or
                    np.max(np.abs(normal.T@direction))>1.e-10 or
                    np.linalg.norm(normal.T@normal-np.eye(4))>1.e-10):
                raise ValueError("the archived normal/tangent chart is inconsistent")
            for key in ("source_coefficients","center_fit","center_coefficients",
                        "normal_chart","direction","tangent_null_error","center_spectral_singular_values"):
                doc[key]=prior[key]
            doc["continued_from"]=dict(identity=prior["identity"],summary_sha256=digest,
                source_exclusive_science_ns=prior["exclusive_science_ns"])
        sigma=Fraction(old["sigma"])
        extra=modes[2:]
        def read(parameter, guess, anchors):
            # The target tangent coordinates are literally held fixed during
            # the four Newton corrections, since every correction lies in
            # the one fixed normal chart.
            coeff,fit=_fit(grid,modes,indices,guess,normal,opts)
            row=dict(parameter=float(parameter),spectral_fit=fit,coefficients=_decimal_list(coeff),
                     chart_error=float(np.max(np.abs(tangent@(coeff-center-LD(parameter)*direction)))),
                     energy={str(j):grid.energy_records[j,i] for j,i in zip(modes,indices,strict=True)})
            if not fit["converged"]:
                row["status"]="four spectral conditions unresolved"
                return row,coeff
            work=SchurWorks(grid,angles,modes,indices,sigma)
            data=work.data(extra)
            row["quartic_reciprocity"]=data["quartic_reciprocity"]
            row["rotation_identity_error"]=data["quadratic_rotation_identity_relative_error"]
            row["rays"]={}
            for name,sign in (("negative",-1),("positive",1)):
                anchor=anchors.get(name,{})
                if "x" not in anchor or "q" not in anchor:
                    row["rays"][name]=dict(status="no received anchor for this ray")
                    continue
                matches=[r for r in data["roots"] if sign*r["x"]>0.]
                if not matches:
                    row["rays"][name]=dict(status="the tracked real ray was not resolved")
                    continue
                def distance(ray):
                    return ((ray["x"]-anchor["x"])**2+
                            (float(np.sqrt(ray["s"]))-anchor["q"])**2)**.5
                order=sorted(matches,key=distance)
                ray=order[0]
                try:
                    rec=work.schur(ray,extra)
                except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as err:
                    row["rays"][name]=dict(status="quartic Schur reading failed",error=repr(err))
                    continue
                rec.update(anchor_distance=float(distance(ray)),same_sign_candidates=len(order),
                           distance_to_next=(None if len(order)<2 else float(distance(order[1]))),
                           nearest_ray_separation=(None if len(order)<2 else min(
                               float(np.hypot(r["x"]-rec["x"],np.sqrt(r["s"])-rec["q"]))
                               for r in order[1:])))
                row["rays"][name]=rec
                if parameter==0 and name in observed:
                    obs=observed[name]
                    pred=rec["predicted_eps2_O7"]
                    rec["finite_epsilon_comparison"]=dict(observation=obs,
                        observed_minus_limit=obs["eps2_O7"]-pred,
                        observed_over_limit=(obs["eps2_O7"]/pred if pred else None))
            row["status"]="four fitted spectra and quartic Schur readings"
            return row,coeff

        def append(row):
            doc["rows"].append(row)
            summary={name:{k:r.get(k) for k in ("x","q","chi","predicted_eps2_O7",
                         "relative_reciprocity","balanced_s")} for name,r in row.get("rays",{}).items()}
            emit("row",dict(parameter=row["parameter"],status=row["status"],rays=summary))
            save()
        targets=opts.get("schur_tracked_rays",["negative","positive"])
        if isinstance(targets,dict):
            targets=targets.get(str(group),["negative","positive"])
        if not targets or any(name not in ("negative","positive") for name in targets):
            raise ValueError("at least one named primary ray must be tracked")
        polarities=opts.get("schur_polarities",[-1,1])
        if any(p not in (-1,1) for p in polarities):
            raise ValueError("scan polarities must be -1 or 1")
        doc.update(tracked_rays=targets,starting_endpoints={},rejected_trials=[],stopped_directions=[])
        if continuation is None:
            anchors={name:dict(x=obs["x"],q=.042) for name,obs in observed.items()}
            anchors.setdefault("negative",dict(x=-.12,q=.042))
            anchors.setdefault("positive",dict(x=.12,q=.042))
            center_row,center=read(0.,center,anchors)
            append(center_row)
            starts={p:center_row for p in polarities}
        else:
            prior,_=continuation
            starts={}
            source_rows=list(prior.get("rows",[]))
            source_rows.extend(prior.get("starting_endpoints",{}).values())
            for p in polarities:
                eligible=[row for row in source_rows if p*row["parameter"]>0 and
                          row.get("role")!="bracket_refinement" and
                          row.get("spectral_fit",{}).get("converged") and
                          all("chi" in row.get("rays",{}).get(key,{}) for key in targets)]
                if not eligible:
                    raise ValueError("no completed source endpoint for requested polarity "+str(p))
                starts[p]=max(eligible,key=lambda row:p*row["parameter"])
        doc["starting_endpoints"]={str(p):row for p,row in starts.items()}
        save()

        def read_trial(tau,cguess,anchor_row):
            try:
                return read(tau,cguess,anchor_row.get("rays",{}))
            except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as err:
                return dict(parameter=tau,status="trial failed",error=repr(err)),None

        def continuity(left,row):
            if not row.get("spectral_fit",{}).get("converged"):
                return "four spectral equations unresolved"
            for name in targets:
                a=left.get("rays",{}).get(name,{})
                b=row.get("rays",{}).get(name,{})
                if "chi" not in a or "chi" not in b:
                    return "tracked mixed ray missing: "+name
                if a["H_kk"]*b["H_kk"]<=0:
                    return "transverse quartic Hessian changed sign: "+name
                if b["anchor_distance"]>float(opts.get("schur_max_ray_motion",.045)):
                    return "mixed ray moved beyond the local step: "+name
                separation=b["nearest_ray_separation"]
                if separation is not None and b["anchor_distance"]>.45*separation:
                    return "alternative mixed ray too close at this step: "+name
            return None

        def refine(a,b,name):
            bracket=dict(ray=name,endpoints=[a["parameter"],b["parameter"]],
                chi=[a["rays"][name]["chi"],b["rays"][name]["chi"]],
                H_kk=[a["rays"][name]["H_kk"],b["rays"][name]["H_kk"]],
                scope="numerical same-ray sign bracket")
            doc["numerical_brackets"].append(bracket)
            for _ in range(int(opts.get("schur_bracket_iterations",5))):
                tau=(a["parameter"]+b["parameter"])/2
                guess=(np.asarray(a["coefficients"],dtype=LD)+np.asarray(b["coefficients"],dtype=LD))/2
                mid,_=read_trial(tau,guess,a)
                reason=continuity(a,mid)
                if reason or "chi" not in mid.get("rays",{}).get(name,{}):
                    bracket["refinement_stop"]=reason or "bracket ray was not resolved"
                    break
                mid["role"]="bracket_refinement"
                append(mid)
                if a["rays"][name]["chi"]*mid["rays"][name]["chi"]<=0:
                    b=mid
                else:
                    a=mid
            bracket["refined_endpoints"]=[a["parameter"],b["parameter"]]
            bracket["refined_chi"]=[a["rays"][name]["chi"],b["rays"][name]["chi"]]
            bracket["best"] = min((a,b),key=lambda r:abs(r["rays"][name]["chi"]))["parameter"]
            save()

        default_radii=[.015,.04,.08] if continuation is None else [.2,.4,.8,1.2]
        radii=sorted({abs(float(r)) for r in opts.get("schur_radii",default_radii) if r})
        max_step=float(opts.get("schur_max_step",.20))
        min_step=float(opts.get("schur_min_step",.003))
        if not 0<min_step<=max_step:
            raise ValueError("invalid adaptive step lengths")
        for polarity in polarities:
            prev=starts[polarity]
            prev_c=np.asarray(prev["coefficients"],dtype=LD)
            stopped=False
            for radius in radii:
                target=polarity*radius
                while polarity*(target-prev["parameter"])>1.e-13:
                    requested=polarity*min(max_step,abs(target-prev["parameter"]))
                    step=requested
                    while True:
                        tau=prev["parameter"]+step
                        row,c=read_trial(tau,prev_c+LD(step)*direction,prev)
                        reason=continuity(prev,row)
                        if reason is None:
                            row["step_from"]=prev["parameter"]
                            append(row)
                            for name in targets:
                                if prev["rays"][name]["chi"]*row["rays"][name]["chi"]<0:
                                    refine(prev,row,name)
                            prev,prev_c=row,c
                            break
                        doc["rejected_trials"].append(dict(parameter=tau,from_parameter=prev["parameter"],
                            reason=reason,status=row["status"],error=row.get("error"),
                            spectral_fit=row.get("spectral_fit"),
                            rays={name:{k:v for k,v in rr.items() if k in
                                ("x","q","chi","H_kk","anchor_distance","nearest_ray_separation")}
                                for name,rr in row.get("rays",{}).items()}))
                        save()
                        if abs(step)/2<min_step:
                            doc["stopped_directions"].append(dict(polarity=polarity,
                                last_accepted=prev["parameter"],requested=target,reason=reason))
                            stopped=True
                            break
                        step/=2
                    if stopped:
                        break
                if stopped:
                    break
        doc["status"]=("four-spectrum numerical scan reached a local continuation limit"
                       if doc["stopped_directions"] else "four-spectrum numerical scan finished")
    except (ValueError,ArithmeticError,OverflowError,np.linalg.LinAlgError) as err:
        doc["status"]="four-spectrum numerical scan incomplete"
        doc["error"]=repr(err)
        emit("failure",doc["error"])
    finally:
        save()
        raw=(out/"summary.json").read_bytes()
        emit("receipt",dict(exclusive_science_ns=doc["exclusive_science_ns"],
             summary_sha256=hashlib.sha256(raw).hexdigest(),summary_bytes=len(raw)))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    for key in ("static","received","config","out"):
        parser.add_argument("--"+key,type=Path,required=True)
    for key in ("negative","positive"):
        parser.add_argument("--"+key+"-action",type=Path)
    parser.add_argument("--continuation",type=Path)
    parser.add_argument("--group",type=int,required=True)
    args=parser.parse_args()
    cfg=json.loads(args.config.read_text())
    source=json.loads(args.received.read_text())
    observed=dict(cfg.get("schur_observations",{}))
    for key,path in (("negative",args.negative_action),("positive",args.positive_action)):
        if path:
            observed[key]=_read_observation(json.loads(path.read_text()),
                                            source.get("selected",{}).get("epsilon"))
    continuation=None
    if args.continuation:
        raw=args.continuation.read_bytes()
        continuation=json.loads(raw),hashlib.sha256(raw).hexdigest()
    run(json.loads(args.static.read_text()),source,cfg,args.out,args.group,observed,continuation)
