"""Fill the admissible mixed-cell gaps of the selected long cap while preserving its true diameter."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from r940_change_the_true_initial_cap_in_the_seven_forbidden_world_corridors_and_measure_the_new_metric_costs import archive,price
from r940_extract_the_entire_finite_nonradial_wells_surface_and_price_its_actual_marked_orbit_paths import PhysicalSkin
from r940_complete_the_nonradial_twisted_shoulder_by_admissible_hull_layers_and_refine_the_same_free_centers_through_nine_material_phases import spatial_candidates,compress
from r940_measure_the_complete_zero_set_variance_of_the_wells_envelope_of_actual_nonreal_donor_tangent_balls import dual_envelope,far_diam

def secure(q,trees,R,gap):
    if not len(q):return q
    ok=np.ones(len(q),dtype=bool)
    for tr in trees:ok&=tr.query(q)[0]>=2*R+gap
    return q[ok]

def push_away(q,bt,R,gap):
    y=q.copy();margin=2*R+gap
    for _ in range(12):
        dist,ids=bt.query(y)
        active=dist<margin-1e-7
        if not active.any():break
        d=y[active]-bt.data[ids[active]];y[active]=bt.data[ids[active]]+d*((margin+1e-5)/np.maximum(1e-10,dist[active]))[:,None]
    return y

def in_hull(q,hull,cap=2e-7):
    if not len(q):return q
    eq=hull.equations
    return np.vstack([v[np.max(v@eq[:,:3].T+eq[:,3],axis=1)<=cap] for v in np.array_split(q,len(q)//192+1)])

def fresh(q,p,space):
    q=compress(q,space)
    return q[cKDTree(p).query(q)[0]>.36*space]

def main(c,out):
    start=time.perf_counter();old=archive("input-ridge.zip",c["ridge"])("selected-corridor-altering-physical-cap.npz")
    coarse=old["centers"];X=old["hardX"];N=old["hardN"];R=float(old["R"]);extra=old["extra"];fill=old["fill"]
    base=archive("input-native-finite.zip",c["base"])("true-phase-0-refined-finite-mixed-complex.npz")
    Xfull=base["hardX"];Nfull=base["hardN"]
    original_probes=old["allp"];angle=256
    Btrees=[cKDTree(Xfull+R*Nfull)]
    rd=archive("input-shoulder.zip",c["shoulder"])
    for i in range(1,9):
        w=rd(f"all-real-nonradial-shoulder-{i:02d}.npz")["W"][1:3,::4]
        normal=np.cross(w[:,:,1],w[:,:,2]);normal/=np.linalg.norm(normal,axis=2)[:,:,None]
        Btrees.append(cKDTree((w[:,:,0]+R*normal).reshape(-1,3)))
    allb=cKDTree(np.concatenate([t.data for t in Btrees]))
    hh=ConvexHull(coarse);cand=spatial_candidates(coarse,.145)
    # This new shell is the hull of the enlarged long-cap centers, not the former short-cap hull.
    pool=secure(np.concatenate([cand["face"],cand["inner"],cand["tails"],cand["cart"]]),Btrees,R,.024)
    freed=push_away(np.vstack([cand["face"],cand["inner"]]),allb,R,.020)
    protected=in_hull(secure(freed,Btrees,R,.017),hh)
    initial=[("outer-faces",fresh(secure(cand["face"],Btrees,R,.030),coarse,.22)),
             ("saturated-core",fresh(pool,coarse,.19)),
             ("exterior-ball-creases",fresh(np.vstack([pool,protected]),coarse,.15))]
    reports=[];best=None
    def check(p,phase,name,do_paths=True):
        nonlocal best
        rec,arr=dual_envelope(p,R,940,True);D=far_diam(p)+2*R;rad=rec["global_gradient_radius"]
        paths=[];samples=original_probes
        if do_paths:
            skin=PhysicalSkin(p,R);new=p[len(coarse):]
            # The previous physical long-cap sources plus a spread of all added-site surfaces.
            if len(new)>1200:new=compress(new,.39)
            paths,samples,err=price(skin,compress(original_probes,.19),new,Xfull)
        mx=max([v["excess"] for v in paths],default=0.)
        score=max(0,mx)+4*max(0,.1*D-rad)+3*max(0,.3*D-2.452416319041)
        row=dict(name=name,sites=len(p),phase=phase,D=D,radius=rad,thickness_margin=rad-D/10,
             worst_path_excess=mx,paths=paths,limiting=rec["top_cells"],variance=rec["maximum_active_variance"],
             topo=rec["finite_topology"],minimum_fill_exterior=float(allb.query(p[len(X):])[0].min()-2*R))
        reports.append(row)
        if do_paths and (best is None or score<best[0]):
            best=score,len(reports)-1,p.copy()
            np.savez_compressed(out/"best-admissibly-filled-long-cap.npz",centers=p,hardX=X,hardN=N,R=R,
                                original_coarse=coarse,full_graph_points=samples)
        print("LONG_CAP_MIXED_PRICE",name,len(p),D,rad,rad-D/10,mx,score,flush=True)
        return row,arr
    states=[]
    for name,q in initial:
        p=np.concatenate([coarse,q]);row,arr=check(p,0,name);states.append((row,arr,p))
    # Add sites inside the actual long Delaunay edges and leading bad faces or tetracells.
    # Project around *true* exterior balls where a straight midpoint would invade a prescribed hard ball.
    state=max(states,key=lambda x:x[0]["thickness_margin"]-max(0,x[0]["worst_path_excess"])/4)
    row,arr,p=state
    for step in range(1,7):
        if row["thickness_margin"]>.012 and row["worst_path_excess"]<=0:break
        edges=arr["edges"];e=p[edges];d=np.linalg.norm(e[:,1]-e[:,0],axis=1)
        target=2*(R**2-(row["D"]/10+.012)**2)
        e=e[d>max(.36,np.sqrt(max(.01,8*target/3))*.83)]
        vv=[t*e[:,0]+(1-t)*e[:,1] for t in (.25,.5,.75)]
        for item in row["limiting"]:
            z=p[item["ids"]];ctr=z.mean(axis=0)
            vv.append(np.vstack([ctr,(z+ctr)/2]))
        trial=compress(np.vstack(vv),max(.09,.14-.01*step))
        pushed=push_away(trial,allb,R,.016)
        q=secure(in_hull(np.vstack([trial,pushed]),hh),Btrees,R,.012)
        q=fresh(q,p,max(.085,.14-.009*step))
        if not len(q):break
        p=np.vstack([p,q])
        row,arr=check(p,step,f"mixed-cell-fill-{step}")
    if best is not None:
        i=best[1];bp=best[2]
        # Fresh high-density true hard sites replace the coarse hard sites; the chosen new free material is frozen.
        for phase in (0,8):
            z=archive("input-native-finite.zip",c["base"])(f"true-phase-{phase}-refined-finite-mixed-complex.npz")
            actual=np.vstack([z["hardX"]-R*z["hardN"],bp[len(X):]])
            rec,_=dual_envelope(actual,R,940,False)
            D=far_diam(actual)+2*R
            print("TRUE_LONG_CAP_FINE",phase,len(actual),rec["global_gradient_radius"],D,rec["global_gradient_radius"]-D/10,
                  rec["finite_topology"],flush=True)
            reports.append(dict(name="fine-frozen",phase=phase,sites=len(actual),D=D,radius=rec["global_gradient_radius"],
                              thickness_margin=rec["global_gradient_radius"]-D/10,topo=rec["finite_topology"],
                              limiting=rec["top_cells"]))
    result=dict(rows=reports,best=None if best is None else list(best[:2]),seconds=time.perf_counter()-start,
                scope="Distinct enlarged cap shapes; exact registered hard fields, exterior admissibility and new finite path upper tests. Geometry and common metric require independent continuous transfer.")
    (out/"summary.json").write_text(json.dumps(result,indent=2));print("ACTUAL_LONG_CAP_FILL_COMPLETE",result["best"],result["seconds"],flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
