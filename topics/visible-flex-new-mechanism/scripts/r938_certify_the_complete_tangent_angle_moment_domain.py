"""Directed whole-parameter feasibility for the convex tangent-angle arc replacement."""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import json
from pathlib import Path
from time import monotonic

from r871_enneper_interval_equations import DEN,I,union,val

RADIUS=Q(121,1000)
NORMALIZED_RADIUS=Q(277,1000)
PARAMETERS=((Q(136,100),Q(155,100)),(Q(226,100),Q(331,100)))


@lru_cache(maxsize=100000)
def primitives(n):
    """atan, asinh, hypot(1,x) at a nonnegative exact source lattice point."""
    x=I(n,n)
    if not 0<=n<=6*DEN:raise ArithmeticError("positive slope outside the certified primitive domain")
    hyp=(1+x.sq()).sqrt()
    # atan halves twice; asinh halves three times before a small atanh series.
    z=x
    for _ in range(2):z=z/(1+(1+z.sq()).sqrt())
    y=x
    for _ in range(3):y=y/(2*(1+(1+y.sq()).sqrt())).sqrt()
    y=y/(1+(1+y.sq()).sqrt())
    if z.hi>DEN//2 or y.hi>DEN//3:raise ArithmeticError("range reduction failed")
    z2=z.sq();y2=y.sq()
    az=val(0);hy=val(0);pz=z;py=y
    for j in range(32):
        term=pz/(2*j+1)
        az=az-term if j%2 else az+term
        hy+=py/(2*j+1)
        pz=pz*z2;py=py*y2
    az=az+I(0,(pz/65).hi)  # first omitted index is even
    hy=hy+I(0,(py/(65*(1-y2))).hi)
    return 4*az,16*hy,hyp


def slope_functions(x):
    l=primitives(x.lo);r=primitives(x.hi)
    return tuple(I(a.lo,b.hi) for a,b in zip(l,r,strict=True))


def mean_length(m,k):
    # Integral of sqrt(1+(m+k(2v-1))^2) on 0..1. Increasing in each positive input.
    if k.lo<=m.hi:return None
    def node(mm,kk):
        a,b=kk-mm,kk+mm
        _,ah,ac=slope_functions(a);_,bh,bc=slope_functions(b)
        return (a*ac+ah+b*bc+bh)/(4*kk)
    low=node(I(m.lo,m.lo),I(k.lo,k.lo))
    high=node(I(m.hi,m.hi),I(k.hi,k.hi))
    return I(low.lo,high.hi)


def bounds(lo1,hi1,lo2,hi2):
    m,k=union(lo1,hi1),union(lo2,hi2)
    a,b=k-m,k+m
    ta,_,ha=slope_functions(a);tb,_,hb=slope_functions(b)
    ca=1/ha;cb=1/hb
    # tan(theta_A)=-a, tan(theta_B)=+b. Sine increases in positive slope;
    # cos decreases. The endpoint registers stay precise on each whole box.
    sa=I((I(a.lo,a.lo)/primitives(a.lo)[2]).lo,(I(a.hi,a.hi)/primitives(a.hi)[2]).hi)
    sb=I((I(b.lo,b.lo)/primitives(b.lo)[2]).lo,(I(b.hi,b.hi)/primitives(b.hi)[2]).hi)
    r=val(NORMALIZED_RADIUS)
    length=mean_length(m,k)
    if length is None:raise ArithmeticError("unexpected sign ordering")
    M=length-r*(ta+tb)
    X=1-r*(sa+sb);Z=m-r*(ca-cb)
    disk=M.sq()-X.sq()-Z.sq()
    linear=(ca+cb)*X+(sb-sa)*Z-(1+ca*cb-sa*sb)*M
    ends=[ha*ha.sq()/(2*k)-r,hb*hb.sq()/(2*k)-r]
    return [M,disk,linear,*ends]


def encode(value):return json.dumps(value,sort_keys=True,separators=(",",":")).encode()


def verify(max_depth):
    # All geometry inputs are evaluated by this public scientific entry point.
    lo1,hi1=PARAMETERS[0];lo2,hi2=PARAMETERS[1]
    stack=[(lo1,hi1,lo2,hi2,0)]
    digest=hashlib.sha256();minima=None;finished=undecided=0;max_seen=0;first=None
    start=monotonic()
    while stack:
        a,b,c,d,depth=stack.pop()
        max_seen=max(depth,max_seen)
        values=bounds(a,b,c,d)
        passed=all(x.lo>0 for x in values)
        if passed or depth>=max_depth or any(x.hi<=0 for x in values):
            state="passed" if passed else "unresolved"
            record=[*[str(x) for x in (a,b,c,d)],depth,state,[x.pack() for x in values]]
            digest.update(encode(record)+b"\n")
            if passed:
                finished+=1
                if minima is None:minima=[x.lo for x in values]
                else:minima=[min(l,x.lo) for l,x in zip(minima,values,strict=True)]
            else:
                undecided+=1
                if first is None:first=record
            continue
        if (b-a)*3>=d-c:
            m=(a+b)/2
            stack.extend([(m,b,c,d,depth+1),(a,m,c,d,depth+1)])
        else:
            m=(c+d)/2
            stack.extend([(a,b,m,d,depth+1),(a,b,c,m,depth+1)])
    return dict(parameters=[[str(x) for x in row] for row in PARAMETERS],
                normalized_radius=str(NORMALIZED_RADIUS),physical_radius=str(RADIUS),
                passed_leaves=finished,unresolved_leaves=undecided,maximum_depth=max_seen,
                dyadic_denominator=str(DEN),uniform_positive_lower_numerators=minima,
                order=["residual_mass","unit_disk_gap","chord_support_gap","left_radius_margin","right_radius_margin"],
                first_unresolved=first,complete_cover_sha256=digest.hexdigest(),elapsed_seconds=monotonic()-start,
                whole_box_proved=(undecided==0),whole_closed_shell_qualified=False)


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--max-depth",type=int,default=26)
    cli.add_argument("--output",type=Path,required=True)
    command=cli.parse_args()
    if not 0<=command.max_depth<=32:cli.error("choose a depth from 0 through 32")
    result=verify(command.max_depth)
    data=encode(result)+b"\n";command.output.write_bytes(data)
    print("R938_WHOLE_MOMENT_DOMAIN "+data.decode().strip(),flush=True)
    print("R938_SHA256 "+hashlib.sha256(data).hexdigest(),flush=True)
    if not result["whole_box_proved"]:raise SystemExit(2)
