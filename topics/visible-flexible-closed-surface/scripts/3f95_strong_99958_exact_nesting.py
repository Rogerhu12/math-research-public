"""Represent the same clamped position exactly after binary-rational 96-to-192 Boehm insertion."""
from bisect import bisect_right
from fractions import Fraction as Q
import hashlib
import math
from pathlib import Path
import numpy as np


def digest(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def full_knots(n):
    values=[Q(z) for z in np.linspace(0.,1.,n+1)]
    return [Q(0)]*5+values+[Q(1)]*5


def rational_insert(knots,control,u):
    p=5
    k=bisect_right(knots,u)-1
    if not knots[k]<u<knots[k+1]:
        raise ValueError("Only a new simple internal knot can be inserted")
    middle=[]
    for i in range(k-p+1,k+1):
        a=(u-knots[i])/(knots[i+p]-knots[i])
        middle.append(a*control[i]+(1-a)*control[i-1])
    return knots[:k+1]+[u]+knots[k+1:],control[:k-p+1]+middle+control[k:]


def exact_embedding(C,m,L,cap):
    if len(C)!=95:
        raise ValueError("The exact nested lift requires the realized 96-span position")
    modes=np.array([3*j for j in range(m+1) for a in range(3) if a!=1 or j],dtype=int)
    if C.shape!=(95,len(modes)) or not 0<=m<=80 or not np.isfinite(C).all():
        raise ValueError("The coarse finite tensor has unsupported dimensions")
    old=full_knots(96)
    new=full_knots(192)
    if new[5:-5:2]!=old[5:-5]:
        raise ArithmeticError("The 192 grid does not contain the actual binary 96 grid")
    zero=np.array([Q(0)]*C.shape[1],dtype=object)
    control=[zero]*3+[np.array([Q(v) for v in row],dtype=object) for row in C]+[zero]*3
    for u in new[6:-5:2]:
        old,control=rational_insert(old,control,u)
    if old!=new or len(control)!=197:
        raise ArithmeticError("Incorrect union of Boehm knots")
    P=np.array(control,dtype=object)
    rounded=np.array(P,dtype=np.float64)
    R=P-np.vectorize(Q,otypes=[object])(rounded)
    knots=new
    d=5
    length=Q(L)*Q(cap)
    bounds={}
    growth={j:np.array([(1+int(k))**j for k in modes],dtype=object) for j in range(4)}
    for a in range(4):
        for b in range(4-a):
            exact=max(sum(z) for z in abs(R)*growth[b])
            bounds[f"{a},{b}"]=math.nextafter(float(exact),math.inf) if exact else 0.
        if d==2:
            break
        den=np.array([length*(knots[i+d+1]-knots[i+1]) for i in range(len(R)-1)],dtype=object)
        if any(v<=0 for v in den):
            raise ArithmeticError("Invalid clamped derivative denominator")
        R=d*(R[1:]-R[:-1])/den[:,None]
        knots=knots[1:-1]
        d-=1
    if np.any(rounded[:3]) or np.any(rounded[-3:]):
        raise ArithmeticError("The clamped outer two-jets were altered")
    return rounded[3:-3].copy(),bounds


def recipe(parent,L):
    with np.load(parent,allow_pickle=False) as z:
        if "exactNestParentSHA" in z:
            raise ValueError("A repeated hierarchy requires its own exact rational residual")
        values={k:z[k].copy() for k in z.files}
    left,right=values["window"]
    if left!=0 or not 0<right<=1:
        raise ValueError("The angular/radial lifting window differs")
    C,bounds=exact_embedding(values["overlapC"],int(values["modes"]),L,float(right))
    return values,C,bounds


def create(parent,chart,L,out):
    values,C,bounds=recipe(parent,L)
    values.update(overlapC=C,previousOverlaySHA=digest(parent),fixedMaterialChartSHA=digest(chart),
                  exactNestParentSHA=digest(parent),exactNestRecipeSHA=digest(Path(__file__)),sourceSHA=digest(Path(__file__)))
    with out.open("xb") as f:
        np.savez_compressed(f,**values)
    return bounds


def validate(physical,parent,L):
    with np.load(physical,allow_pickle=False) as z:
        if "exactNestParentSHA" not in z:
            if parent is not None:
                raise ValueError("An exact nesting ancestor was supplied for a non-nested physical file")
            return None
        if parent is None or str(z["exactNestParentSHA"])!=digest(parent) or str(z["exactNestRecipeSHA"])!=digest(Path(__file__)):
            raise ValueError("A nested physical field requires its actual 96-span ancestor and exact insertion rule")
        descendant={k:z[k].copy() for k in ("overlapC","window","modes","seedSHA","frozenSHA","previousSHA")}
    original,C,bounds=recipe(parent,L)
    if C.shape!=descendant["overlapC"].shape or any(not np.array_equal(original[k],descendant[k]) for k in
                                                      ("window","modes","seedSHA","frozenSHA","previousSHA")):
        raise ArithmeticError("Mixed physical origins in the nested field")
    return bounds


def proof_padding(bounds):
    if bounds is None:
        return 2e-12
    a=max(bounds[f"{r},{b}"] for r in range(3) for b in range(3-r))
    return math.nextafter(2e-12+a,math.inf)


def save_child(field,path,coefficients,parent,source,ancestor):
    with path.open("xb") as out:
        np.savez_compressed(out,overlapC=coefficients,window=field.meta["window"],modes=field.M,
            seedSHA=field.ids[3],frozenSHA=field.ids[2],previousSHA=field.ids[4],
            effectiveMouthSHA=field.meta["effectiveMouthSHA"],sourceSHA=source,
            previousOverlaySHA=parent,fixedMaterialChartSHA=field.ids[-1],
            exactNestParentSHA=digest(ancestor),exactNestRecipeSHA=digest(Path(__file__)))


def spectral_roundoff(D,bounds,peak):
    if bounds is None:
        return 0.
    ev,eu=bounds["1,0"],bounds["0,1"]
    J=np.max(abs(D.J),axis=0)
    first=J[0]*ev+J[1]*eu
    second=J[2]*ev+J[3]*eu
    err=math.hypot(first,second)*(1+2e-12)+1e-280
    return math.nextafter((2*math.sqrt(1+peak)+err)*err*(1+2e-12),math.inf)


def certify_all(cg,options,ancestor,bounds):
    import inspect
    import json
    if bounds is None:
        return cg.whole_bridge(options)
    padding=proof_padding(bounds)
    # This insertion acts on the source of the final outer+inlet evaluator,
    # after streamed interval indexing and all four actual identities are bound.
    outer_marker="lo(x-2e-12),hi(y+2e-12)"
    outer_new=f"lo(x-{padding!r}),hi(y+{padding!r})"
    edit="    s=once(s,"+repr(outer_marker)+","+repr(outer_new)+")\n"
    marker="        s=once(s,marker,injected+marker)"
    code=cg.once(inspect.getsource(cg.whole_bridge),marker,"        injected+="+repr(edit)+"\n"+marker)
    env=dict(cg.__dict__)
    exec(compile(code,str(Path(__file__)),"exec"),env)
    result=env["whole_bridge"](options)
    result.update(exact_nest_ancestor=digest(ancestor),exact_nest_source=digest(Path(__file__)),
                  rational_minus_rounded_jet_bounds=bounds,total_coordinate_padding=padding)
    options.out.write_text(json.dumps(result,indent=2)+"\n")
    return result


def de_boor(T,P,x,p):
    k=min(len(P)-1,bisect_right(T,x)-1)
    d=[P[k-p+i] for i in range(p+1)]
    for r in range(1,p+1):
        for j in range(p,r-1,-1):
            i=k-p+j
            a=(x-T[i])/(T[i+p-r+1]-T[i])
            d[j]=(1-a)*d[j-1]+a*d[j]
    return d[p]


def fixture():
    """Exact-rational comparison of independent evaluations after all 96 insertions."""
    coarse=full_knots(96)
    fine=full_knots(192)
    old=[Q(0)]*3+[Q(float((i%13-5)/100003.)) for i in range(95)]+[Q(0)]*3
    T=coarse.copy()
    P=old.copy()
    for u in fine[6:-5:2]:
        T,P=rational_insert(T,P,u)
    if T!=fine:
        raise ArithmeticError("Physical refinement fixture has different knots")
    old_T,new_T=coarse.copy(),fine.copy()
    left,right=old.copy(),P.copy()
    hits=0
    locations=[Q(0),Q(1),Q(1,2),Q(1,997),Q(994,997),*fine[6:-5:9]]
    for p in (5,4,3):
        for x in locations:
            if de_boor(old_T,left,x,p)!=de_boor(new_T,right,x,p):
                raise ArithmeticError(("Exact nested physical spline changed",p,x))
            hits+=1
        if p>3:
            left=[p*(v-u)/(old_T[i+p+1]-old_T[i+1]) for i,(u,v) in enumerate(zip(left[:-1],left[1:]))]
            right=[p*(v-u)/(new_T[i+p+1]-new_T[i+1]) for i,(u,v) in enumerate(zip(right[:-1],right[1:]))]
            old_T,new_T=old_T[1:-1],new_T[1:-1]
    C=np.column_stack(([float(q) for q in old[3:-3]],np.zeros(95)))
    approx,bounds=exact_embedding(C,0,1.23,.72)
    if any(Q(x)!=Q(float(q)) for x,q in zip(approx[:,0],P[3:-3])):
        raise ArithmeticError("Incorrect rounded center of exact Boehm control")
    return dict(exact_whole_position_and_two_jet_equalities=hits,retained_old_knots=len(coarse[5:-5]),
                new_spans=192,example_uniform_coordinate_jet_remainders=bounds)


if __name__=="__main__":
    import argparse
    import json
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fixture",action="store_true",required=True)
    p.parse_args()
    print(json.dumps(fixture(),allow_nan=False),flush=True)
