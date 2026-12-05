"""Exact Bernstein certificates for the newly shared physical support nodes.

The angular circle is normalized to exact 2*pi. Its saved rational period
is not silently identified with 2*pi. No old physical field is evaluated.
The radial claims concern the two stored shared scalar meridians, before
the separate true-donor endpoint replacement; they are not a whole-surface
diameter certificate.
"""
from fractions import Fraction as Q
from math import isqrt, comb
from pathlib import Path
import argparse, hashlib, json, time


def root_upper(q,bits=96):
    q=Q(q)
    if q<0:raise ValueError("negative square")
    den=1<<bits;n=isqrt((q.numerator<<(2*bits))//q.denominator)
    lo=Q(n,den)
    return lo if lo*lo==q else Q(n+1,den)


def atan_bounds(x,n):
    x=Q(x);s=sum(((-1)**k*x**(2*k+1)/Q(2*k+1) for k in range(n)),Q(0))
    t=x**(2*n+1)/Q(2*n+1)
    return (s,s+t) if n%2==0 else (s-t,s)


def pi_bounds():
    a,A=atan_bounds(Q(1,5),36);b,B=atan_bounds(Q(1,239),10)
    return 16*a-4*B,16*A-4*b


def controls(left,right,h):
    f,g,k=left;F,G,K=right
    return [f,f+h*g/5,f+2*h*g/5+h*h*k/20,
            F-2*h*G/5+h*h*K/20,F-h*G/5,F]


def derivative(c,h):
    p=len(c)-1
    return [p*(b-a)/h for a,b in zip(c,c[1:])]


def elevate(c,degree):
    p=len(c)-1;extra=degree-p
    if extra<0:raise ValueError("lowering degree")
    return [sum((Q(comb(p,j)*comb(extra,i-j),comb(degree,i))*c[j]
                 for j in range(max(0,i-extra),min(p,i)+1)),Q(0))
            for i in range(degree+1)]


def split(c):
    rows=[list(c)]
    while len(rows[-1])>1:
        row=rows[-1];rows.append([(a+b)/2 for a,b in zip(row,row[1:])])
    return [row[0] for row in rows],[row[-1] for row in reversed(rows)]


def center(c):
    row=list(c)
    while len(row)>1:row=[(a+b)/2 for a,b in zip(row,row[1:])]
    return row[0]


def scalar_meridian(doc,target,maxdepth):
    knots=list(map(Q,doc["knots"]));jets=[list(map(Q,r)) for r in doc["jets"]]
    if len(knots)!=len(jets) or any(b<=a for a,b in zip(knots,knots[1:])):
        raise ValueError("nonregular common meridian knots")
    lim=target*target;maximum=Q(0);lower=Q(0);box_count=0
    leaves=0;ambiguous=0;outside=[];worst=None;minimum_support=None
    for i,(a,b) in enumerate(zip(knots,knots[1:])):
        h=b-a;c=controls(jets[i],jets[i+1],h)
        z=[a+h*Q(k,5) for k in range(6)]
        stack=[(c,z,0,a,b)]
        while stack:
            cc,zz,depth,lo,hi=stack.pop();box_count+=1
            upper=max(x*x+y*y for x,y in zip(cc,zz))
            midh=center(cc);midz=(lo+hi)/2;point=midh*midh+midz*midz
            lower=max(lower,point)
            found=point>lim
            if upper<=lim or found or depth>=maxdepth:
                leaves+=1
                if minimum_support is None:minimum_support=min(cc)
                else:minimum_support=min(minimum_support,min(cc))
                if upper>maximum:maximum=upper;worst=dict(piece=i,lo=str(lo),hi=str(hi),depth=depth)
                if upper>lim and not found:ambiguous+=1
                if found:outside.append(dict(piece=i,z=str(midz),radius_square=str(point)))
                continue
            lc,rc=split(cc);lz,rz=split(zz);mid=(lo+hi)/2
            stack.extend([(lc,lz,depth+1,lo,mid),(rc,rz,depth+1,mid,hi)])
    return dict(status="certified" if maximum<=lim else "counterexample" if outside else "unresolved",
        target_radius=str(target),radius_upper=str(root_upper(maximum)),
        exact_radius_square_upper=str(maximum),actual_midpoint_radius_lower=float(lower)**.5,
        minimum_support_coefficient=str(minimum_support),worst=worst,
        cells=len(knots)-1,visited_boxes=box_count,leaves=leaves,unresolved=ambiguous,
        exact_counterexamples=outside,
        scope="Stored common-jet scalar meridian, before the endpoint true-donor blend")


def angular(doc,pilo,pihi):
    knots=list(map(Q,doc["knots"]));jets=[list(map(Q,r)) for r in doc["jets"]]
    if not doc["periodic"] or jets[0]!=jets[-1]:raise ValueError("nonperiodic shared angular jets")
    if any(b<=a for a,b in zip(knots,knots[1:])):raise ValueError("angular knot order")
    period=knots[-1]-knots[0]
    sigma_lo=period/(2*pihi);sigma_hi=period/(2*pilo)
    qlo,qhi=sigma_lo*sigma_lo,sigma_hi*sigma_hi
    minimum=None;maxnorm=Q(0);minimum_h=None;where=None
    for i,(a,b) in enumerate(zip(knots,knots[1:])):
        h=b-a;c=controls(jets[i],jets[i+1],h)
        d=derivative(c,h);dd=elevate(derivative(d,h),5)
        rho=[v+(qlo if w>=0 else qhi)*w for v,w in zip(c,dd)]
        m=min(rho)
        if minimum is None or m<minimum:minimum=m;where=dict(piece=i,coefficient=rho.index(m))
        minimum_h=min(c) if minimum_h is None else min(minimum_h,min(c))
        tangent=elevate(d,5)
        maxnorm=max(maxnorm,max(x*x+qhi*y*y for x,y in zip(c,tangent)))
    return dict(status="certified" if minimum>0 else "not_certified_by_coefficients",
        circle_definition="h(theta)=shared(a+P*theta/(2*pi)); theta in R/(2*pi Z)",
        rational_period=str(period),angular_scale_interval=[str(sigma_lo),str(sigma_hi)],
        rho_lower=str(minimum),rho_lower_approx=float(minimum),
        support_lower=str(minimum_h),origin_strictly_inside=minimum_h>0,
        whole_curve_radius_upper=str(root_upper(maxnorm)),whole_curve_radius_upper_approx=float(root_upper(maxnorm)),
        cells=len(knots)-1,exact_periodic_two_jet=jets[0]==jets[-1],worst=where,
        scope="The new genuine C2 normalized-angle support, not the unresealed old BPoly")


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--config",type=Path,required=True)
    parser.add_argument("--input",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_text())
    args.out.mkdir(parents=True,exist_ok=True);started=time.perf_counter_ns()
    rec=cfg["restore"][0]["files"][0];path=args.input/rec["name"];data=path.read_bytes()
    assert len(data)==rec["bytes"] and hashlib.sha256(data).hexdigest()==rec["sha256"]
    model=json.loads(data);pilo,pihi=pi_bounds();reports=[]
    for key in ("angular_0","angular_1"):
        for i,doc in enumerate(model[key]):
            row=dict(kind="angular",name=key,slot=i,**angular(doc,pilo,pihi));reports.append(row)
            print("SHARED_SUPPORT_CERTIFICATE "+json.dumps({k:row[k] for k in
                ("kind","name","slot","status","rho_lower_approx","whole_curve_radius_upper_approx","cells","exact_periodic_two_jet")}),flush=True)
    for i,doc in enumerate(model["meridians"]):
        row=dict(kind="meridian",name="meridians",slot=i,**scalar_meridian(doc,Q(cfg["target_radius"]),cfg["maximum_depth"]))
        reports.append(row)
        print("SHARED_SUPPORT_CERTIFICATE "+json.dumps(dict(kind="meridian",slot=i,status=row["status"],
            radius_upper_approx=float(Q(row["radius_upper"])),target_radius=cfg["target_radius"],
            cells=row["cells"],visited_boxes=row["visited_boxes"],unresolved=row["unresolved"],
            counterexample_count=len(row["exact_counterexamples"]))),flush=True)
    result=dict(status="complete",source_definition_sha256=rec["sha256"],reports=reports,
        scientific_wall_ns=time.perf_counter_ns()-started,
        counts=dict(retained_definitions=1,new_physical_points=0,new_material_inverses=0,
                    new_models=0,new_fits=0,new_graphs=0,new_pdes=0),
        whole_initial_surface_radius_certified=False,scope=cfg["scope"])
    output=args.out/"shared-support-certificates.json"
    output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    packed=output.read_bytes()
    print("SHARED_SUPPORT_COMPLETE "+json.dumps(dict(status="complete",
        scientific_wall_ns=result["scientific_wall_ns"],counts=result["counts"],
        file=dict(name=output.name,bytes=len(packed),sha256=hashlib.sha256(packed).hexdigest()))),flush=True)


if __name__=="__main__":main()
