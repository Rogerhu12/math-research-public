"""Continue one literal cap with all guard metric derivatives and a dense physical contact bank."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import r940_recover_the_whole_spectral_chiral_cap_by_pole_regular_cartesian_minimax as parent
PI=np.pi


class GeometryBank:
    def __init__(self,seed,directions,cfg,offset):
        self.seed=seed;self.directions=directions
        nr,nu=cfg["dense_geometry"];edge=np.arccos(seed.b)
        raw=(np.arange(nr)+offset[0])*edge/nr
        # Include every new spline knot, both spectral splice boundaries and old
        # physical radial break locations. Extra angular feet straddle all true
        # waist polynomial transitions, not just a shifted uniform lattice.
        radial_knots=np.arcsin(np.sqrt(directions.sb*np.arange(1,directions.n-directions.degree)/(directions.n-directions.degree)))
        old_knots=np.arccos((1-np.arange(1,12)/12)**.25)
        splices=np.arccos(np.array([seed.b,seed.end]))
        t=np.unique(np.r_[raw,radial_knots,old_knots,splices,
                          radial_knots-.00017,radial_knots+.00017,.0007,.0021])
        t=t[(t>0)&(t<=edge)]
        knots=seed.dev.waist.kn
        angular=np.r_[knots,knots+PI]
        extras=(angular[:,None]+np.array([-.006,-.002,-.00051,0.,.00051,.002,.006])[None,:]).ravel()
        u=np.unique(np.mod(np.r_[(np.arange(nu)+offset[1])*2*PI/nu,extras],2*PI))
        self.t=t;self.u=u;self.shape=(len(t),len(u))
        self.q=np.column_stack((np.repeat(t,len(u)),np.tile(u,len(t))))
        self.base=seed.jets(self.q[:,0],self.q[:,1])
        E=np.sum(self.base[1]**2,axis=1).reshape(self.shape).mean(axis=1)
        G=np.sum(self.base[2]**2,axis=1).reshape(self.shape).mean(axis=1)
        self.sc=np.repeat(np.sqrt(np.column_stack((E,G))),len(u),axis=0)
        self.factor=np.stack((np.ones(len(self.q)),self.sc[:,0],self.sc[:,1],
                              self.sc[:,0]**2,self.sc.prod(axis=1),self.sc[:,1]**2))
        self.ids=[np.flatnonzero(directions.axes==i) for i in range(3)]

    def at(self,z,indices,derivative=False):
        q=self.q[indices];B=self.directions.basis(q[:,0],q[:,1])
        F=self.base[:,indices].copy();fac=self.factor[:,indices]
        for axis,ids in enumerate(self.ids):F[:,:,axis]+=B[:,:,ids]@z[ids]
        F/=fac[:,:,None]
        if not derivative:return F,None
        C=np.zeros((6,len(indices),3,len(z)))
        for axis,ids in enumerate(self.ids):
            value=C[:,:,axis,:];value[:,:,ids]=B[:,:,ids]/fac[:,:,None]
        return F,C

    def scan(self,z,cfg):
        values=[]
        for start in range(0,len(self.q),640):
            indices=np.arange(start,min(start+640,len(self.q)))
            F,_=self.at(z,indices)
            values.append(parent.constraints(F,None,cfg)[0])
        return np.concatenate(values,axis=1)

    def active(self,z,indices,cfg):
        F,C=self.at(z,indices,True)
        return parent.constraints(F,C,cfg)

    def summary(self,values,cfg):
        k=int(values[:2].max(axis=0).argmax())
        return {"focal":float(values[:2].max()+cfg["focal_goal"]),
                "support":float(cfg["support_floor"]-values[2].max()/6),
                "D":float(cfg["diameter_ceiling"]+values[3].max()/3),
                "scaled_area":float(cfg["area_floor"]-values[4].max()/2),
                "violation":float(values.max()),"worst_focal_t_u":self.q[k].tolist(),
                "worst_focal_y_u":[float(np.cos(self.q[k,0])),float(self.q[k,1])],"feet":len(self.q)}


def actual_finite_difference(bank,z,cfg):
    ids=np.linspace(0,len(bank.q)-1,113,dtype=int)
    v,J=bank.active(z,ids,cfg);direction=np.cos(np.arange(len(z))*.731+.07)
    direction/=max(1.,np.max(abs(J@direction)))*3
    h=2e-6
    F,_=bank.at(z+h*direction,ids);G,_=bank.at(z-h*direction,ids)
    fd=(parent.constraints(F,None,cfg)[0]-parent.constraints(G,None,cfg)[0])/(2*h)
    error=float(np.max(abs(fd-J@direction)))
    if error>3e-5:raise ArithmeticError(("dense-bank actual normal derivative",error))
    return error


def continue_world(seed,directions,z,cfg,out,identity):
    out=Path(out);out.mkdir(exist_ok=True,parents=True);z=np.asarray(z,float).copy()
    save=lambda label,coeff,extra=None:parent.save(out,label,coeff,directions,identity["seed_member"],identity["original_world"],extra)
    work=parent.Prepared(seed,directions,cfg["physical_work"],(.317,.719))
    guard=parent.Prepared(seed,directions,cfg["physical_guard"],(.783,.193))
    dense=GeometryBank(seed,directions,cfg,(.417,.293))
    initial_v=dense.scan(z,cfg)
    initial={"work":work.metric(z)[2],"guard":guard.metric(z)[2],"dense":dense.summary(initial_v,cfg),
             "whole_guard_geometry":guard.summary(z,cfg)}
    gate={"work":parent.derivative_gate(work,z,cfg),"dense":actual_finite_difference(dense,z,cfg)}
    print("INITIAL_DENSE "+json.dumps({"state":initial,"gates":gate,"identity":identity}),flush=True)
    save("actual-dense-exchange-initial",z,initial)
    ceiling=cfg["metric_ceiling"]
    if max(initial["work"]["peak"],initial["guard"]["peak"])>=ceiling:
        raise ArithmeticError(("initial tensor exceeds the declared construction ceiling",initial,ceiling))
    trials=[];history=[];geo_bank=np.empty(0,dtype=int)
    metric_bank=[None,None];attempt=0
    for step in range(cfg["physical_steps"]):
        systems=[work.metric(z,True),guard.metric(z,True)]
        gs=dense.scan(z,cfg);gsummary=dense.summary(gs,cfg)
        phase="geometry" if gs[:2].max()>0 else "metric"
        vectors=[];matrices=[]
        for i,(obj,(v,J,summary)) in enumerate(zip((work,guard),systems)):
            selected=parent.active_indices(v,obj.shape,cfg["metric_contacts"])
            if metric_bank[i] is None:metric_bank[i]=selected
            else:metric_bank[i]=[np.unique(np.r_[a,b]) for a,b in zip(metric_bank[i],selected)]
            vectors.extend([a[ix] for a,ix in zip(v,metric_bank[i])])
            matrices.extend([a[ix] for a,ix in zip(J,metric_bank[i])])
        vm=np.concatenate(vectors);Am=np.vstack(matrices)
        current=parent.active_indices(gs,dense.shape,cfg["geometry_contacts"])
        geo_bank=np.unique(np.r_[geo_bank,*current])
        vg,Ag=dense.active(z,geo_bank,cfg);accepted=False
        for trust in cfg["physical_trust"]:
            dz,pred=parent.proposal(vm,Am,vg,Ag,phase,ceiling,trust)
            if dz is None:
                trials.append({"step":step,"trust":trust,"phase":phase,"proposal":pred})
                continue
            for half in range(cfg["physical_halvings"]):
                q=z+2.**(-half)*dz
                met=[obj.metric(q)[2] for obj in (work,guard)]
                candidate={"step":step,"trust":trust,"half":half,"phase":phase,"proposal":pred,"metric":met}
                ok=max(a["peak"] for a in met)<ceiling
                if phase=="metric":
                    ok=ok and all(a["peak"]<base[2]["peak"]-1e-8 for a,base in zip(met,systems))
                if ok:
                    qg=dense.scan(q,cfg);summary=dense.summary(qg,cfg);candidate["geometry"]=summary
                    ok=qg[2:].max()<=2e-7
                    if phase=="geometry":ok=ok and qg[:2].max()<gs[:2].max()-max(1e-7,1e-5*abs(gs[:2].max()))
                    else:ok=ok and qg[:2].max()<=2e-7
                    geo_bank=np.unique(np.r_[geo_bank,qg.argmax(axis=1)])
                attempt+=1;candidate["accepted"]=bool(ok)
                candidate["state"]=save(("dense-accepted" if ok else "dense-rejected")+"-%04d"%attempt,q)
                trials.append(candidate)
                if ok:
                    z=q;history.append(candidate);accepted=True
                    print("DENSE_ACCEPT "+json.dumps(candidate),flush=True)
                    # The small coordinate state is durable even if the next optimizer fails.
                    save("actual-dense-exchange-checkpoint",z,candidate)
                    (out/"dense-exchange-progress.json").write_text(json.dumps({"identity":identity,"history":history,"trials":trials},indent=2)+"\n")
                    break
            if accepted:break
        if not accepted:
            print("DENSE_NO_ACCEPT "+json.dumps({"step":step,"phase":phase,"metric":[v[2] for v in systems],"geometry":gsummary}),flush=True)
            break
    final_metric=[obj.metric(z)[2] for obj in (work,guard)]
    final_geo=dense.summary(dense.scan(z,cfg),cfg)
    final=save("actual-final-dense-physical-spectral-cap",z,{"metric":final_metric,"geometry":final_geo})
    del work,guard,dense
    if cfg['physical_steps']:
        del systems,v,J,obj,Ag,Am,vg,vectors,matrices
    # Both final material and physical addresses are independent of proposal and guard grids.
    audit=parent.Prepared(seed,directions,cfg["physical_independent"],(.491,.827))
    whole_audit=audit.summary(z,cfg);metric=whole_audit["metric"];del audit
    other=dict(cfg);other["dense_geometry"]=cfg["independent_dense_geometry"]
    audit_geo=GeometryBank(seed,directions,other,(.813,.733))
    physical=audit_geo.summary(audit_geo.scan(z,cfg),cfg)
    report={"identity":identity,"gates":gate,"initial":initial,"accepted":len(history),
            "final_metric":final_metric,"final_geometry":final_geo,"independent_metric":metric,
            "independent_geometry":physical,"whole_independent_grid":whole_audit,"final_member":final,"history":history,"trials":trials,
            "scope":"actual physical correction with sampled contact exchange; no whole interval or common-g time certificate"}
    (out/"whole-dense-physical-contact-exchange.json").write_text(json.dumps(report,indent=2)+"\n")
    print("DENSE_FINAL "+json.dumps({k:v for k,v in report.items() if k not in ("history","trials")}),flush=True)
    return z,report


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3])
    f=next(root.rglob(cfg["new_core_member_name"]));g=next(root.rglob("chiral-closed-cap-with-a-developed-periodic-negative-strip.npz"))
    h=next(root.rglob("actual-final-physical-spectral-cap.npz"))
    digest=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
    fs,gs,hs=map(digest,(f,g,h))
    if fs!=cfg["new_core_member_sha"] or gs!=cfg["parent_member"] or hs!=cfg["physical_parent_member"]:
        raise ArithmeticError(("actual continuation input mismatch",fs,gs,hs))
    meta=dict(np.load(f));meta["outward_extension_parameters"]=np.array([.55,.985,7.,1.])
    meta["outward_extension_modes"]=np.array(54)
    seed=parent.inherited.Evaluator(meta,np.load(g),cfg)
    old=np.load(h);dirs=parent.Directions(seed.b,int(old["radial_basis"]),int(old["frequency"]),int(old["degree"]))
    identity={"seed_member":fs,"original_world":gs,"actual_physical_parent":hs,
              "new_core":[seed.dev.n,seed.dev.nr],"spectral_parameters":[seed.b,seed.end,seed.g0,seed.rate],
              "spectral_modes":len(seed.k)-1}
    continue_world(seed,dirs,old["physical_coefficients"],cfg,out,identity)


if __name__=="__main__":main()
