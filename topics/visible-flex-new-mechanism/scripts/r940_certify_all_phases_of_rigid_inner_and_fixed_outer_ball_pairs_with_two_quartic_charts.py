"""Directed full-phase sphere/point gaps for the actual conjugated inner motion.

X(theta) = Rz(-theta) [d + Q Rz(theta) Q.T (x-d)].
Q must come from a mathematically orthogonal definition, not an unverified
floating point matrix. The two finite half-angle charts cover the whole circle.

This kernel certifies only the supplied point/ball-center enclosures. Geometry,
unit normals, collar joins and full spatial coverage need their own provenance.
No PDE, optimization or reconstruction of an old physical sample grid occurs.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import comb, ceil, log2, nextafter, inf, isfinite
import json
from pathlib import Path
from flint import arb, ctx


def rat(x):
    if isinstance(x,F): return x
    if isinstance(x,float): return F(x)
    return F(x)


def A(x):
    if isinstance(x,arb): return x
    if isinstance(x,dict):
        lo,hi=rat(x["lower"]),rat(x["upper"])
        if lo>hi: raise ValueError("reversed input enclosure")
        return A(lo).union(A(hi))
    x=rat(x)
    return arb(x.numerator)/x.denominator


def lower(x):
    return nextafter(float(x.lower()),-inf)


def upper(x):
    return nextafter(float(x.upper()),inf)


def vec(v): return tuple(A(x) for x in v)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(a,b): return tuple(x*b for x in a)
def dot(a,b): return sum((x*y for x,y in zip(a,b)),arb(0))
def mat(Q,x): return tuple(dot(row,x) for row in Q)
def transpose(Q): return tuple(zip(*Q))
def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


@dataclass(frozen=True)
class OrthogonalFrame:
    matrix: tuple
    definition: dict


def y_rotation(angle):
    a=A(angle);c=a.cos();s=a.sin();z=arb(0);o=arb(1)
    return OrthogonalFrame(((c,z,s),(z,o,z),(-s,z,c)),
                           dict(kind="exact-y-angle",angle=str(rat(angle))))


def rational_orthogonal_matrix(rows):
    q=tuple(tuple(rat(x) for x in row) for row in rows)
    if len(q)!=3 or any(len(row)!=3 for row in q):
        raise ValueError("orthogonal frame must be 3 by 3")
    for i in range(3):
        for j in range(3):
            if sum((q[k][i]*q[k][j] for k in range(3)),F(0))!=int(i==j):
                raise ValueError("literal rational matrix is not exactly orthogonal")
    return OrthogonalFrame(tuple(vec(row) for row in q),
                           dict(kind="exact-rational-orthogonal-matrix",
                                rows=[[str(x) for x in row] for row in q]))


def quaternion_rotation(values):
    w,x,y,z=tuple(rat(v) for v in values)
    h=w*w+x*x+y*y+z*z
    if h==0: raise ValueError("zero quaternion")
    b=2/h
    return rational_orthogonal_matrix((
        (1-b*(y*y+z*z),b*(x*y-w*z),b*(x*z+w*y)),
        (b*(x*y+w*z),1-b*(x*x+z*z),b*(y*z-w*x)),
        (b*(x*z-w*y),b*(y*z+w*x),1-b*(x*x+y*y))))


def frame_from_json(v):
    if v["kind"]=="y-angle": return y_rotation(v["angle"])
    if v["kind"]=="rational-quaternion": return quaternion_rotation(v["values"])
    if v["kind"]=="rational-matrix": return rational_orthogonal_matrix(v["rows"])
    raise ValueError("unsupported exact frame definition")


def conjugate_gap_coefficients(moving,fixed,frame,center,radius):
    """Return k0,kc1,ks1,kc2,ks2 for squared distance minus radius squared."""
    if not isinstance(frame,OrthogonalFrame):
        raise TypeError("use a verified orthogonal-frame definition")
    x,y,d=vec(moving),vec(fixed),vec(center);r=A(radius);Q=frame.matrix
    v=mat(transpose(Q),sub(x,d))
    a=add(d,scale(tuple(row[2] for row in Q),v[2]))
    b=mat(Q,(v[0],v[1],arb(0)))
    e=mat(Q,(-v[1],v[0],arb(0)))
    aa=lambda z:y[0]*z[0]+y[1]*z[1]
    bb=lambda z:y[0]*z[1]-y[1]*z[0]
    cc=lambda z:y[2]*z[2]
    return (dot(a,a)+v[0]*v[0]+v[1]*v[1]+dot(y,y)-r*r-2*cc(a)-aa(b)-bb(e),
            2*(dot(a,b)-aa(a)-cc(b)),
            2*(dot(a,e)-bb(a)-cc(e)),
            -aa(b)+bb(e),-bb(b)-aa(e))


def half_angle_quartic(k):
    z,c,s,cc,ss=k
    return (z+c+cc,2*s+4*ss,2*z-6*cc,2*s-4*ss,z-c+cc)


def second_chart(p):
    # theta = pi + 2 atan(t), so t^4 p(-1/t) gives this polynomial.
    return tuple((-x if j%2 else x) for j,x in enumerate(reversed(p)))


def bernstein_on_minus_one_to_one(p):
    n=len(p)-1
    powers=[sum((p[i]*comb(i,j)*((-1)**(i-j))*2**j
                 for i in range(j,n+1)),arb(0)) for j in range(n+1)]
    return tuple(sum((powers[j]*A(F(comb(k,j),comb(n,j)))
                      for j in range(k+1)),arb(0)) for k in range(n+1))


def halves(b):
    row=list(b);left=[row[0]];right=[row[-1]]
    while len(row)>1:
        row=[(a+c)/2 for a,c in zip(row,row[1:])]
        left.append(row[0]);right.append(row[-1])
    return tuple(left),tuple(reversed(right))


def evaluate(p,t):
    a=arb(0);t=A(t)
    for c in reversed(p): a=a*t+c
    return a


def bound_chart(p,chart,max_depth=24,max_boxes=100000):
    stack=[(0,0,bernstein_on_minus_one_to_one(p))]
    passed=[];unresolved=[];count=0;paid=F(0)
    while stack:
        if count>=max_boxes:
            unresolved.extend((depth,index,"box-budget") for depth,index,b in stack)
            stack=[]
            break
        depth,index,b=stack.pop();count+=1
        if all(x.lower()>=0 for x in b):
            # The half-angle denominator (1+t^2)^2 lies in [1,4].
            raw=min(lower(x) for x in b)
            gap_lower=max(0.,nextafter(max(0.,raw)/4,-inf))
            passed.append(dict(depth=depth,index=index,gap_lower=gap_lower))
            paid+=F(1,2**depth)
            continue
        t=F(-1)+F(2*index+1,2**depth)
        at=A(t);den=1+at*at
        val=evaluate(p,t)/(den*den)
        if val.upper()<0:
            return dict(status="violated",chart=chart,checked=count,
                        witness=dict(half_angle=str(t),
                                     angle_definition=("2 atan(t)" if chart==0 else "pi + 2 atan(t)"),
                                     gap_upper=upper(val)),
                        certified_fraction=str(paid),passed=passed)
        if depth==max_depth:
            unresolved.append((depth,index,"depth-budget"))
            continue
        l,r=halves(b)
        stack.append((depth+1,2*index+1,r))
        stack.append((depth+1,2*index,l))
    unvol=sum((F(1,2**d) for d,i,why in unresolved),F(0))
    if paid+unvol!=1:
        raise ArithmeticError("the exact chart cover lost or duplicated an interval")
    return dict(status="certified" if paid==1 else "unresolved",chart=chart,
                checked=count,certified_fraction=str(paid),
                unresolved_fraction=str(unvol),passed=passed,unresolved=unresolved)


def certify_conjugate_pair(moving,fixed,frame,center,radius,max_depth=24,max_boxes=100000):
    p=half_angle_quartic(conjugate_gap_coefficients(moving,fixed,frame,center,radius))
    rows=[]
    for chart,q in enumerate((p,second_chart(p))):
        row=bound_chart(q,chart,max_depth,max_boxes);rows.append(row)
        if row["status"]=="violated":
            return dict(status="violated",charts=rows)
    status="certified" if all(row["status"]=="certified" for row in rows) else "unresolved"
    return dict(status=status,charts=rows)


def sqrt_known_nonnegative(x):
    """Only use for an expression independently known to be nonnegative."""
    if x.upper()<0: raise ArithmeticError("negative enclosure for a squared norm")
    if x.lower()>=0: return x.sqrt()
    if x.upper()==0: return arb(0)
    u=upper(x)
    if not isfinite(u) or u<=0: raise ArithmeticError(("unbounded squared norm",str(x)))
    exponent=ceil(log2(u))
    cap=F(2)**exponent
    while A(cap)<x.upper(): cap*=2;exponent+=1
    # A power-of-two upper endpoint makes [0,cap] an exact Arb ball.
    return arb((1,exponent-1),(1,exponent-1)).sqrt()


def squared_norm_with_real_endpoints(values):
    # Bound the real square before returning to ball arithmetic, including a
    # component interval which contains zero. Do not evaluate a generic real
    # power of an interval that crosses the logarithmic branch point.
    total=arb(0)
    for v in values:
        lo,hi=v.lower(),v.upper()
        if not v.is_finite(): raise ArithmeticError(("nonfinite vector component",str(v)))
        low=arb(0) if lo<=0 and hi>=0 else min(abs(lo),abs(hi))
        high=max(abs(lo),abs(hi))
        total=total+(low*low).union(high*high)
    return total


def one_axis_minimum_gap(moving,fixed,unit_axis,center,radius):
    """Closed minimum for every rotation about a mathematically unit axis."""
    x,y,n,d=map(vec,(moving,fixed,unit_axis,center));r=A(radius)
    cx,cy=cross(sub(x,d),n),cross(sub(y,d),n)
    rx=sqrt_known_nonnegative(squared_norm_with_real_endpoints(cx))
    ry=sqrt_known_nonnegative(squared_norm_with_real_endpoints(cy))
    axial=dot(sub(x,y),n)
    diff=rx-ry
    return diff*diff+axial*axial-r*r


def four_ordered_ball_pairs(moving,moving_normal,fixed,fixed_normal,radius):
    """Form all signs in both source directions; the normals are input enclosures."""
    x,n,y,m=map(vec,(moving,moving_normal,fixed,fixed_normal));r=A(radius)
    out=[]
    for sign in (-1,1):
        out.append((f"moving-source-{sign}",add(x,scale(n,sign*r)),y))
        out.append((f"fixed-source-{sign}",x,add(y,scale(m,sign*r))))
    return out


def run(config,out):
    ctx.prec=int(config.get("precision",180))
    radius=rat(config["radius"])
    if radius<0: raise ValueError("negative sphere radius")
    frame=frame_from_json(config["frame"])
    center=config["center"];rows=[]
    mode=config.get("motion","conjugated-inner")
    for i,pair in enumerate(config["pairs"]):
        if "moving_normal" in pair or "fixed_normal" in pair:
            pending=four_ordered_ball_pairs(pair["moving"],pair["moving_normal"],
                                           pair["fixed"],pair["fixed_normal"],radius)
        else:
            pending=[("supplied-point-or-center",pair["moving"],pair["fixed"])]
        for tag,x,y in pending:
            if mode=="conjugated-inner":
                result=certify_conjugate_pair(x,y,frame,center,radius,
                    int(config.get("max_depth",24)),int(config.get("max_boxes",100000)))
            elif mode in ("rotation-about-z","rotation-about-tilted-axis"):
                axis=(0,0,1) if mode=="rotation-about-z" else tuple(row[2] for row in frame.matrix)
                origin=(0,0,0) if mode=="rotation-about-z" else center
                gap=one_axis_minimum_gap(x,y,axis,origin,radius)
                result=dict(status=("certified" if gap.lower()>=0 else
                                    "violated" if gap.upper()<0 else "unresolved"),
                            minimum_gap_enclosure=[lower(gap),upper(gap)])
            else: raise ValueError("unrecognized physical motion")
            rows.append(dict(pair=i,name=pair.get("name",str(i)),ordered_ball=tag,**result))
    status=("violated" if any(x["status"]=="violated" for x in rows) else
            "certified" if all(x["status"]=="certified" for x in rows) else "unresolved")
    result=dict(status=status,motion=mode,frame=frame.definition,
                radius=str(radius),precision=ctx.prec,rows=rows,
                scope=config.get("scope","Only supplied point/center enclosures and all phases."),
                new_geometry_evaluations=0,new_pdes=0,new_optimizers=0)
    out.mkdir(parents=True,exist_ok=True)
    (out/"full-phase-pairs.json").write_text(json.dumps(result,indent=2)+"\n")
    print("DIRECTED_ALL_PHASE_PAIRS",json.dumps({k:v for k,v in result.items() if k!="rows"}),flush=True)
    return result


if __name__=="__main__":
    import sys
    run(json.loads(Path(sys.argv[1]).read_bytes()),Path(sys.argv[2]))
