"""Read the actual retained definitions, not their previously sampled extrema.

Exact rational bounds concern the indicated Cartesian spline fields only.
The underlying initial meridians still need the separate shared-jet repair.
No physical point, material inverse, graph, PDE, fit or old model is evaluated.
"""
import argparse, hashlib, json, time
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import numpy as np


def sqrt_bounds(q,bits=80):
    q=F(q)
    if q<0:raise ValueError("Negative radicand")
    d=1<<bits;n=isqrt((q.numerator<<(2*bits))//q.denominator);a=F(n,d)
    return a,a if a*a==q else F(n+1,d)


def atan_bounds(x,n):
    x=F(x);s=sum(((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(n)),F(0))
    next_term=x**(2*n+1)/F(2*n+1)
    return (s,s+next_term) if n%2==0 else (s-next_term,s)


def pi_bounds():
    a,A=atan_bounds(F(1,5),32);b,B=atan_bounds(F(1,239),8)
    return 16*a-4*B,16*A-4*b


def rational(x):
    if isinstance(x,np.ndarray):
        if x.shape!=():raise ValueError("A scalar rational input is required")
        x=x.item()
    elif isinstance(x,np.generic):x=x.item()
    return F(x)


def square(v):return sum((x*x for x in v),F(0))


def exact_field(data,ball=False):
    coeff=np.asarray(data["coeff" if ball else "controls"])
    knots=tuple(map(rational,data["knots"]));na=int(data["angular"])
    nr=len(knots)-6
    assert coeff.shape==((nr-6)*na,3)
    assert np.isfinite(coeff).all()
    C=[[[F(0) for _ in range(3)] for _ in range(na)] for _ in range(nr)]
    for i in range(nr-6):
        for j in range(na):
            C[i+3][j]=[rational(x) for x in coeff[i*na+j]]
    c2=max(square(v) for row in C for v in row)
    d2=F(0);a2=F(0)
    for i in range(nr-1):
        den=knots[i+6]-knots[i+1]
        if den<=0:raise ArithmeticError("A Cartesian spline derivative knot denominator vanished")
        for j in range(na):
            d2=max(d2,square([5*(C[i+1][j][k]-C[i][j][k])/den for k in range(3)]))
    for i in range(nr):
        for j in range(na):
            a2=max(a2,square([C[i][(j+1)%na][k]-C[i][j][k] for k in range(3)]))
    ra,rb=map(rational,data["radial" if ball else "radial_cutoff"])
    assert 0<ra<rb
    pi_lo,pi_hi=pi_bounds()
    # This upper bound covers both the intended exact angular circle and the
    # floating angular scale used for numerical evaluation.
    period_lower=min(2*pi_lo,rational(2*np.pi))
    c=sqrt_bounds(c2)[1]
    angular_square=na*na*a2/(period_lower*period_lower*ra*ra)
    radial_square=F(15,8)**2*c2/(rb-ra)**2
    ambient=sqrt_bounds(d2+angular_square+radial_square)[1]
    report=dict(coeff_shape=list(coeff.shape),exactly_zero=not np.any(coeff),
        support_height=[knots[5],knots[-6]],radial_cutoff=[ra,rb],
        coefficient_norm_square_max=c2,coefficient_norm_upper=c,
        height_derivative_norm_square_max=d2,
        cyclic_difference_norm_square_max=a2,
        angular_derivative_square_upper=angular_square,
        radial_cutoff_derivative_square_upper=radial_square,
        ambient_derivative_norm_upper=ambient,
        intended_exact_cyclic_spline=True)
    if ball:
        radius=rational(data["initial_radius"]);width=rational(data["initial_cut_width"])
        assert 0<width<radius
        extra=F(15,8)*c/width
        total=ambient+extra
        report.update(ball_radius=radius,ball_cutoff_width=width,
            ball_cutoff_extra_derivative_upper=extra,
            whole_field_derivative_upper=total,
            derivative_strictly_below_one=total<1,
            radial_majorant_strictly_increasing=extra<1)
        def gate(R):
            t=min(F(1),max(F(0),(radius-R)/width))
            return t**3*(10-15*t+6*t*t)
        report["conditional_radius_bounds"]=[]
        for raw in ("1.779","1.780","1.781","1.782","1.785"):
            R=F(raw)
            if R<=radius and extra<1:
                bound=R+c*gate(R)
                report["conditional_radius_bounds"].append(dict(
                    assumed_complete_radius_before_field=R,
                    radius_after_field_upper=bound,diameter_after_field_upper=2*bound,
                    premise_is_not_certified_by_this_audit=True))
    else:
        report.update(whole_field_derivative_upper=ambient,
                      derivative_strictly_below_one=ambient<1)
    return report


def scalar_metadata(a):
    d=dict(shape=list(a.shape),dtype=str(a.dtype))
    if a.dtype.kind in "biuf":
        finite=np.isfinite(a)
        d["finite"]=bool(finite.all())
        d["nonfinite_count"]=int(a.size-np.count_nonzero(finite))
        d["exactly_zero"]=bool(not np.any(a))
        if np.any(finite):
            key="maximum_absolute" if d["finite"] else "maximum_absolute_of_finite_entries"
            d[key]=float(np.max(np.abs(a[finite])))
    if a.size==1 and a.dtype.kind in "biufUS":
        x=a.item()
        d["scalar"]=x if not isinstance(x,str) else x[:160]
    return d


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--config",type=Path,required=True)
    parser.add_argument("--input",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_text())
    args.out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    definitions={};meta={}
    for group in cfg["restore"]:
        for rec in group["files"]:
            path=args.input/rec.get("destination",rec["name"])
            with path.open("rb") as stream:
                assert hashlib.file_digest(stream,"sha256").hexdigest()==rec["sha256"]
            assert path.stat().st_size==rec["bytes"]
            with np.load(path,allow_pickle=False) as data:
                definitions[rec["name"]]={k:data[k] for k in data.files}
            meta[rec["name"]]={k:scalar_metadata(a) for k,a in definitions[rec["name"]].items()}
    assert len(definitions)==10
    fields={
        "old_cartesian_field":exact_field(definitions["joint-definition-0.npz"]),
        "last_bounded_reference_field":exact_field(definitions["bounded-reference-endpoint-0.npz"],True)}
    identities=[]
    for name,keys in [
        ("positive-polar-body-0.npz",("post","phase","controls")),
        ("calibrated-cap-height-0.npz",("controls",)),
        ("joint-definition-0.npz",("controls",)),
        ("area-equation-0.npz",("shape","parent","amplitude"))]:
        for key in keys:
            if key in definitions[name]:
                row=dict(file=name,key=key,**scalar_metadata(definitions[name][key]))
                identities.append(row)
                print("INITIAL_CONTROL_DEFINITION "+json.dumps(row,allow_nan=False),flush=True)
    for name,proof in fields.items():
        print("INITIAL_CONTROL_BOUND "+json.dumps(dict(name=name,
              exactly_zero=proof["exactly_zero"],
              coefficient_norm_upper=float(proof["coefficient_norm_upper"]),
              derivative_upper=float(proof["whole_field_derivative_upper"]),
              derivative_strictly_below_one=proof["derivative_strictly_below_one"],
              conditional_radii=[dict(before=float(a["assumed_complete_radius_before_field"]),
                                      after=float(a["radius_after_field_upper"]))
                                  for a in proof.get("conditional_radius_bounds",[])])),flush=True)
    result=dict(status="complete",scope=cfg["scope"],metadata=meta,identity_checks=identities,
        exact_field_bounds=fields,scientific_wall_ns=time.perf_counter_ns()-start,
        counts=dict(retained_arrays_read=10,new_geometric_points=0,new_material_inversions=0,
                    new_models=0,new_fits=0,new_graphs=0,new_pdes=0),
        repaired_underlying_initial_surface_certified=False)
    report=args.out/"initial-control-audit.json"
    report.write_text(json.dumps(result,default=lambda x:str(x) if isinstance(x,F) else x,
                                 allow_nan=False,indent=2)+"\n")
    digest=hashlib.sha256(report.read_bytes()).hexdigest()
    print("INITIAL_CONTROL_AUDIT_COMPLETE "+json.dumps(dict(status="complete",
          scientific_wall_ns=result["scientific_wall_ns"],counts=result["counts"],
          file=dict(name=report.name,bytes=report.stat().st_size,sha256=digest))),flush=True)


if __name__=="__main__":main()
