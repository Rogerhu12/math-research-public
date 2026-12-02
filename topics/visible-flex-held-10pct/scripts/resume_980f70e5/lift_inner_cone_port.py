"""Bound the exact left Hermite completion to the analytic material cone and its normalized metric increment."""
import argparse
import json
import math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from arc_port_jet import sha


def up(q):
    return math.nextafter(float(q),math.inf)


def root_up(q):
    y=math.nextafter(math.sqrt(float(q)),math.inf)
    while Q(y)*Q(y)<q:y=math.nextafter(y,math.inf)
    return Q(y)


def bern(p):
    n=len(p)-1
    return [sum(Q(math.comb(j,k),math.comb(n,k))*p[k] for k in range(j+1)) for j in range(n+1)]


def subdivision(a,n=6):
    if n==0:return max(map(abs,a))
    b=list(a);left=[b[0]];right=[b[-1]]
    while len(b)>1:
        b=[(x+y)/2 for x,y in zip(b,b[1:])];left.append(b[0]);right.append(b[-1])
    return max(subdivision(left,n-1),subdivision(right[::-1],n-1))


def table():
    basis=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,Q(1,2),Q(-3,2),Q(3,2),Q(-1,2)]]
    result=[]
    for coeff in basis:
        row=[]
        for _ in range(3):
            row.append(subdivision(bern(coeff)))
            coeff=[(i+1)*v for i,v in enumerate(coeff[1:])]
        result.append(row)
    return result


def spectrum(jets,odd,even,axis,b):
    m=len(odd);fs=odd if axis<2 else np.r_[0,even]
    row=jets[b,axis*m:(axis+1)*m] if axis<2 else jets[b,2*m:]
    return {int(f):Q(float(c)) for f,c in zip(fs,row)}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("certificate","port","physical","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--shoulder",type=Path)
    p.add_argument("--width",type=Q,default=Q(1,50))
    p.add_argument("--base-metric",type=Q,required=True,
        help="Independent bound for this actual finite inner collar, or a comparison level for the increment only")
    p.add_argument("--cone-height",type=Q,default=Q(0))
    a=p.parse_args();cert=json.loads(a.certificate.read_bytes());phys=json.loads(a.physical.read_bytes())
    assert cert["arrays"]==sha(a.port) and cert["physical"]==sha(a.physical)
    s=Q(cert["material_end"]);L=Q(phys["profile"]["stored_domain_end"]);w=a.width
    assert 0<w<s<L
    with np.load(a.port) as z:
        o=z["odd"];e=z["even"];P=z["jets"];assert Q(float(z["inner_end"]))==s
    mismatch=[[Q(v) for v in row] for row in cert["boundary_L1_by_radial_and_angular_order"]]
    if a.shoulder:
        receipt=json.loads(a.shoulder.with_suffix(".json").read_bytes());assert receipt["arrays"]==sha(a.shoulder)
        with np.load(a.shoulder) as f:
            k=np.where(f["knots"]==float(s))[0];assert len(k)==1 and f["lift_width"].item()<s-w
            assert Q(f["chart_E0"].item())==Q(.45299999999999996) and Q(float(f["knots"][-1]))==L
            F=f["jets"][:,:,k[0]];fo,fe=f["odd"],f["even"]
        for b in range(3):
            for ax in range(3):
                cf=spectrum(P,o,e,ax,b);old=spectrum(F,fo,fe,ax,b)
                if ax==2 and b==0:cf[0]+=a.cone_height
                for j in set(cf)|set(old):
                    amp=abs(cf.get(j,0)-old.get(j,0))
                    for d in range(3):mismatch[b][d]+=amp*j**d
    bases=table()
    # t=(s_m-s)/width has its zero at the right endpoint. Multipliers
    # (-1)^b width^b H_b(t) impose exactly the three specified radial jets.
    corrected=[[sum(w**(b-i)*bases[b][i]*mismatch[b][j] for b in range(3)) for j in range(3)] for i in range(3)]
    e0=Q(.45299999999999996)
    clip=lambda t:min(Q(1),max(Q(0),4*t/L-3))
    u0,u1=clip(s-w),clip(s)
    maxe=e0*(1-u0**3*(10-15*u0+6*u0**2))
    mid=min(u1,max(u0,Q(1,2)));maxep=120*e0*mid**2*(1-mid)**2/L
    # max |sin(2 psi)/(1-e cos(2 psi))| is exactly 1/sqrt(1-e^2).
    shear=maxep*root_up(1/(1-maxe**2))/2
    hp=Q(phys["profile"]["coordinate_derivative_interval"][0])
    rmin=Q(phys["profile"]["minimum_physical_radius"])
    ds=(corrected[1][0]+shear*corrected[0][1])/hp
    dt=corrected[0][1]/(rmin*(1-maxe))
    change=root_up(ds*ds+dt*dt)
    addition=2*root_up(1+a.base_metric)*change+change*change
    out=dict(source=sha(Path(__file__)),certificate=sha(a.certificate),port=sha(a.port),
        physical=sha(a.physical),shoulder=sha(a.shoulder) if a.shoulder else None,
        width=str(w),cone_vertical=str(a.cone_height),base_metric_assumed=str(a.base_metric),
        boundary_error_by_s_and_psi=[[up(v) for v in x] for x in mismatch],
        completion_error_by_s_and_psi=[[up(v) for v in x] for x in corrected],
        normalized_first_jet_upper=up(change),metric_increment_upper=up(addition),
        conditional_metric_upper=up(a.base_metric+addition),
        scope="Exact C2 join to the complete analytic cone. Without an original shoulder input the reader certifies only the correction from the specified finite port; the starting metric bound is an explicit hypothesis.")
    a.out.write_text(json.dumps(out,indent=2)+"\n");print(out["metric_increment_upper"],out["conditional_metric_upper"])


if __name__=="__main__":
    main()
