"""Continue the already certified 123 surface jets and four registered endpoint positions."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
import r940_propagate_the_genuine_middle_torus_jet_bank_through_the_inverse_marker_shears_and_every_new_world_layer as old
import r940_solve_the_actual_torus_at_every_gaussian_world_center_and_time_knot_in_all_three_vector_components_under_both_real_rolling_systems as field

OUT="directed-physical-jets-and-mark-chords-after-both-returned-gaussian-world-updates"
def one(folder,suffix):
    v=[f for f in Path(folder).glob("*"+suffix) if "-proposal-" not in f.name]
    if len(v)!=1:raise ValueError((folder,suffix,v))
    return v[0]
def qinterval(x):return [Q(v) for v in old.bank.interval(x)]
def point(p):return [old.Jet.lift(old.A(Q(a)).union(old.A(Q(b)))) for a,b in p]
def norm(w):return old.nonnegative_root(sum(x*x for x in w))
def dot(x,y):return sum(a*b for a,b in zip(x,y,strict=True))
def constants(c,v,h):
    return [[old.B(x) for x in row] for row in c],[[old.B(x) for x in row] for row in v],old.B(h)**2

def normalized_gaussian(w,data,check=False):
    C,V,h2=data;X=[p.a[0] for p in w];y=[(dot(X,c)-dot(c,c)/2)/h2 for c in C]
    shift=y[max(range(len(y)),key=lambda i:float(y[i].mid()))].mid()
    un=[(a-shift).exp() for a in y];z=sum(un)
    if not z>0:raise ArithmeticError("normalized world weights lost their positive partition")
    b=[a/z for a in un]
    avg=[dot(b,a) for a in zip(*C,strict=True)];v=[dot(b,a) for a in zip(*V,strict=True)]
    y=[[(c[i]-avg[i])/h2 for i in range(3)] for c in C];df=[[d[i]-v[i] for i in range(3)] for d in V]
    W=list(zip(*(p.a for p in w),strict=True));new=[[X[i]+v[i] for i in range(3)]]
    dy=[]
    for s in W[1:]:
        dy.append([dot(q,s) for q in y])
        new.append([s[i]+sum(a*d[i]*f for a,d,f in zip(b,df,dy[-1],strict=True)) for i in range(3)])
    for k,(s,t) in enumerate(((0,0),(0,1),(1,1)),3):
        for i in range(3):
            new[k][i]+=sum(a*d[i]*u*v for a,d,u,v in zip(b,df,dy[s],dy[t],strict=True))
    ans=[old.Jet(row) for row in zip(*new,strict=True)]
    if check:
        def expj(a):e=a.a[0].exp();return a.unary(e,e,e)
        raw=[expj((sum(w[i]*c[i] for i in range(3))-dot(c,c)/2)/h2-shift) for c in C]
        part=sum(raw);direct=[w[i]+sum(q*c[i] for q,c in zip(raw,V,strict=True))/part for i in range(3)]
        if any(not (a-b).contains(0) for A,B in zip(ans,direct,strict=True) for a,b in zip(A.a,B.a,strict=True)):
            raise ArithmeticError("independent normalized exponential jet formula is disjoint")
    return ans

def main():
    ctx.prec=230
    raw=[v for v in Path("directed-parent").glob("*.json") if not v.name.endswith("true-four-endpoint-positions.json")]
    if len(raw)!=1:raise ArithmeticError("directed midpoint artifact is ambiguous")
    parent=json.loads(raw[0].read_text());ep=json.loads(next(Path("true-endpoint").glob("directed-endpoint-positions*")).read_text())
    if not parent["complete"] or len(parent["fields"])!=123 or not ep["both_proved"]:raise ValueError("wrong initial interval objects")
    rows=[[old.Jet(col) for col in zip(*old.bank.arr(e["world_jet_in_raw_coordinates"]),strict=True)] for e in parent["fields"]]
    with np.load(one("real-nonuniform",".npz")) as f:
        rec=json.loads(one("real-nonuniform",".json").read_text())
        for j in range(rec["accepted"]):
            prefix="stage_"+str(j)+"_";ks=f[prefix+"real_knot_times"];ids=np.flatnonzero(ks==.5)
            if len(ids)!=1:raise ValueError("midpoint is not a genuine physical knot")
            q,c,s,marked=old.stored_stage(f,prefix,int(ids[0]),True)
            rows=[old.physical_layer(w,q,c,s,marked) for w in rows]
    boxes=[[point(p) for p in ends] for ends in ep["endpoint_intervals"]]
    D=Q(ep["diameter_upper"]);low=Q(ep["endpoint_graph"]["D0_lower"]);end=Q(ep["endpoint_graph"]["terminal_diameter_lower"])
    m=Q(ep["material_lower"]);orient=ep["true_marked_chord_orientation"]
    history=[]
    for folder in ("real-first-vector","real-pair-vector"):
        res=json.loads(one(folder,".json").read_text())
        if not res["complete"] or res["accepted"]!=1:raise ArithmeticError("the two nonzero physical updates are required")
        with np.load(one(folder,".npz")) as f:
            ks=f["real_knot_times"];ids=np.flatnonzero(ks==.5);k=int(ids[0])
            if len(ids)!=1:raise ValueError("gaussian midpoint knot missing")
            C,V,h=f["world_centers"],f["complete_vectors"],float(f["gaussian_width"])
            dat=constants(C[k],V[k],h)
            rows=[normalized_gaussian(w,dat,j<2) for j,w in enumerate(rows)]
            d0=field.exact_diameter(V[0]);d1=field.exact_diameter(V[-1])
            D+=d0;low-=d0;end-=d1
            chords=[];motion=[]
            for i,kt in enumerate((0,-1)):
                dat=constants(C[kt],V[kt],h);original=boxes[i]
                boxes[i]=[normalized_gaussian(w,dat,True) for w in original]
                chords.append(qinterval(norm([a.a[0]-b.a[0] for a,b in zip(*boxes[i],strict=True)])))
                d=[[a.a[0]-b.a[0] for a,b in zip(y,x,strict=True)] for x,y in zip(original,boxes[i],strict=True)]
                motion.append(qinterval(norm([a-b for a,b in zip(*d,strict=True)]))[1])
            bound=(chords[0][0]-chords[1][1])/2 if orient=="initial longer" else (chords[1][0]-chords[0][1])/2
            m=max(bound,m-(min(motion[0],d0)+min(motion[1],d1))/2)
            history.append(dict(initial_chord=list(map(str,chords[0])),terminal_chord=list(map(str,chords[1])),
                material_lower=str(m),D0_upper=str(D),D0_lower=str(low),image_lower=str((end-D)/2),
                real_displacement_chord_upper=list(map(str,motion))))
    if not 0<low<=D or m<3*D/10 or end<=D:raise ArithmeticError("failed directed endpoint consistency")
    res=old.prices(rows,low/10,D/10)
    serial=[dict(id=e["label"],world_jet_in_raw_coordinates=old.bank.boxes(list(zip(*(v.a for v in w),strict=True))))
            for e,w in zip(parent["fields"],rows,strict=True)]
    info=dict(complete=True,phase="1/2",parent=48274574302,physical_update_runs=[48274102493,48279781125,48281844062],
        actual_closed_surface_points=len(rows),midpoint=res,history=history,material_lower=str(m),D0_upper=str(D),D0_lower=str(low),
        image_lower=str((end-D)/2),threshold_margin=str(m-3*D/10),directed_endpoint_boxes=[[[old.bank.interval(x.a[0]) for x in point] for point in phase] for phase in boxes],
        fields=serial)
    Path(OUT+".json").write_text(json.dumps(info,separators=(",",":")))
    print("TRUE SIXTEENTH TORUS REGISTRATION AND INITIAL DIAMETER",list(map(float,(low,D,m,m-3*D/10,(end-D)/2))),flush=True)
    print("TRUE HALF-TIME FOCAL AND BOTH ROLLING SYSTEMS",json.dumps(res,separators=(",",":")),flush=True)
if __name__=="__main__":main()
