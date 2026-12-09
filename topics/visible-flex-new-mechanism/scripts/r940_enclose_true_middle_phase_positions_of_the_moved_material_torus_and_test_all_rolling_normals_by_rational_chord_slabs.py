"""Directed positions on centered signed-distance rays, using certified nearby normal-foot witnesses."""
from fractions import Fraction as Q
from math import ceil, floor
from pathlib import Path
import json
import subprocess

import numpy as np
from flint import arb, ctx

QUANT = 2**40
PHASE = Q(1,2)
OFFSET = Q(17,625)
STEP = Q(1,512)


def A(x):
    val = Q(x)
    return arb(val.numerator)/val.denominator


def dyadic(x):
    return int(round(float(x)*QUANT))


def ball_from_ints(lo,hi):
    if lo>hi:
        raise ArithmeticError("unordered integer interval")
    return (arb(lo+hi,hi-lo)/(2*QUANT))


def box(x):
    # Float endpoints provide candidates only. The final integer comparisons are exact.
    lo=floor(float(x.lower())*QUANT);hi=ceil(float(x.upper())*QUANT)
    while not arb(lo)/QUANT<=x:lo-=1
    while not arb(hi)/QUANT>=x:hi+=1
    return lo,hi


def query(mode,rows,columns):
    text=str(len(rows))+"\n"+"\n".join(" ".join(map(str,row)) for row in rows)+"\n"
    run=subprocess.run(["./signed-middle-at-points",mode],input=text,text=True,capture_output=True,check=True)
    values=list(map(int,run.stdout.split()))
    if len(values)!=len(rows)*columns*2:raise ValueError((mode,len(values)))
    return [[ball_from_ints(*values[j:j+2]) for j in range(i,i+2*columns,2)]
            for i in range(0,len(values),2*columns)]


def norm(v):
    return sum(a*a for a in v).sqrt()


def direction_norm(raw,p):
    w=raw(p)
    c=np.cross(w[:,1],w[:,2])
    return w[:,0],c*raw.sign/np.linalg.norm(c,axis=1)[:,None]


def foot_proposal(raw,p,targets):
    # These Newton iterations select dyadic sample points. Their errors are bounded later.
    p=p.copy()
    for _ in range(12):
        w=raw(p)
        e=w[:,0]-targets
        T=w[:,1:3]
        H=T@np.swapaxes(T,1,2)
        second=np.einsum('nac,nc->na',w[:,3:6],e)
        H[:,0,0]+=second[:,0];H[:,0,1]+=second[:,1]
        H[:,1,0]+=second[:,1];H[:,1,1]+=second[:,2]
        step=np.linalg.solve(H,np.einsum('nac,nc->na',T,e)[...,None])[...,0]
        p=(p-step)%1
        if abs(step).max()<3e-15:break
    X,N=direction_norm(raw,p)
    dist=((targets-X)*N).sum(axis=1)
    params=np.rint(p*QUANT).astype(np.int64)%QUANT
    signed=np.rint(dist*QUANT).astype(np.int64)
    if abs(signed).max()>=.079*QUANT:raise ValueError("signed-foot witness lies outside the certified normal tube")
    return params,signed


def signed_intervals(raw, near, targets):
    numerical=np.array([[float(x.mid()) for x in v] for v in targets])
    q,s=foot_proposal(raw,near,numerical)
    evaluated=query("raw",q,6)
    out=[]
    for dst,row,si in zip(targets,evaluated,s):
        ss=arb(int(si))/QUANT
        e=sum(abs(d-u-ss*v) for d,u,v in zip(dst,row[:3],row[3:]))
        bound=box(e)[1]
        out.append(arb(int(si),bound)/QUANT)
    return out


def signed_ray_points(raw, raw_dyadics, lambda_guess):
    """Enclose the exact world position of the signed-level centered-difference graph."""
    if raw.sign!=-1:raise ValueError("unexpected raw orientation")
    p=np.asarray(raw_dyadics,dtype=np.int64)%QUANT
    numerical=p/QUANT
    X=[row[:3] for row in query("raw",p,6)]
    tested=[]
    for v in X:
        for i in range(3):
            for sign in (-1,1):
                y=v[:];y[i]+=sign*A(STEP);tested.append(y)
    d=signed_intervals(raw,np.repeat(numerical,6,axis=0),tested)
    units=[]
    for j in range(len(p)):
        v=[(d[6*j+2*i+1]-d[6*j+2*i])/(2*A(STEP)) for i in range(3)]
        length=norm(v)
        if not length>A(Q(9,10)):raise ArithmeticError("centered gradient did not certify a direction")
        units.append([x/length for x in v])
    lam=[arb(dyadic(x))/QUANT for x in lambda_guess]
    guessed=[[a+l*b for a,b in zip(v,n)] for v,n,l in zip(X,units,lam)]
    true_signed=signed_intervals(raw,numerical,guessed)
    true_ray=[]
    for x,v,l,s in zip(X,units,lam,true_signed):
        rad=box(abs(s-A(OFFSET))/A(Q(973,1000)))[1]
        root=l+arb(0,rad)/QUANT
        if not (root>0 and root<A(Q(3,100))):
            raise ArithmeticError("inherited signed-distance transversality neighborhood was left")
        true_ray.append([a+root*b for a,b in zip(x,v)])
    ints=[[i for a in row for i in box(a)] for row in true_ray]
    return query("outside",ints,3)


