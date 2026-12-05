"""Bound new actual Released supports and the additive area polynomial exactly.

Read only the in-place metadata exported by the stratified shared-initial run.
All floating source coefficients are interpreted as their exact binary rationals.
No physical surface, inverse, PDE, fit, previously paid extrema, or old support
certificate is evaluated again.
"""
import argparse,hashlib,json,time
from pathlib import Path
from fractions import Fraction as Q
from math import comb
import numpy as np
import r939_certify_the_new_shared_angular_supports_and_both_complete_scalar_meridians_by_exact_bernstein_bounds as cert


def rational(x):
    return Q(x.item() if isinstance(x,np.generic) else x)


def trim(p):
    p=list(p)
    while len(p)>1 and not p[-1]:p.pop()
    return p


def plus(p,q):
    r=[Q(0)]*max(len(p),len(q))
    for i,a in enumerate(p):r[i]+=a
    for i,a in enumerate(q):r[i]+=a
    return trim(r)


def times(p,q):
    r=[Q(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):r[i+j]+=a*b
    return trim(r)


def scale(p,a):return trim([a*v for v in p])
def diff(p):return [i*p[i] for i in range(1,len(p))] or [Q(0)]


def bernstein(p,lo=-1,hi=1,degree=None):
    p=list(p);n=len(p)-1 if degree is None else degree
    if n<len(p)-1:raise ValueError("Degree elevation cannot lower a polynomial")
    lo,hi=Q(lo),Q(hi);a=[Q(0)]*(n+1)
    for k,v in enumerate(p):
        for j in range(k+1):a[j]+=v*comb(k,j)*lo**(k-j)*(hi-lo)**j
    return [sum((a[j]*Q(comb(i,j),comb(n,j)) for j in range(i+1)),Q(0)) for i in range(n+1)]


def hull(c,depth):
    current=[list(c)]
    for unused in range(depth):current=[v for row in current for v in cert.split(row)]
    return min(min(row) for row in current),max(max(row) for row in current)


def chebyshev(n):
    out=[[Q(1)]]
    if n>1:out.append([Q(0),Q(1)])
    while len(out)<n:out.append(plus(times([Q(0),Q(2)],out[-1]),scale(out[-2],-1)))
    return out


def polynomials(row):
    T=chebyshev(len(row));p=[Q(0)]
    for a,t in zip(row,T):p=plus(p,scale(t,a))
    p=times([Q(1),Q(0),Q(-1)],p)
    d=diff(p);dd=diff(d)
    rho=plus(plus(p,scale(times([Q(1),Q(0),Q(-1)],dd),4)),scale(times([Q(0),Q(1)],d),-4))
    radius_square=plus(times(p,p),scale(times([Q(1),Q(0),Q(-1)],times(d,d)),4))
    return p,rho,radius_square


def lagrange_to_bernstein(n):
    answer=[]
    for k in range(n+1):
        p=[Q(1)];x=Q(k,n);den=Q(1)
        for j in range(n+1):
            if j==k:continue
            y=Q(j,n);p=times(p,[-y,Q(1)]);den*=x-y
        answer.append(bernstein(scale(p,1/den),0,1,n))
    return [[answer[k][i] for k in range(n+1)] for i in range(n+1)]


def de_boor(knots,C,x,degree=5):
    n=len(C)
    if x==knots[-1]:k=n-1
    else:
        k=next(i for i in range(degree,n) if knots[i]<=x<knots[i+1])
    d=[list(C[j+k-degree]) for j in range(degree+1)]
    for r in range(1,degree+1):
        for j in range(degree,r-1,-1):
            den=knots[j+1+k-r]-knots[j+k-degree]
            alpha=(x-knots[j+k-degree])/den
            d[j]=[(1-alpha)*a+alpha*b for a,b in zip(d[j-1],d[j])]
    return d[degree]


def spline_cell_controls(knots,C,a,b):
    samples=[de_boor(knots,C,a+(b-a)*Q(k,5)) for k in range(6)]
    L=lagrange_to_bernstein(5)
    return [[sum((L[i][k]*samples[k][j] for k in range(6)),Q(0))
             for j in range(len(C[0]))] for i in range(6)]


def actual_additive(arrays,depth):
    raw=arrays["area_shape_coeff"];co=[[rational(x) for x in row] for row in raw]
    assert raw.shape==(16,7)
    rows=[];rmax=Q(0)
    for i,row in enumerate(co):
        p,rho,square=polynomials(row)
        pl,pu=hull(bernstein(p,degree=8),depth)
        rl,ru=hull(bernstein(rho,degree=8),depth)
        unused,rad=hull(bernstein(square,degree=16),depth)
        rmax=max(rmax,rad)
        rows.append(dict(row=i,h_interval=[pl,pu],rho_interval=[rl,ru],planar_radius_upper=cert.root_upper(rad)))
    knots=list(map(rational,arrays["normalized_knots"]))
    zeros=[Q(0)]*7;C=[zeros.copy() for unused in range(3)]+co+[zeros.copy() for unused in range(3)]
    assert len(knots)==len(C)+6
    pieces=[]
    for a,b in zip(knots,knots[1:]):
        if b<=a:continue
        P=spline_cell_controls(knots,C,a,b);hr=[];rr=[]
        for row in P:
            p,rho,unused=polynomials(row)
            hr.append(hull(bernstein(p,degree=8),depth))
            rr.append(hull(bernstein(rho,degree=8),depth))
        pieces.append(dict(normalized_height=[a,b],
            h_interval=[min(v[0] for v in hr),max(v[1] for v in hr)],
            rho_interval=[min(v[0] for v in rr),max(v[1] for v in rr)]))
    # The active radial B-spline sum is at most one; include the zero control.
    bounds=dict(h_interval=[min(Q(0),min(v["h_interval"][0] for v in rows)),max(Q(0),max(v["h_interval"][1] for v in rows))],
        rho_interval=[min(Q(0),min(v["rho_interval"][0] for v in rows)),max(Q(0),max(v["rho_interval"][1] for v in rows))],
        planar_radius_upper=cert.root_upper(rmax),
        formula="P(x)=(1-x*x)*sum(c_j*T_j(x)); x=cos(2*phi); rho=P+4*(1-x*x)*P''-4*x*P'",
        exact_matrix_shape=list(raw.shape),angular_subdivision_depth=depth,rows=rows,radial_cells=pieces,
        all_physical_mirror_values_and_first_angular_derivatives_are_zero=True)
    return bounds


def exact_mix(arrays,meta):
    W=[[rational(x) for x in row] for row in arrays["normalized_weights"]]
    sums=[sum(row,Q(0)) for row in W]
    A=list(map(rational,arrays["release_weights"]));total=sum(A,Q(0))
    return dict(weight_shape=list(arrays["normalized_weights"].shape),
        minimum_weight=min(min(row) for row in W),
        exact_row_sum_interval=[min(sums),max(sums)],maximum_row_sum_error=max(abs(x-1) for x in sums),
        all_weights_nonnegative=all(x>=0 for row in W for x in row),
        release_weights=A,release_weight_sum=total,
        release_weights_nonnegative=all(x>=0 for x in A),release_sum_at_most_one=total<=1,
        normalized_stop=meta.get("normalized_d"),normalized_fade=meta.get("normalized_fade"),
        domain={k:v for k,v in meta.items() if k.startswith("domain_")},
        shape_identity="The Independent area field is additive, while normalized_weights and release_weights are separate physical mixture coefficients.")


def frozen_arms(arrays,meta):
    lo,hi=cert.pi_bounds();out=[]
    for j in range(4):
        prefix="released_arm_"+str(j)+"_"
        grid=list(map(rational,arrays[prefix+"poly_grid"]))
        nodes=[[rational(x) for x in row] for row in arrays[prefix+"poly_nodes"]]
        if len(grid)!=len(nodes)+1:raise ValueError("Actual Released common-jet shape")
        doc=dict(knots=grid,jets=nodes+[nodes[0]],periodic=True)
        row=cert.angular(doc,lo,hi)
        row.update(arm=j,clock=[meta[prefix+"d"],meta[prefix+"fade"]],
            saved_axes=[rational(x) for x in arrays[prefix+"axes"]])
        # Values at physical quarter-turns correspond to the saved period quarters.
        exact_axes=[]
        for x in (grid[0],grid[0]+(grid[-1]-grid[0])/4):
            k=next((k for k,t in enumerate(grid[:-1]) if t==x),None)
            if k is None:raise ValueError("The prescribed quarter-turn is not an actual saved shared knot")
            exact_axes.append(nodes[k][0])
        row["exact_quarter_turn_axes"]=exact_axes
        row["saved_axes_exactly_match_common_jet_values"]=row["saved_axes"]==exact_axes
        out.append(row)
    return out


def profile_metadata(arrays,meta):
    rows=[]
    for i in range(9):
        prefix="profile_"+str(i)+"_";row=dict(profile=i,type=meta[prefix+"type"])
        for k,v in meta.items():
            if k.startswith(prefix) and k!=prefix+"type":row[k[len(prefix):]]=v
        for k,v in arrays.items():
            if not k.startswith(prefix):continue
            row[k[len(prefix):]]=v.tolist()
        if row["type"]=="SymmetricEllipses":
            matrices=[[[rational(x) for x in line] for line in M] for M in arrays[prefix+"matrices"]]
            row["exact_symmetric_parts_positive_definite"]=all(M[0][0]>0 and M[0][0]*M[1][1]-((M[0][1]+M[1][0])/2)**2>0 for M in matrices)
            row["exact_antisymmetric_entry_max"]=max(abs(M[0][1]-M[1][0]) for M in matrices)
        rows.append(row)
    return rows


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--config",type=Path,required=True)
    ap.add_argument("--input",type=Path,required=True);ap.add_argument("--out",type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_text());start=time.perf_counter_ns()
    a.out.mkdir(parents=True,exist_ok=True)
    for rec in cfg["restore"][0]["files"]:
        p=a.input/rec["name"]
        assert p.stat().st_size==rec["bytes"]
        with p.open("rb") as f:assert hashlib.file_digest(f,"sha256").hexdigest()==rec["sha256"]
    stem="shared-initial-complete-support-targets-and-native-nodal-jets"
    meta=json.loads((a.input/(stem+".json")).read_text())
    with np.load(a.input/(stem+".npz"),allow_pickle=False) as saved:
        # Native nodes stay on disk; they were already certified by the other worker.
        arrays={k:saved[k] for k in saved.files if not k.startswith("native_")}
    mixture=exact_mix(arrays,meta);additive=actual_additive(arrays,int(cfg["angular_subdivision_depth"]))
    arms=frozen_arms(arrays,meta);profiles=profile_metadata(arrays,meta)
    result=dict(status="complete",scope=cfg["scope"],mixture=mixture,additive=additive,
        released_frozen_supports=arms,profiles=profiles,
        input_arrays={k:dict(shape=list(v.shape),dtype=str(v.dtype)) for k,v in arrays.items()},
        counts=dict(retained_definition_files=2,new_physical_points=0,new_material_inversions=0,
            old_two_angular_supports_recomputed=0,new_frozen_arm_certificates=4,
            new_models=0,new_fits=0,new_graphs=0,new_pdes=0),
        whole_initial_surface_convexity_certified=False,whole_initial_surface_radius_certified=False,
        scientific_wall_ns=time.perf_counter_ns()-start)
    path=a.out/"released-support-and-additive-area-certificates.json"
    path.write_text(json.dumps(result,indent=2,default=lambda v:str(v) if isinstance(v,Q) else v,allow_nan=False)+"\n")
    simple=lambda pair:[float(x) for x in pair]
    print("NEW_INITIAL_MIXTURE",json.dumps(dict(shape=mixture["weight_shape"],minimum=float(mixture["minimum_weight"]),
        row_sum_error=float(mixture["maximum_row_sum_error"]),release=[float(x) for x in mixture["release_weights"]],
        release_sum=float(mixture["release_weight_sum"]),release_sum_at_most_one=mixture["release_sum_at_most_one"],
        domain=mixture["domain"],normalized_stop=mixture["normalized_stop"],normalized_fade=mixture["normalized_fade"])),flush=True)
    print("NEW_INITIAL_ADDITIVE",json.dumps(dict(h=simple(additive["h_interval"]),rho=simple(additive["rho_interval"]),
        planar_radius_upper=float(additive["planar_radius_upper"]),radial_cells=len(additive["radial_cells"]))),flush=True)
    for row in additive["radial_cells"]:
        print("NEW_INITIAL_ADDITIVE_RADIAL",json.dumps({k:simple(v) for k,v in row.items()}),flush=True)
    for row in arms:
        print("NEW_INITIAL_FROZEN_ARM",json.dumps({k:row[k] for k in ("arm","clock","status","rho_lower_approx","whole_curve_radius_upper_approx","saved_axes_exactly_match_common_jet_values")}),flush=True)
    print("NEW_INITIAL_PROFILE_METADATA",json.dumps(profiles,default=lambda v:str(v) if isinstance(v,Q) else v),flush=True)
    data=path.read_bytes()
    print("NEW_INITIAL_SUPPORT_PARTS_COMPLETE",json.dumps(dict(status="complete",scientific_wall_ns=result["scientific_wall_ns"],
        counts=result["counts"],file=dict(name=path.name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))),flush=True)


if __name__=="__main__":main()
