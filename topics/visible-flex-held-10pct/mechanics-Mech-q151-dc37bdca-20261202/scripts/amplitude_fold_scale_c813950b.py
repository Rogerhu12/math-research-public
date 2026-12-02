"""Positive-thickness conditioning and a local, fixed-branch fold bracket.

The optional helpers leave the original-span constrained shell solver intact.
A window is local to its connected fixed-C section; unsampled branches and
additional extrema outside the supplied C interval are not ruled out.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq


class UnresolvedWindow(Exception):
    """A finite positive-thickness bracket could not be established."""


def normalized_system(force,curvature,h,href,C_span,jac=None):
    """Scale [F, C_span K] by href/h; return derivatives w.r.t physical C,h."""
    if not (0<h<np.inf and 0<href<np.inf and 0<C_span<np.inf):
        raise ValueError("positive finite h, href and C span required")
    diagonal=(href/h)*np.array([1.,C_span])
    raw=np.array([force,curvature],dtype=float)
    value=diagonal*raw
    if jac is None:
        return value
    j=np.asarray(jac,dtype=float).copy()
    if j.shape!=(2,2):
        raise ValueError("physical Jacobian must have C,h columns")
    j[:,1]-=raw/h
    return value,diagonal[:,None]*j


def certified_section(corrector,c,h):
    """Tie actual original-span force, Schur stiffness and full inertia to x."""
    x,r=corrector.section(float(c),float(h))
    inertia=r["section_inertia"]
    if (not r.get("native_stationarity_pass") or r["energy_and_tangent"]!="original_span"
            or r["projected_residual"]>corrector.cfg["stationarity_tolerance"]
            or not inertia.get("full_inertia_checked") or inertia["negative"] or inertia["near_zero"]
            or not np.all(np.isfinite([r["force_N"],r["k_N_per_mm"],r["U_J"]]))):
        raise UnresolvedWindow("conditional original-span equilibrium or full tangent unresolved")
    b=io.BytesIO()
    np.save(b,x,allow_pickle=False)
    return dict(C_mm=float(c),h_mm=float(h),U_J=r["U_J"],force_N=r["force_N"],k_N_per_mm=r["k_N_per_mm"],
                state_sha256=hashlib.sha256(b.getbuffer()).hexdigest(),projected_residual=r["projected_residual"])


def plus_crossings(rows,key,tol):
    """Resolved negative-to-positive intervals, retaining unresolved interior samples."""
    resolved=[r for r in sorted(rows,key=lambda p:p["C_mm"]) if abs(r[key])>tol]
    return [(a["C_mm"],b["C_mm"]) for a,b in zip(resolved,resolved[1:]) if a[key]<0<b[key]]


def positive_window(evaluate,amplitudes,hlo,hhi,*,href,force_resolution,curvature_resolution,
                    check_high_lobe=None,locate_h=True):
    """Resolve the radial-force valley at strictly positive thickness endpoints.

    Each thickness needs exactly one resolved -/+ curvature crossing in the
    supplied amplitude interval. The thin endpoint must have two true force
    roots on the correct sides of that valley. A frozen actual solve can pass
    corrector.verify_full_connection as check_high_lobe. Without that check a
    mathematical window remains a preliminary bracket. Outer refinement and
    independent curvature/force derivatives are still required at the fold.
    """
    cs=sorted(set(map(float,amplitudes)))
    if (len(cs)<3 or cs[0]<=0 or not np.isfinite(cs).all() or not 0<hlo<hhi<np.inf or not 0<href<np.inf
            or not 0<force_resolution<np.inf or not 0<curvature_resolution<np.inf):
        raise ValueError("supply strictly positive finite thicknesses, interior C samples and resolution")
    cache={}
    valleys={}
    def at(c,h):
        key=(float(c),float(h))
        if key not in cache:
            row=evaluate(*key)
            if (row["C_mm"]!=key[0] or row["h_mm"]!=key[1] or
                    not np.isfinite([row["force_N"],row["k_N_per_mm"],row["U_J"]]).all()):
                raise UnresolvedWindow("section returned values at different controls or unbounded energy")
            cache[key]=row
        return cache[key]
    def valley(h):
        if h not in valleys:
            rr=[at(c,h) for c in cs]
            found=plus_crossings(rr,"k_N_per_mm",curvature_resolution)
            if len(found)!=1:
                raise UnresolvedWindow("need one resolved negative-to-positive Schur curvature bracket")
            a,b=found[0]
            c=brentq(lambda z:at(z,h)["k_N_per_mm"],a,b,xtol=1e-8)
            r=at(c,h)
            if abs(r["k_N_per_mm"])>curvature_resolution:
                raise UnresolvedWindow("radial-force valley did not converge within its curvature threshold")
            # Verify the stationary point as a local force minimum independently
            # of the Schur values used to bracket it. Half-step smoothness and
            # F_C=K are subsequently checked by the final native fold corrector.
            eps=min(.1*(b-a),.25*(c-cs[0]),.25*(cs[-1]-c))
            if eps<=0 or min(at(c-eps,h)["force_N"],at(c+eps,h)["force_N"])<=r["force_N"]:
                raise UnresolvedWindow("nearby actual forces do not confirm a local minimum")
            valleys[h]=dict(r,curvature_C_bracket_mm=[a,b],normalized_force_N=href*r["force_N"]/h)
        return valleys[h]
    result=dict(status="no_resolved_positive_h_bracket",h_interval_mm=[hlo,hhi],href_mm=href,
                amplitude_samples_mm=cs,force_sign_resolution_N=force_resolution,
                curvature_sign_resolution_N_per_mm=curvature_resolution)
    try:
        lo,hi=valley(hlo),valley(hhi)
        result["endpoint_valleys"]=[lo,hi]
        if not lo["force_N"] < -force_resolution or not hi["force_N"] > force_resolution:
            raise UnresolvedWindow("no resolved negative-to-positive force-valley sign change on thickening")
        # The connected smaller-C root must be a maximum, the larger-C one a
        # minimum. Scan from the force valley outwards to find the adjacent pair.
        center=lo["C_mm"]
        thin_grid=sorted(set(cs+[center]))
        def nearest_positive(sequence):
            for c in sequence:
                if at(c,hlo)["force_N"]>force_resolution:
                    return c
            raise UnresolvedWindow("need resolved positive thin-end forces on both sides")
        cl=nearest_positive(reversed([c for c in thin_grid if c<center]))
        cr=nearest_positive(c for c in thin_grid if c>center)
        pair=[at(brentq(lambda c:at(c,hlo)["force_N"],a,b,xtol=1e-8),hlo)
              for a,b in ((cl,center),(center,cr))]
        if (pair[0]["k_N_per_mm"]>=-curvature_resolution or pair[1]["k_N_per_mm"]<=curvature_resolution
                or max(abs(p["force_N"]) for p in pair)>force_resolution
                or pair[0]["U_J"]<=pair[1]["U_J"]):
            raise UnresolvedWindow("real thin-end roots lack the required stability, residual or energy rise")
        result["thin_saddle_and_well"]=pair
        result["thin_barrier_J"]=pair[0]["U_J"]-pair[1]["U_J"]
        # Require several direct checks around the thick-side valley before
        # describing it as the side with no sampled pair in this local interval.
        if min(at(c,hhi)["force_N"] for c in cs)<=force_resolution:
            raise UnresolvedWindow("thick-end sampled neighboring amplitudes include unresolved or negative forces")
        if check_high_lobe is not None:
            result["thin_large_lobe_connection"]=check_high_lobe(hlo,pair[1]["C_mm"])
            if not result["thin_large_lobe_connection"].get("passed"):
                raise UnresolvedWindow("thin-end well lacks the connection to full amplitude")
        result["status"]="positive_h_bracket_with_large_lobe_connection" if check_high_lobe else "preliminary_positive_h_bracket"
        if locate_h:
            h=brentq(lambda z:valley(z)["normalized_force_N"],hlo,hhi,xtol=1e-8)
            row=valley(h)
            if abs(row["force_N"])>min(force_resolution,force_resolution*h/href):
                raise UnresolvedWindow("positive-thickness locator leaves unresolved original or scaled force")
            result["seed_for_independent_fold"]=[row["C_mm"],h]
    except UnresolvedWindow as exc:
        result["status"]="no_resolved_positive_h_bracket"
        result["reason"]=str(exc)
    result["distinct_sections"]=len(cache)
    result["evaluated_valleys"]=[valleys[h] for h in sorted(valleys)]
    result["scope"]="local finite-thickness window; final original-span nondegeneracy, two-sided roots and adjacent-space gates are independent"
    return result


def frozen_catalog(path,cfg):
    """List sampled candidate C brackets; an interpolated valley is never accepted."""
    d=json.loads(path.read_text())
    groups={}
    for r in d["sections"]:
        ii=r["section_inertia"]
        if (r["energy_and_tangent"]=="original_span" and r["native_stationarity_pass"]
                and r["projected_residual"]<=cfg["stationarity_tolerance"] and ii.get("full_inertia_checked")
                and not ii["negative"] and not ii["near_zero"]):
            g=groups.setdefault(r["h_mm"],{})
            if r["C_mm"] in g and r["state"]["sha256"]!=g[r["C_mm"]]["state"]["sha256"]:
                raise ValueError("multiple conditional branches occur at identical controls; select one history")
            g[r["C_mm"]]=r
    return dict(source=d["source"],run=d["run"],size=d["size"],alpha_deg=d["alpha_deg"],mesh=d["mesh"],
                tried_h=[dict(h_mm=h,samples=len(g),curvature_brackets_C_mm=plus_crossings(
                    list(g.values()),"k_N_per_mm",cfg["curvature_tolerance_N_per_mm"]),
                    minimum_sampled_force_N=min(r["force_N"] for r in g.values())) for h,g in sorted(groups.items())],
                status="catalog_only_no_positive_h_bracket_claim")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--sections",type=Path,required=True)
    p.add_argument("--parameters",type=Path,default=Path(__file__).resolve().parents[1]/"parameters"/"amplitude_critical_c813950b.json")
    p.add_argument("--out",type=Path)
    a=p.parse_args()
    data=json.dumps(frozen_catalog(a.sections,json.loads(a.parameters.read_text())),indent=2,allow_nan=False)+"\n"
    if a.out:
        a.out.parent.mkdir(parents=True,exist_ok=True)
        a.out.write_text(data)
    else:
        print(data,end="")