def exact(x):
    return Q(*float(x).as_integer_ratio())


def bounded_power(x):
    low,high=box(x)
    if high<=0:return arb(0)
    if low>=0:return x**5
    return ball_from_ints(0,high)**5


def cardinal_weights(x,n):
    from math import comb
    mid=floor(float(x.mid())*n)
    t=n*x
    if not (t>mid-1 and t<mid+2):
        raise ArithmeticError("wide chart interval")
    out=[]
    for j in range(mid-3,mid+5):
        v=t-j+3
        if v<0 or v>6:continue
        w=sum((-1)**k*comb(6,k)*bounded_power(v-k) for k in range(7))/120
        out.append((j%n,w))
    if not sum(w for j,w in out).contains(arb(1)):
        raise ArithmeticError("periodic spline partition did not enclose one")
    return out


def interval_value(C,z,n,m):
    weights=[(i*m+j,a*b) for i,a in cardinal_weights(z[0],n) for j,b in cardinal_weights(z[1],m)]
    return [sum(a*A(C[k][col]) for k,a in weights) for col in range(len(C[0]))]


def actual_materials(params, original, model):
    import r940_certify_both_registered_endpoint_displacements_of_the_complete_material_spline_torus_by_exact_cardinal_weights_and_control_diameters as motion
    first=model.first
    # The two inverse shear factors cancel identically at this inherited amplitude.
    if float(first.prior["shear_amplitude"])!=1 or np.any(first.prior["translation"]):
        raise ValueError("the physical registration is different")
    data=original["coefficients"][12]
    from r940_enclose_the_two_actual_released_material_markers_in_their_straight_guides_and_every_following_torus_world_map import old as chart
    n,m=chart.atlas.NX,chart.atlas.NY
    denom=int(chart.Q)
    actual=np.asarray(first.m.co[12]).reshape(-1,2)
    c=[tuple(Q(int(x),denom) for x in row) for row in data.reshape(-1,2)]
    if c!=[tuple(map(exact,row)) for row in actual]:
        raise ArithmeticError("inexact numerical chart coefficients")
    org=[exact(x) for x in original["origins"][12]]
    if org!=list(map(exact,first.m.origins[12])):
        raise ValueError("charted origins differ")
    M=first.mat
    coef=first.current["material_controls"][4]
    pins=[[exact(x) for x in row] for row in M.pins]
    def trig(p,k,angle):
        w=2*arb.pi()*sum(a*int(b) for a,b in zip(p,k))
        if angle==0.:return w.sin()
        if angle==np.pi/2:return w.cos()
        raise ValueError("unexpected Fourier registration phase")
    pp=[[A(v) for v in pin] for pin in pins]
    axis=list(map(int,M.dir))
    base=[trig(pin,axis,M.phase) for pin in pp]
    gap=base[1]-base[0]
    if not abs(gap)>A(Q(1,10000)):raise ArithmeticError("cardinal sine gap")
    modes=[]
    for k,angle,row in zip(M.wave,M.offset,coef):
        k=tuple(map(int,k));wn=2*arb.pi()*arb(sum(a*a for a in k)).sqrt()
        a,b=(trig(pin,k,angle)/wn for pin in pp);d=b-a
        modes.append((k,angle,wn,a,d,1+abs(d)*2*arb.pi()/abs(gap),[A(exact(v)) for v in row]))
    three=[(*a,Q(0)) for a in c]
    points=[]
    for row in params:
        raw=[Q(int(x),QUANT) for x in row]
        # Rational raw labels and integer controls permit an exact first chart.
        shift=motion.value(three,[raw],n,m)[0]
        y=[A(x+a-o) for x,a,o in zip(raw,shift,org)]
        h=(trig(y,axis,M.phase)-base[0])/gap
        z=y[:]
        for k,angle,wn,a,d,B,coeff in modes:
            v=(trig(y,k,angle)/wn-a-h*d)/B
            z=[u+v*cj for u,cj in zip(z,coeff)]
        points.append(z)
    return points


