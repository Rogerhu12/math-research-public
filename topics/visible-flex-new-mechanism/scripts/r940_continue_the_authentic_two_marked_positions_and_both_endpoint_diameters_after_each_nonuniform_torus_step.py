"""Continue two true marked positions and the three diameter bounds after nonuniform physical updates."""
from pathlib import Path
from fractions import Fraction as Q
import json
import numpy as np
import r940_propagate_the_genuine_middle_torus_jet_bank_through_the_inverse_marker_shears_and_every_new_world_layer as prior
OUT="directed-endpoint-positions-and-rolling-radius-after-the-nonuniform-world-torus-steps"

def read():
    f=list(Path("directed-parent").glob("*-true-four-endpoint-positions.json"))
    if len(f)!=1:raise ValueError(("missing genuine endpoints",f))
    old=json.loads(f[0].read_text())
    g=list(Path("directed-parent").glob("*.json"))
    full=[v for v in g if v!=f[0]]
    if len(full)!=1:raise ValueError(("missing directed graph",full))
    graph=json.loads(full[0].read_text())["endpoint_graph"]
    return old,graph

def enclose(old,graph,body,report):
    if not old["both_proved"]:raise ValueError("ancestor endpoint certificate is incomplete")
    layers=[]
    for knot in (0,-1):
        layers.append([prior.stored_stage(body,"stage_"+str(i)+"_",knot,True) for i in range(report["accepted"])])
    now=prior.packing.propagate(*layers,Q(graph["D0_upper"]),Q(graph["D0_lower"]),Q(graph["terminal_diameter_lower"]))
    def norm(x):return prior.nonnegative_root(sum(v*v for v in x))
    def interval(x):return [Q(v) for v in prior.bank.interval(x)]
    def vector(p):return [prior.Jet.lift(prior.A(Q(a)).union(prior.A(Q(b)))) for a,b in p]
    marks=[];details=[];chords=[];loss=[]
    for phase,seq in enumerate(layers):
        points=[vector(v) for v in old["endpoint_intervals"][phase]]
        per=[];ells=[];errs=[]
        for q,c,s,raw in seq:
            dv=[prior.physical_layer(pt,q,c,-1.,raw) for pt in points]
            inc=interval(norm([a.a[0]-b.a[0] for a,b in zip(*dv,strict=True)]))[1]
            points=[[x*(1+prior.B(s))+e for x,e in zip(pt,d,strict=True)] for pt,d in zip(points,dv,strict=True)]
            chord=interval(norm([x.a[0]-y.a[0] for x,y in zip(*points,strict=True)]))
            ells.append(chord);errs.append(inc)
            per.append(dict(chord=list(map(str,chord)),bump_difference_upper=str(inc),scale=str(prior.rat(s))))
        details.append(per);loss.append(errs);chords.append(ells)
        marks.append([[[str(a) for a in interval(x.a[0])] for x in pt] for pt in points])
    m=Q(old["material_lower"]);D=Q(graph["D0_upper"])
    orient=old["true_marked_chord_orientation"];rows=[]
    for i,row in enumerate(now["layers"]):
        s0=prior.rat(layers[0][i][2]);s1=prior.rat(layers[1][i][2])
        e0,e1=chords[0][i],chords[1][i]
        if s1<0:raise ValueError("the actual endpoint-constrained family requires nonnegative terminal dilation")
        loss1=s1*max(Q(0),D-2*m) if orient=="initial longer" else Q(0)
        m-=(abs(s0)*D+loss1+loss[0][i]+loss[1][i])/2
        direct=(e0[0]-e1[1])/2 if orient=="initial longer" else (e1[0]-e0[1])/2
        m=max(m,direct);D=Q(row["initial_upper"])
        rows.append(dict(layer=i+1,D0_upper=str(D),material_lower=str(m),margin=str(m-3*D/10)))
    out=dict(complete=True,endpoint_intervals=marks,true_marked_chord_orientation=orient,
       endpoint_sequences=details,steps=rows,endpoint_graph=now,material_lower=str(m),
       material_margin=str(m-3*D/10),image_lower=now["image_motion_lower"],diameter_upper=str(D),
       reported=report["accepted"],both_proved=bool(m>=3*D/10 and Q(now["image_motion_lower"])>0),
       display=[float(x) for x in (m,D,m-3*D/10,Q(now["image_motion_lower"]))])
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":")))
    return out
