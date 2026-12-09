"""Extend feasible common-arclength profiles across the actual shoulder cap and evaluate the whole disk."""
import json,time
from pathlib import Path
import numpy as np
import r940_extend_the_two_physical_equal_length_axis_profiles_over_the_entire_current_shoulder_cap_and_reprice_its_free_radial_metric as old
import r940_test_common_length_curvature_limited_shoulder_meridians_by_exact_unit_tangent_arcs_and_positive_duration_programs as arcs

OUT="common-length-timed-unit-arcs-and-the-genuine-complete-shoulder-cap"
cap,roof=old.cap,old.roof


def angle_rebuild(sample,curve,drop,width):
    s,theta,W=sample.s,sample.angle,sample.W
    sub=sample.sub;L=sub.total
    residual=old.centered_delta(sub,curve,np.zeros(2),s,sample.nu,W)
    dW=old.span(residual,theta,1.)
    coords=[]
    for i,k in ((0,0),(sample.nu//4,2)):
        coords.append(np.take(W[:,i][:,[0,1,3]],(k,1),axis=2))
    unsmoothed=old.span(coords,theta,1.)[:,:,[0,1,3]]-W[:,:,[0,1,3]]
    v,v1,v2=roof.phase(s,.08,width)
    p,p1,p2=unsmoothed[:,:,0],unsmoothed[:,:,1],unsmoothed[:,:,2]
    changes=np.stack((v[:,None,None]*p,v[:,None,None]*p1+v1[:,None,None]*p,
           v[:,None,None]*p2+2*v1[:,None,None]*p1+v2[:,None,None]*p),axis=1)
    return dW+drop*old.previous.six(changes)


def native(q):
    if isinstance(q,np.ndarray):return q.tolist()
    if isinstance(q,np.generic):return q.item()
    raise TypeError(type(q))


def main():
    t0=time.perf_counter()
    sub=old.Parent();front=sub.d.original(np.array([0.]),np.array([0,512]))[0][0]
    db=[np.take(front[i,[0,1,3]],(c,1),axis=1) for i,c in ((0,0),(1,2))]
    radius=sub.ri*sub.flat;spo,wpo=arcs.programs()
    sa=[arcs.Axis(db[0],x,rpole=radius) for x in spo]
    wa=[arcs.Axis(db[1],x,rpole=radius) for x in wpo]
    P=sub.front[1][...,11:14];N=sub.front[1][...,8:11]
    qnorm=np.linalg.norm(P,axis=-1);qdot=np.sum(P*N,axis=-1)
    # Four ambient mirrors give the antipodal copy. Interiors of the two tangent balls belong to a closed continuation.
    conditional_D=((.2*qdot+np.sqrt(.04*qdot*qdot+.6*qnorm*qnorm))/.3)
    material_foot=np.unravel_index(np.argmax(conditional_D),conditional_D.shape)
    hard_lower=dict(working_1p01=float(2.02+2*np.linalg.norm(P+1.01*N,axis=-1).max()),
        working_1p03=float(2.06+2*np.linalg.norm(P+1.03*N,axis=-1).max()),
        self_consistent_D=float(conditional_D.max()),ring_index=int(material_foot[0]),angle_index=int(material_foot[1]))
    print("ACTUAL HARD RIM/CLAMPED AXIS AND CENTRAL INSIDE BALL DIAMETER",db,hard_lower,flush=True)
    ans=[];failed=0
    for i,a in enumerate(sa):
        for j,b in enumerate(wa):
            r=arcs.joint(a,b)
            if r is None:failed+=1;continue
            flag=[a.evaluate([0.,r["length"]-radius,r["length"]],r["durations"][0]),
                  b.evaluate([0.,r["length"]-radius,r["length"]],r["durations"][1])]
            end=np.max([np.max(abs(z[-1,0]-[0.,r["height"]])) for z in flag])
            if end>1e-7:raise ArithmeticError(("unit arc end replay",end))
            ans.append((float(r["linear_inscribed_radius"]),i,j,r))
    s=np.unique(np.r_[sub.d.nodes[:-1],np.linspace(0,sub.D,42),sub.total-sub.ri/2])
    sample=old.Sample(sub,s,128)
    o,_=sample.exact(sample.W,float(sub.physical(np.array([sub.total]),16)[0][0,0,0,1]))
    ans.sort(key=lambda row:row[0],reverse=True)
    rec=dict(complete=False,hard_shoulder=48285914252,frozen_world_parent=48293064464,
             original=o,entry_two_planar_jets=db,conditional_inside_ball_D=hard_lower,program_count=len(sa)*len(wa),number_infeasible=failed,
             programs_with_exact_pose=len(ans),programs_above_radius=sum(a[0]>1.01 for a in ans),accepted=0)
    ranks=[];tests=[]
    def save():Path(OUT+".json").write_text(json.dumps(rec,default=native,separators=(",",":"),allow_nan=False))
    if not ans:
        rec.update(complete=True,wall_seconds=time.perf_counter()-t0);save()
        print("NO FEASIBLE TIMINGS ON THE ENTIRE TESTED PROGRAM LIST",json.dumps(rec,default=native),flush=True);return
    best=ans[0];rec["maximum_radius_in_programs"]=best[0]
    chosen=[]
    for z in ans:
        if any(abs(z[0]-y[0])<.025 and abs(z[3]["length"]-y[3]["length"])<.16 and abs(z[3]["height"]-y[3]["height"])<.13 for y in chosen):continue
        chosen.append(z)
        if len(chosen)>=12:break
    for iz,(rad,i,j,r) in enumerate(chosen):
        rec.setdefault("axial_roots",[]).append(dict(axis_program_indices=[i,j],strong_program=spo[i],weak_program=wpo[j],**r))
        curve=arcs.EqualCurves([sa[i],wa[j]],r,radius)
        for drop,width in ((0.,1.1),(.5,1.25),(1.,1.25),(1.,1.85),(.75,2.4)):
            dw=angle_rebuild(sample,curve,drop,width)
            for a in (.03125,.0625,.125,.25,.5,.75,1.):
                w=sample.W+a*dw;props=sample.fast(w)
                if props is None:continue
                k=5*max(0.,props["focal"]-.994)+4*max(0.,props["diameter"]-10.075)+.6*props["original_comparison"]+.3*props["ring_normal_half_log"]
                ranks.append((k,iz,drop,width,a,props))
    print("EXACT COMMON AXIAL ENDPOINTS AND ACHIEVED TURN RADIUS",len(ans),best[:3],best[3],flush=True)
    ranks.sort(key=lambda z:z[0])
    selected=ranks[:8]
    for a in (.125,.25,.5,.75,1.):
        rows=[r for r in ranks if r[4]==a]
        if rows and rows[0] not in selected:selected.append(rows[0])
    best_score=old.score(o);best_move=None
    for _,iz,drop,width,a,props in selected:
        rad,i,j,r=chosen[iz];curve=arcs.EqualCurves([sa[i],wa[j]],r,radius)
        dw=angle_rebuild(sample,curve,drop,width)
        prior=float(sub.physical(np.array([sub.total]),16)[0][0,0,0,1])
        actual,_=sample.exact(sample.W+a*dw,prior+a*(r["height"]-prior))
        flag=dict(program=iz,restoration=drop,transition=width,alpha=a,full_actual=actual)
        tests.append(flag)
        if actual["diameter"]<=10.1 and old.score(actual)<best_score-2e-5:
            best_move=flag;best_score=old.score(actual)
    rec["shortlist"]=tests;rec["selected"]=best_move
    if best_move:rec["accepted"]=1
    rec.update(complete=True,wall_seconds=time.perf_counter()-t0);save()
    print("COMPLETE ARC CLOCK WORLD RETURN",json.dumps({k:v for k,v in rec.items() if k not in ("shortlist","axial_roots")},default=native),flush=True)
    if selected:print("BEST WHOLE ARC CLOCK TRIALS",tests[:4],flush=True)


if __name__=="__main__":
    main()
