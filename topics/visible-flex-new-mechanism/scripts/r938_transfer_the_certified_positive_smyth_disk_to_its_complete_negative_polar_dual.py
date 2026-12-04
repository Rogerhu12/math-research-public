"""Certified whole saddle polar caps from the saved positive disk's joint position and normal."""
import hashlib
import json
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from flint import arb, ctx


def ar(value):
    value = F(value)
    return arb(value.numerator) / arb(value.denominator)


def polynomial_product(a, b):
    product = [F(0)] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            product[i + j] += u * v
    return product


def scalar_facts():
    h, W = ar("1.17"), ar(".15")
    coefficient = W.sinh() / W
    k, weak = h * (1 + W.exp()), h * (W.exp() - 1)
    mean_w = W * (1 - coefficient*(2*h)**2/12 + coefficient*(2*h)**4/320 - coefficient**2*(2*h)**6/16128)
    length = 1 - (1-(-W).exp())*mean_w/W
    half_chord = (k * length).sin()/k
    lower_z = -length + (arb.pi()/2 - 1)/k
    upper_z = weak*length**2/2 + (k*length - arb.pi()/2 + (k*length).cos())/k
    assert k*length < arb.pi() and k*length > arb.pi()/2
    assert half_chord>ar(".29246") and length<ar(".912835")
    # e^{-w} >= 1 - W(1 - h^2 e^{-W} a^2 + A(2h)^4 a^4/64).
    # Constants in the polynomial are rounded towards a smaller lower bound.
    assert h**2*(-W).exp()>ar("1.178") and coefficient*(2*h)**4/64<ar(".471")
    hq=F("1.17")
    weight=[F(".85"),0,F(".15")*F("1.178"),0,-F(".15")*F(".471")]
    sine=[0,hq,0,-hq**3/6]
    cosine=[1-2*hq**2/9,2*hq**2/3,-hq**2/2]
    poly=polynomial_product(polynomial_product(weight,sine),cosine)
    macro=2*sum(F(a,i+1) for i,a in enumerate(poly))
    assert macro>F(".909")
    # Independent of the receiver and its spatial pose. Keep both ordered label shifts.
    theta=ar("2.229")
    strong_hi=theta.sin()/h-ar(".3644")
    strong_lo=ar("2.24").sin()/h-ar(".365549")
    weak_lo=ar(".99669")-ar(".110")/h
    rtest=ar(".260"); s=rtest*(theta-arb.pi()/2)
    assert strong_lo-ar(".62")*s/(1-ar(".62")**2).sqrt()>0
    assert strong_hi+rtest*(theta.sin()-1)<rtest
    assert 2*(weak_lo-ar("1.000002")*s)>ar("1.000002")*arb.pi()*rtest
    return dict(dual_arclength_upper=str(length),shape_norm_upper=str(k),negative_principal_magnitude_upper=str(weak),
                same_disk_far_half_chord_lower=str(half_chord),z_minus_pole_bounds=[str(lower_z),str(upper_z)],
                marker_exact_lower=str(macro),strong_radial_box=[str(strong_lo),str(strong_hi)],weak_radial_lower=str(weak_lo),
                any_receiver_reach_strict_upper=".260",any_thick_completion_diameter_strict_upper="2.60")


def transform(X, C, scale, height, radius):
    # World rotation diag(-1,1,-1), then translate the actual pole to +height.
    v=(radius-F(100,117))/F(".29")
    shift=height+F("1.06")-F(100,117)
    den=np.lcm(v.denominator,shift.denominator).item()
    den=int(den)
    a=int((1+v)*den);b=int(-v*den)
    bound=(abs(a)+abs(b))*3*scale+abs(int(shift*den))*scale
    if 90*bound>=2**63:raise OverflowError("direction dot-product bound")
    Y=a*X+b*C
    Y[:,0]*=-1;Y[:,2]*=-1
    Y[:,2]+=int(shift*den)*scale
    return Y,den*scale


def widths(Y, scale, direction_count, swap, node_error, coverage):
    x,y,z=abs(Y[:,0]),abs(Y[:,1]),Y[:,2]
    peak=F(0); direction=None
    for i in range(direction_count+1):
        for j in range(direction_count+1):
            for k in range(direction_count+1):
                if max(i,j,k)!=direction_count:continue
                xy=i*x+j*y
                reverse=i*y+j*x if swap else xy
                zz=k*z
                hi=max(int(np.max(xy+zz)),int(np.max(reverse-zz)))
                back=max(int(np.max(xy-zz)),int(np.max(reverse+zz)))
                candidate=F((hi+back)**2,(i*i+j*j+k*k)*scale**2)
                if candidate>peak:peak,direction=candidate,[i,j,k]
    low=ar(peak).sqrt()-2*node_error
    upper=(ar(peak).sqrt()+2*(node_error+coverage))/(1-ar(F(1,direction_count**2)))
    return low,upper,direction


def main():
    ctx.prec=120
    start=time.perf_counter_ns()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2])
    path=Path("restored-true-center-net.npz");raw=path.read_bytes()
    assert len(raw)==cfg["net_bytes"] and hashlib.sha256(raw).hexdigest()==cfg["net_sha256"]
    with np.load(path) as data:
        X=data["X"];C=data["C"];scale=int(data["scale"])
    assert scale==2**32 and X.shape==C.shape==(129*129,3)
    assert X.dtype==C.dtype==np.int64 and max(np.max(abs(X)),np.max(abs(C)))<3*scale
    stats=scalar_facts();weak=ar("1.17")*(ar(".15").exp()-1)
    net=ar(F(1,256))+arb.pi()/512
    px=ar(".002811")+ar(F(2,2**30))
    nf=ar(".008510")+ar(F(4,2**30))/ar(".29")
    report=dict(scalar=stats,placements=[],old_integrations=0,old_center_scans=0)
    def save():
        report["elapsed_ns"]=time.perf_counter_ns()-start
        (out/"summary.json").write_text(json.dumps(report,indent=2)+"\n")
    save()
    for height_text in cfg["pole_heights"]:
        height=F(height_text)
        for swap in (True,False):
            row=dict(height=height_text,lower_quarter_swapped=swap,states={})
            for radius_text in cfg["contracted_radii"]:
                r=F(radius_text);Y,den=transform(X,C,scale,height,r)
                error=px+ar(abs(F(100,117)-r))*nf
                cover=(1+ar(r)*weak)*net
                lo,up,d=widths(Y,den,cfg["directions"],swap,error,cover)
                zmin=ar(F(int(Y[:,2].min()),den))-error-cover
                row["states"][radius_text]=dict(diameter_lower=str(lo),diameter_upper=str(up),
                    diameter_plus_twice_radius_lower=str(lo+2*ar(r)),diameter_plus_twice_radius_upper=str(up+2*ar(r)),
                    minimum_upper_sheet_height_lower=str(zmin),witness_direction=d,
                    passes_center_budget_at_this_radius=bool(up+2*ar(r)<10*ar(r)))
                if r==0:
                    row["diameter_below_single_pole_ceiling"]=bool(up<ar("2.60"))
                    row["diameter_above_single_pole_ceiling"]=bool(lo>ar("2.60"))
            report["placements"].append(row);save()
            print("DUAL_POLAR_PLACEMENT",json.dumps(row),flush=True)
    print("DUAL_POLAR_SCALAR",json.dumps(stats),flush=True)


if __name__=="__main__":
    main()
