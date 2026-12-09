"""Start at the returned fifteenth actual shape, restore inter-grid focal slack, then use the true metric cones."""
from pathlib import Path
import json,time
import numpy as np
import r940_retain_the_real_fine_focal_contacts_and_correct_the_normals_of_the_actual_fifteen_update_cap as fresh
import r940_update_the_real_joined_cap_world_against_its_fixed_curvature_limited_metric_with_both_spectral_and_rolling_constraints as prior
base=fresh.base
OUT="retained-fifteenth-actual-cap-with-new-pure-curvature-supports-and-off-grid-exchange"


def summary(r):
    return max(r.get("focal",0.),r.get("ordinary",0.),r.get("opposite",0.))


def unique(s,u):
    index=np.unique(np.round(np.stack((s,u)),9),axis=1,return_index=True)[1]
    return s[index],u[index]


def main():
    t0=time.perf_counter();p,_=base.registered.restore();H=base.FixedMetric(p)
    [ff]=list(Path("fifteen-world").rglob(prior.OUT+"-checkpoint.npz"))
    [fj]=list(Path("fifteen-world").rglob(prior.OUT+".json"))
    prior_report=json.loads(fj.read_text())
    with np.load(ff) as f:
        if not prior_report["complete"] or int(f["accepted_count"])!=15:raise ValueError("incomplete saved fifteenth world")
        old=f["world_increment"];centers=f["centers"]
    loc=np.array(prior_report["independent"]["material_peaks"])[:2]
    contacts=[]
    for s,u in loc:
        u=float(fresh.quarter(u))
        for ds,du in ((0.,0.),(.11,0.),(-.11,0.),(0.,.13),(0.,-.13)):
            if min(s+ds,p.D-s-ds)>.025:contacts.append((s+ds,float(fresh.quarter(u+du))))
    world=fresh.ContactWorld(p,centers,contacts)
    if len(old)!=world.parent_columns:raise ValueError("material/Cartesian ordering differs from the stored parent")
    x=np.r_[old,np.zeros(world.nw-len(old))]
    depths0=np.unique(np.r_[np.linspace(0,p.D,62),np.linspace(1.52,1.81,19),p.total-.46*p.ri])
    depths1=np.unique(np.r_[np.linspace(0,p.D,78),np.linspace(1.62,1.74,15),loc[:,0],p.total-.29*p.ri])
    grids=[base.Bank(p,world,H,depths0,64,True),base.Bank(p,world,H,depths1,128,True)]
    nodes=p.d.nodes
    rad=np.unique(np.r_[np.linspace(0,p.D,93),nodes[:-1],(nodes[:-1]+nodes[1:])/2,
          (3*nodes[:-1]+nodes[1:])/4,loc[:,0],p.total-.37*p.ri])
    rad=rad[rad<p.total]
    dense=fresh.Dense(p,world,H,rad,256);ptr=fresh.between.Points(p.d)
    retained=np.stack((loc[:,0],fresh.quarter(loc[:,1])),axis=1)
    rec=dict(complete=False,input_run=48303493178,old_physical_steps=15,new_steps=0,phase_one_steps=0,
        curvature_contacts=contacts,physical_directions=world.nw,dense_material_sites=len(dense.ss),history=[])
    def save():
        np.savez_compressed(OUT+"-checkpoint.npz",accepted_coefficients=x,original_parent=old,original_centers=centers,
               new_contacts=np.array(contacts),retained=retained,new_steps=rec["new_steps"])
        Path(OUT+".json").write_text(json.dumps(rec,separators=(",",":"),allow_nan=False))
    trust=.022
    for it in range(15):
        W=dense.value(x);v,st=dense.metrics(W);s,u,k=fresh.focus(dense,v,8)
        s,u=fresh.refine(p,world,H,ptr,s,u,k,x,2);s,u=unique(np.r_[s,retained[:,0]],np.r_[u,retained[:,1]])
        sites=fresh.Sites(p,world,H,ptr,s,u)
        banks=grids+[sites];data=[b.calc(x) for b in banks]
        before=prior.combine([st,*[e["statistics"] for e in data]])
        geo=summary(before);repair=geo>.9955
        if it==0:
            rec["true_parent"]=before;print("ORIGINAL FIFTEENTH STATE WITH OFF-GRID FAILURES",json.dumps(before),flush=True)
        if repair:
            dx,info=fresh.phase_one(banks,data,world,trust,geo,before["log"])
        else:
            dx,info=base.solve_step(banks,data,world,trust)
        step=dict(phase_one=repair,before=before,linear=info,trials=[]);rec["history"].append(step);save()
        if dx is None:
            trust*=.65
            if trust<.001:break
            continue
        dW=dense.value(x+dx)-W;best=None
        for a in (1.,.65,.4,.25,.125,.0625,.03125):
            y=x+a*dx
            vv,now=dense.metrics(W+a*dW);direct=sites.calc(y,False)
            g=prior.combine([now,direct["statistics"]]);row=dict(alpha=a,dense_and_retained=g);step["trials"].append(row)
            if g["diameter"]>10.095 or g["log"]>before["log"]+(.014 if repair else .001):continue
            if g["focal"]>max(.995,geo-.00002 if repair else .998):continue
            full=[b.calc(y) for b in grids];g=prior.combine([g,*[e["statistics"] for e in full]])
            if g["diameter"]>10.095:continue
            if repair:
                if summary(g)>max(.9955,geo-.00002) or g["log"]>.230:continue
                score=summary(g)+.07*g["log"]+.02*g["rms"]
                if score>=geo+.07*before["log"]+.02*before["rms"]-1e-5:continue
            else:
                if summary(g)>.998 or prior.merit(g)>=prior.merit(before)-1e-5:continue
                score=prior.merit(g)
            if best is None or score<best[0]:best=(score,a,g,vv,y)
        if best:
            _,a,g,vv,y=best;s,u,k=fresh.focus(dense,vv,7)
            s,u=fresh.refine(p,world,H,ptr,s,u,k,y,3)
            check=fresh.Sites(p,world,H,ptr,s,u).calc(y,False)
            final=prior.combine([g,check["statistics"]])
            allowed=max(.9955,geo-.00002) if repair else .998
            if summary(final)<=allowed and (repair or prior.merit(final)<prior.merit(before)-1e-5):
                x=y;rec["new_steps"]+=1;rec["phase_one_steps"]+=int(repair)
                retained=np.stack((np.r_[retained[:,0],s],np.r_[retained[:,1],u]),axis=1)
                retained=np.unique(np.round(retained,9),axis=0)
                if len(retained)>175:
                    q=fresh.Sites(p,world,H,ptr,retained[:,0],retained[:,1]).calc(x,False)
                    pp=np.c_[1.01*abs(q["sh"]["k"]),-q["log"][:,0],q["log"][:,1]]
                    sel=np.unique(np.concatenate([np.argsort(pp[:,j])[-38:] for j in range(4)]))
                    retained=retained[sel]
                step.update(actual_alpha=a,actual=final);save()
                print("ACCEPTED TRUE INTERGRID PHYSICAL CAP",it,repair,a,json.dumps(final),flush=True)
                trust=min(.04,trust*(1.2 if a>=.4 else .90));continue
        trust*=.58;save()
        if trust<.001:break
    del dense,grids
    rec["independent"]=prior.independent(p,world,H,x,True)
    rad=np.unique(np.r_[np.linspace(0,p.D,117),np.linspace(1.52,1.83,23),p.total-.237*p.ri])
    last=base.Bank(p,world,H,rad,256,True);rec["independent_rolling"]=last.calc(x)["statistics"]
    rec.update(complete=True,wall_seconds=time.perf_counter()-t0)
    save();print("COMPLETE FIFTEENTH WORLD REPAIR AND FIXED TARGET",json.dumps({k:v for k,v in rec.items() if k!="history"}),flush=True)


if __name__=="__main__":
    main()