def genuine_raw_inputs():
    import os,tarfile,hashlib
    import r940_enclose_a_true_middle_phase_focal_witness_on_the_third_torus_with_all_three_area_factors_and_every_ambient_stage as mid
    from r940_use_six_signed_distance_values_to_register_every_material_of_a_reached_parallel_torus_by_one_global_C2_chart import Model
    os.environ.update(TRUE_PART="0")
    # All four rigorous middle-scale rows were already certified for the unchanged reference field.
    witness=json.loads(mid.single("middle-phase-third-torus-certified-focal-witness.json").read_text())
    if witness["phase"]!="1/2" or not witness["strict_physical_exclusion"]:
        raise ValueError("the middle-phase geometry certificate is missing")
    scales=witness["two_interval_area_normalizations"]
    width=json.loads(mid.single("entire-initial-diameter-and-intrinsic-cover-of-the-current-torus.json").read_text())
    with tarfile.open(mid.single("actual-initial-focal-oracle-and-verified-world-inputs.tgz")) as packed:
        manifest=json.load(packed.extractfile("initial-focal-input-manifest.json"))
        for name,record in manifest.items():
            if Path(name).name!=name:raise ValueError(name)
            data=packed.extractfile(name).read()
            if len(data)!=record["bytes"] or hashlib.sha256(data).hexdigest()!=record["sha256"]:
                raise ValueError(name)
            Path(name).write_bytes(data)
    core=mid.checked(Path("initial-diameter-net.cpp").read_text(),"int main(){\n    phase=0;read_parameters();nets();",
                     "int previous_diameter_entry(){\n    phase=0;read_parameters();nets();")
    program=core+"\n"+Path(__file__).with_suffix(".cpp").read_text()
    Path("signed-middle-at-points.cpp").write_text(program)
    subprocess.run(["g++","-std=c++17","-O3","-fno-fast-math","-ffp-contract=off","signed-middle-at-points.cpp","-o","signed-middle-at-points"],check=True)
    sources=list(Path(".").rglob("actual-centered-torus-physical-source-selection.json"))
    if len(sources)>1:
        identities=[json.loads(path.read_text()) for path in sources]
        signatures=[(a["attempted_root_run"],a["attempted_head"],a["use_returned_result"],a["selected_third_artifact_id"],a["named_root_artifact_ids"]) for a in identities]
        if any(s!=signatures[0] for s in signatures[1:]):raise ValueError("contradictory provenance")
        for i,path in enumerate(sources[1:]):
            path.rename(path.with_name("duplicate-verified-zero-jet-input-"+str(i)+".json"))
    mid.middle_fields()
    Path("all-terminal-scale-factors.txt").write_text("\n".join(scales)+"\n")
    return Model(),Q(width["net_diameter"][0]),mid.base.read("positive-marked-material-lifts-and-the-complete-unfiltered-area-on-the-parallel-torus.npz")


def principal_steps(w,Jz):
    from scipy.linalg import eigh
    ts=w[1:3]
    n=np.cross(ts[0],ts[1]);n=n/np.linalg.norm(n)
    second=np.array(((n@w[3],n@w[4]),(n@w[4],n@w[5])))
    first=ts@ts.T
    curv,v=eigh(Jz@second@Jz.T,Jz@first@Jz.T)
    order=np.argsort(-abs(curv))
    return curv[order],v[:,order]


