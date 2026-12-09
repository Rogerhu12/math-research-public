"""Complete the 123-point middle-phase jet bank without recomputing the first fifteen implicit projections."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
import r940_compute_genuine_signed_distance_material_two_jets_at_the_middle_contacts_of_the_three_repaired_torus_fields as core
import r940_certify_both_registered_endpoint_displacements_of_the_complete_material_spline_torus_by_exact_cardinal_weights_and_control_diameters as exact
import r940_transfer_the_enclosed_middle_torus_positions_to_each_genuinely_accepted_endpoint_bounded_spline_step_without_repeating_the_raw_oracle as transfer
import r940_use_six_signed_distance_values_to_register_every_material_of_a_reached_parallel_torus_by_one_global_C2_chart as surface

old=core.old
ONE=core.UNIT
R=Q(191,200)
NAME="all-123-genuine-middle-material-jets-and-15006-normal-chords-of-the-affine-torus"
F="complete-121-phase-geometry-and-distributed-metric-continuation"
G="initial-affine-shape-and-local-material-update-on-the-true-121-phase-torus"
def boxes(v):return [[old.box(a) for a in row] for row in v]
def interval(q):return [str(Q(n,ONE)) for n in old.box(q)]
def arr(data):return [[old.ball_from_ints(*x) for x in row] for row in data]
def max0(x):return max(arb(0),x)
def add_spline(w,z,control):
    b=core.spline(control,z,15,9)
    return [[a+b[j].a[i] for j,a in enumerate(row)] for i,row in enumerate(w)]
def affine(w,z,control):
    local=[[Q(*float(v).as_integer_ratio()) for v in row] for row in control[:135]]
    M=[[old.A(Q(*float(v).as_integer_ratio())) for v in row] for row in control[135:]]
    y=[[v+sum(row[i]*M[i][a] for i in range(3)) for a,v in enumerate(row)] for row in w]
    return add_spline(y,z,local)

def compute_new(ids,raw,model,chart,rp):
    guide=surface.CenteredGuide(raw,None)
    rows=[];proof=[]
    for start in range(0,len(ids),12):
        inds=ids[start:start+12]
        par=rp[inds];z=par/ONE
        x,n=old.direction_norm(raw,z)
        held,_=guide.evaluate(z)
        estimates=np.rint(ONE*np.linalg.norm(held[:,0]-x,axis=1)).astype(np.int64)
        graph,local=core.signed_graph(raw,par,estimates)
        mat=core.jet_materials(par,chart,model)
        w=core.full_jets(graph)
        rows.extend((int(i),list(zip(*(a.a for a in ww))),zz) for i,ww,zz in zip(inds,w,mat,strict=True))
        proof.extend(local)
        print("NEWLY ENCLOSED RAW AND MATERIAL JETS",start,len(inds),len(local),flush=True)
    return rows,proof

def summary(w):
    sites=[];curvs=[]
    for i,rows in sorted(w.items()):
        n=core.cross(rows[1],rows[2]);d=core.dot(n,n).sqrt()
        if not d>0:raise ArithmeticError(("actual true tangent rank",i))
        n=[k/d for k in n]
        high,low=core.curvature(rows)
        curvs.append((i,interval(old.A(R)*arb(low))[0],interval(old.A(R)*arb(high))[1]))
        sites.append((i,rows[0],n))
    rates=[];unresolved=[];excluded=[];verified=0
    for i,p,n in sites:
        for j,q,_ in sites:
            if i==j:continue
            d=[b-a for a,b in zip(p,q)]
            dd=core.dot(d,d)
            if not dd>0:unresolved.append((i,j));continue
            ratio=2*old.A(R)*abs(core.dot(n,d))/dd
            lo,hi=interval(ratio)
            rates.append((Q(lo),Q(hi),i,j))
            if ratio>1:excluded.append((i,j))
            if ratio<1:verified+=1
    worstlo=max(rates,key=lambda a:a[0]);worsthi=max(rates,key=lambda a:a[1])
    return dict(ordered_unequal_pairs=len(sites)*(len(sites)-1),priced=len(rates),
        strictly_covered=verified,strictly_excluded=excluded,indistinguishable_positions=unresolved,
        upper_and_witness=[str(worsthi[1]),*worsthi[2:]],lower_and_witness=[str(worstlo[0]),*worstlo[2:]],
        highest_unresolved=[[str(a),str(b),i,j] for a,b,i,j in sorted(rates,key=lambda x:-x[1])[:40]],
        certified_focal_upper=str(max(Q(v[2]) for v in curvs)),focal_lower=str(max(Q(v[1]) for v in curvs)),
        verified_focal_materials=sum(Q(v[2])<1 for v in curvs),working_focal_exclusions=[v[0] for v in curvs if Q(v[1])>1],
        focal_by_material=curvs)

def main():
    ctx.prec=180
    prior=json.loads(exact.unique("directed-true-middle-material-jets-and-curvatures-at-four-successive-torus-worlds.json").read_text())
    p0=json.loads(exact.unique("interval-middle-phase-world-chords-and-all-normal-cones.json").read_text())
    diameter=json.loads(exact.unique("continuous-initial-diameters-from-the-adaptive-normal-directions.json").read_text())
    f=json.loads(exact.unique(F+".json").read_text());g=json.loads(exact.unique(G+".json").read_text())
    if prior["three_successors"]!=48222779415 or f["accepted_count"]!=3 or g["best"]["turn"]!=1:
        raise ArithmeticError("a physical stage differs from the selected affine world")
    rp=np.array(p0["all_raw_materials"],dtype=np.int64);known={s["source_material"]:s for s in prior["stages"][-1]["fields"]}
    ids=[i for i in range(len(rp)) if i not in known]
    if len(ids)!=108 or len(known)!=15:raise ArithmeticError("overlap or gap in source partition")
    # Reuse the original directed query instrument including its true-world transformations.
    sc=dict(old.__dict__,__file__=core.__file__)
    exec(getsource(old.genuine_raw_inputs),sc)
    model,_,data=sc["genuine_raw_inputs"]()
    raw=model.first.m.phase(Q(1,2))
    if raw.sign!=-1:raise ValueError("raw orientation")
    with np.load(exact.unique("supplemental-directed-curvature-materials-on-the-actual-torus.npz")) as z,np.load(exact.unique("post-interval-contact-torus-continuation.npz")) as e,np.load(exact.unique(F+".npz")) as ff,np.load(exact.unique(G+".npz")) as gg:
        pre=[z["reduced_controls"],z["complete_controls"],*e["extra_world_layers"]]
        ll=ff['extra_world_layers'];fc=transfer.sum_controls(ll,6)
        allc=transfer.sum_controls([*pre,*ll],6);ac=gg["physical_material_coefficients"]
    results={};material={}
    for i,k in known.items():
        z=[core.Jet(row) for row in arr(k['registered_material_twojet'])]
        w=add_spline(arr(k['physical_six']),z,fc)
        results[i]=affine(w,z,ac[6]);material[i]=z
    more,proof=compute_new(ids,raw,model,data,rp)
    for i,w,z in more:
        base=add_spline(w,z,allc)
        results[i]=affine(base,z,ac[6]);material[i]=z
    if len(proof)!=108*8 or sorted(results)!=list(range(123)):raise ArithmeticError("incomplete actual normal coordinate certifications")
    report=summary(results)
    # Transfer the strict E3 diameter lower estimate conservatively through the later genuine shape changes.
    de=Q(diameter[-1]["actual_initial_diameter_lower"])
    dl=exact.control_diameter(transfer.sum_controls(ll,0))
    M=sum(exact.exact(x)**2 for x in ac[0,135:].flat)
    df=exact.control_diameter([[exact.exact(x) for x in row] for row in ac[0,:135]])
    d0=(1-exact.sqrt_enclosure(M)[1])*(de-dl)-df
    output=dict(physical_parent=48229319216,phase="1/2",older_verified_jets=15,new_verified_jets=108,
      new_normal_coordinate_inclusions=len(proof),new_normal_coordinate_proofs=proof,unit=ONE,
      actual_initial_diameter_lower=str(d0),required_radius_lower=str(d0/10),ordered_pair_summary=report,
      sources=[dict(label=i,raw=rp[i].tolist(),physical_six=boxes(results[i]),registered_material_twojet=boxes([r.a for r in material[i]])) for i in sorted(results)])
    Path(NAME+".json").write_text(json.dumps(output,separators=(",",":")))
    print("RESULT "+json.dumps(dict(radius_lower=float(d0/10),certified_jets=123,
          **{k:v for k,v in report.items() if k not in ('focal_by_material','highest_unresolved')})),flush=True)

if __name__=="__main__":
    main()