def main():
    import r940_test_every_possible_unit_normal_against_enclosed_world_chords_at_an_actual_material_point_of_a_closed_surface as poly
    import r940_certify_both_registered_endpoint_displacements_of_the_complete_material_spline_torus_by_exact_cardinal_weights_and_control_diameters as motion
    from r940_use_six_signed_distance_values_to_register_every_material_of_a_reached_parallel_torus_by_one_global_C2_chart import CenteredGuide
    ctx.prec=200
    proof=json.loads(motion.unique("supplemental-directed-curvature-materials-on-the-actual-torus.json").read_text())
    if not proof["complete"] or proof["parent_complete_run"]!=48216376570:raise ValueError("incomplete torus source")
    saved=np.load(motion.unique("supplemental-directed-curvature-materials-on-the-actual-torus.npz"))
    model,initial_d,chart=genuine_raw_inputs()
    raw=model.first.m.phase(PHASE);guide=CenteredGuide(raw,None)
    labels=proof["known_middle_station"]["centered_raw"]
    w0=proof["known_middle_station"]["material"]
    ids=[int(np.argmin(((saved["material"]-z)**2).sum(axis=1))) for z in w0]
    if abs(saved["material"][ids]-np.asarray(w0)).max()>1e-13:raise ValueError("material input")
    world=saved["registered_six"][48,ids]
    reduced=saved["reduced_controls"];complete=saved["complete_controls"]
    from r940_use_six_signed_distance_values_to_register_every_material_of_a_reached_parallel_torus_by_one_global_C2_chart import real
    weights=list(real.time_weights(PHASE,len(reduced)))
    tab={int(i):Q(w) for i,w in weights if w!=0}
    if tab!={6:Q(1)}:raise ArithmeticError(("noncardinal temporal basis at the middle knot",tab))
    C=[[exact(x)+exact(y) for x,y in zip(a,b)] for a,b in zip(reduced[6],complete[6])]
    init=[[exact(x)+exact(y) for x,y in zip(a,b)] for a,b in zip(reduced[0],complete[0])]
    initial_d-=motion.control_diameter(init)
    required=initial_d/10
    candidates=[];groups=[];selector=[];charges=[]
    for foot,(p,w) in enumerate(zip(labels,world)):
        p=np.rint(np.asarray(p)*QUANT).astype(np.int64)%QUANT
        delta=1<<20
        probes=np.array([p+[delta,0],p-[delta,0],p+[0,delta],p-[0,delta]])%QUANT
        mats=np.array([[float(v.mid()) for v in z] for z in actual_materials(probes,chart,model)])
        diff=mats[[0,2]]-mats[[1,3]]
        diff=(diff+.5)%1-.5
        Jz=diff*(QUANT/(2*delta))
        curv,dirs=principal_steps(w,Jz)
        charges.append((1/abs(curv[0]),foot,p,dirs))
    for expected,foot,p,dirs in sorted(charges,key=lambda record:record[0])[:3]:
        start=len(candidates);candidates.append(p)
        for d in (.001,.007,.021,.041,.075):
            for u in (0.,np.pi/2,np.pi/4,-np.pi/4):
                step=d*(np.cos(u)*dirs[:,0]+np.sin(u)*dirs[:,1])
                for s in (-1,1):
                    candidates.append((p+np.rint(QUANT*s*step).astype(np.int64))%QUANT)
        groups.append([start,len(candidates)]);selector.append((foot,expected))
    params=np.array(candidates,dtype=np.int64)
    p=params/QUANT
    w0,n0=direction_norm(raw,p)
    w1,_=guide.evaluate(p)
    original=signed_ray_points(raw,params,np.linalg.norm(w1[:,0]-w0,axis=1))
    z=actual_materials(params,chart,model)
    boxes=[]
    for j,(w,mat) in enumerate(zip(original,z)):
        disp=interval_value(C,mat,15,9)
        boxes.append([box(a+b) for a,b in zip(w,disp)])
    center_errors=[]
    for (start,_),(foot,_) in zip(groups,selector):
        xyz=np.array([(a+b)/(2*QUANT) for a,b in boxes[start]])
        difference=float(np.linalg.norm(xyz-world[foot,0]))
        center_errors.append(difference)
        if difference>2e-7:
            raise ArithmeticError(("mismatched material-point geometry",foot,difference,xyz,world[foot,0]))
    output=dict(maximum_center_cross_check=max(center_errors),phase="1/2",source=48216376570,required_radius_lower=str(required),initial_diameter_lower=str(initial_d),
                quantization=QUANT,all_raw_materials=params.tolist(),material_boxes=[[box(x) for x in mat] for mat in z],
                all_world_boxes=boxes,centers=selector,groups=groups,diameter_lower_before_registered_splines=str(initial_d+motion.control_diameter(init)))
    answers=[]
    for start,end in groups:
        rows=boxes[start:end]
        results=[]
        for r in sorted(set((required,Q(191,200),Q(19,20)))):
            out=poly.price(rows,QUANT,r)
            results.append(dict(radius=str(r),**out))
        answers.append(results)
    output["all_normal_polytope_tests"]=answers
    Path("interval-middle-phase-world-chords-and-all-normal-cones.json").write_text(json.dumps(output,indent=2))
    print("RESULT "+json.dumps(dict(required=str(required),center_radius_estimates=selector,
                         strict=[[(r["radius"],r["strict_exclusion"]) for r in a] for a in answers])),flush=True)


if __name__=="__main__":
    main()
