"""Recompute the successful inner and outer position controls on one actual marked complete shortened bridge."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np


SCRIPTS=Path(__file__).resolve().parent


def load(stem):
    path=SCRIPTS/(stem+".py")
    sp=importlib.util.spec_from_file_location(stem,path)
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m


A=load("3f95_strong_ascending_vertical_positions")
flow=load("3f95_strong_closed_ring_flow")
C,R,B=A.C,A.R,A.B
S=A.S
short=load("3f95_strong_shortened_continuation")
mount=load("3f95_strong_actual_short_arm_model")
entry=load("3f95_strong_99958_whole_manifest")
SRC=lambda:hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def body_inputs(meta_file,work):
    m=json.loads(meta_file.read_text())
    files={k:Path(v) for k,v in entry.checked(m).items()}
    parent=Path(m["exact_nest_parent"]) if m["exact_nest_parent"] else None
    o=NS(**files,work=work,nest_parent=parent)
    o.rational_bounds=S.nest.validate(o.physical,parent,1.23)
    F=A.initial(NS(manifest=meta_file,work=work,legacy_source=None))
    if (F.parent!=m["physical_sha"] or F.positive_chart!=m["chart_sha"] or F.ids[2]!=m["frozen"]
        or F.n!=F.clock.nw or F.mo!=F.clock.M or F.n!=192 or F.clock.cap!=1.):
        raise ValueError("The velocity construction differs from the real marked four-group position")
    return m,o,files,F


def augment_observer():
    short.marked_guards(S)
    old=S.actual_field
    def actual(o):
        F=old(o);before=F.grids
        def grids():
            items=before()
            t=np.unique(np.r_[A.HOT,.025806652806652806,.12966213921901526,.17510182370820668,
                              .2411804184100418,.2951626139817629,.3542889812889813,
                              .7380617974322397,.8363214265335235,.8786609415121255,
                              .9178050213980029,.9617422539229672,.9817137232524964])
            t=np.unique(np.clip(t[:,None]+np.arange(-3,4)*.00017,0,1))
            u=np.unique(np.r_[A.PHASES,0.,np.pi/3,3.9412724785459936,.744303519540791,
                              2*np.pi*(np.arange(373)+.277)/373])
            a,b=np.meshgrid(t,u,indexing="ij");items.insert(-1,(a.ravel(),b.ravel()))
            return items
        F.grids=grids
        return F
    S.actual_field=actual


def columns(F,region):
    if region=="left":
        first=[(("ascending",*r),c) for r,c in A.directions(F)]
        freqs=np.array([k for _,k in R.desc(F.mo)])
        bands=[]
        for r,c in first:
            if r[2]=="endpoint" and r[4]==1 and r[1] in (.16,.36):
                for a,b in ((0,0),(3,9),(12,30),(33,3*F.mo)):
                    y=c*((freqs>=a)&(freqs<=b))[None,:]
                    if np.max(abs(y))>1e-13:bands.append(((*r,a,b),y))
        # All regularity decisions are from the new physical parent.
        second=[(("ring-rate",*r),c) for r,c in flow.directions(F) if r[0] in (.105,.24,.36)]
        return first+bands+second
    t=np.unique(np.r_[B.SITES,R.PARTS,.72+.28*(np.arange(289)+.291)/289,1-np.linspace(0,.0001,29)])
    u=np.unique(np.r_[0.,np.pi/3,(np.arange(121)+.37)*np.pi/(3*121)])
    T=R.Tensor(F,t,u,((1,0),(0,1)))
    return C.proposals(F,T)


def spectrum(q):
    a,b,c=q.T
    return abs((a+c)/2)+np.hypot((a-c)/2,b)


def samples(D,q,region,count):
    ids=[];a,b,c=q.T;mid=(a+c)/2;rad=np.hypot((a-c)/2,b)
    for start,stop in zip(D.bounds,D.bounds[1:]):
        jj=np.flatnonzero(region[start:stop])+start
        if not len(jj):continue
        ids.extend(jj[::max(1,len(jj)//180)])
        for sign in (1.,-1.):
            wall=rad[jj]+sign*mid[jj];bins=D.bins[jj]
            order=np.lexsort((-wall,bins));represent=order[np.r_[True,np.diff(bins[order])!=0]]
            ids.extend(jj[represent[np.argsort(-wall[represent],kind="stable")[:count]]])
    return np.unique(np.asarray(ids,dtype=int))


class SelectedPoints:
    def __init__(self,D,idx):
        order=np.argsort(D.t[idx],kind="stable");self.idx=idx[order];self.D=D
        self.t=D.t[self.idx];self.g=np.ones((len(idx),2))
        self.X={(1,0):D.V[self.idx,None,:],(0,1):D.U[self.idx,None,:]}
        self.cache={}
    def add(self,co,a,b):
        key=co.__array_interface__["data"][0]
        if key not in self.cache:self.cache[key]=self.D.delta(co,self.idx)
        return self.cache[key][0 if a else 1][:,None,:]


def weights_to_field(cs,coef):
    return np.einsum("k,kab->ab",coef,cs,optimize=False)


def branches(D,q,raw,region,name,initial,exchanges):
    recipes,cs=zip(*raw,strict=True);stack=np.stack(cs)
    direction_id=[S.green.array_sha(c) for c in cs]
    mask=np.flatnonzero(region)
    ids=samples(D,q,region,60)
    base=float(spectrum(q[mask]).max());best=None
    for outer in range(exchanges):
        T=SelectedPoints(D,ids)
        _,_,history=C.nonlinear_fit(D.F,T,raw)
        if not history:break
        pick=sorted(set([0,len(history)//2,len(history)-1]))
        trial=None
        for i in pick:
            _,coef=history[i]
            P=weights_to_field(stack,coef)
            dv,du=D.delta(P,mask)
            qb,j,h=S.legacy.quadratics(D.V[mask],D.U[mask],dv,du)
            local=None
            for alpha in (1.,.75,.5,.35,.2,.125,.0625,.025,.01):
                v=qb+alpha*j+alpha**2*h;m=float(spectrum(v).max())
                if local is None or m<local[0]:local=(m,alpha)
            val,alpha=local
            if trial is None or val<trial[0]:
                zz=q.copy();zz[mask]=qb+alpha*j+alpha**2*h
                trial=(val,alpha,i,coef.copy(),zz)
        if trial is None:break
        val,alpha,i,coef,z=trial
        S.emit("globally-priced-original-marked-physical-columns",region=name,exchange=outer+1,
               training_points=len(ids),columns=len(raw),old=base,union_peak=val,winner_newton=i+1,alpha=alpha)
        if val<base*(1-1e-8) and (best is None or val<best[0]):
            p=alpha*weights_to_field(stack,coef)
            rec=dict(recipes=recipes,column_sha256=direction_id,controls=[float(x).hex() for x in coef],
                     alpha=float(alpha).hex(),full_field_direction=S.green.array_sha(p),true_region_peak=val)
            best=(val,p,rec)
        extra=samples(D,z,region,80)
        nxt=np.union1d(ids,extra)
        if len(nxt)==len(ids):break
        ids=nxt
    if best is None:return np.zeros_like(initial),None
    return best[1],best[2]


def stage(current,folder,exchanges):
    folder.mkdir(parents=True,exist_ok=False)
    meta,inp,files,F=body_inputs(current,folder)
    field=F.clock
    D=S.prod.independent_observer(field);q=S.legacy.components(D.V,D.U)
    old,sites=D.scores(q);margin=S.nest.spectral_roundoff(D,inp.rational_bounds,max(old))
    split=D.t<.72
    prior=[float(spectrum(q[sel]).max()) for sel in (split,~split)]
    raw_ids={};changes=[];controls=[]
    for key,sel in (("left",split),("right",~split)):
        raw=columns(F,key)
        if not raw:
            controls.append(None);changes.append(np.zeros_like(field.W));continue
        p,rec=branches(D,q,raw,sel,key,field.W,exchanges)
        if np.any(p):
            ii=np.flatnonzero(~sel);ii=ii[::max(1,len(ii)//730)]
            vr,ur=D.delta(p,ii)
            if max(np.max(abs(vr)),np.max(abs(ur)))>3e-15:raise ArithmeticError("A local true XYZ direction crosses its separate material region")
        raw_ids[key]=len(raw);changes.append(p);controls.append(rec)
        del raw
    arm=mount.module("3f95_strong_reduced_arm_geometry",mount.BASE)
    spec,checks,grid,coeff=mount.physical_binding(arm,S,meta,files,folder,None)
    mount.mount(arm,spec,checks)
    if meta.get("complete_fixed_metric")!=spec["complete_metric_SHA256"]:raise ValueError("Supply a verified shortened-arm physical parent")
    # Verify the entire slot, including all true material sites. On either
    # fallback, retain the individually feasible physical member.
    accepted=None
    for left,right in ((1.,1.),(.65,.65),(.35,.35),(1.,0.),(0.,1.)):
        delta=left*changes[0]+right*changes[1]
        if not np.any(delta):continue
        W=field.W+delta;dv,du=D.delta(W-field.W)
        trial=S.legacy.components(D.V0+dv,D.U0+du)
        scored,where=D.scores(trial)
        regions=[float(spectrum(trial[sel]).max()) for sel in (split,~split)]
        whole=(max(scored)+2*margin<max(old) and scored[0]+2*margin<old[0])
        outer=(regions[1]+2*margin<prior[1] and max(scored)<=max(old)+1e-15 and scored[0]<=old[0]+1e-15)
        if not (whole or outer):continue
        path=folder/f"real-position-{left}-{right}.npz";proof=path.with_suffix(".json")
        S.full.save_child(field,path,W,S.digest(inp.physical),SRC(),inp.nest_parent,S.nest)
        if not arm.certify(S,inp,path,proof):continue
        prev=dict(physical=inp.physical,chart=inp.chart,background=inp.background,nest_parent=inp.nest_parent)
        base=dict(meta,parent=S.digest(inp.physical),terminal_common_grid_peak=scored[0],terminal_accepted_count=1,
                  accepted_total=meta.get("accepted_total",0)+1,
                  comparison_parent={k:str(v.resolve()) if v else None for k,v in prev.items()},
                  comparison_parent_sha256={k:S.digest(v) if v else None for k,v in prev.items()})
        result=folder/"selected.json";arm.selected(S,base,inp,path,proof,result)
        data=json.loads(result.read_text())
        if (data["complete_fixed_metric"]!=spec["complete_metric_SHA256"] or data["complete_family"]!=arm.family_id(S,inp,path)
             or data["physical_sha"]!=S.digest(path)):raise ArithmeticError("Wrong physical or complete target identity")
        accepted=dict(scope="canonical and union grid maxima decrease" if whole else "exterior grid decreases; nominal canonical and union maxima rise by at most 1e-15",
                      raw_counts=raw_ids,previous=meta["physical_sha"],position=S.digest(path),frozen=F.ids[2],
                      complete_fixed_metric=data["complete_fixed_metric"],complete_family=data["complete_family"],
                      chart=F.positive_chart,controls=controls,regional_multipliers=[left.hex(),right.hex()],
                      final_physical_direction=S.green.array_sha(delta),entire_geometry=S.digest(proof),
                      all_before=old,all_after=scored,sites=where,regional_before=prior,regional_after=regions)
        S.emit("new-complete-shortened-position-from-real-ring-controls",**accepted)
        return result,accepted
    S.emit("real-marked-ring-control-stage",accepted=False,raw_counts=raw_ids,previous=meta["physical_sha"],
           frozen=F.ids[2],all_before=old,original_sites=sites,regional_before=prior)
    return current,None


def numerical_fixture():
    class Test:
        def __init__(self):
            self.F=NS()
            self.t=np.linspace(0.,1.,63);self.bounds=np.array([0,31,63]);self.bins=np.arange(63)%17
            self.V=np.zeros((63,3));self.U=np.zeros_like(self.V)
            self.V[:,0]=1.0001;self.U[:,1]=.9999
        def delta(self,c,idx):
            a,b=c[0]
            v=np.zeros((len(idx),3));u=np.zeros_like(v)
            v[:,0]=-.00015*a+.000035*np.sin(self.t[idx]*13)*b
            u[:,1]=.00015*a+.000018*np.cos(self.t[idx]*17)*b
            return v,u
    D=Test();q=S.legacy.components(D.V,D.U)
    raw=[(("x",),np.array([[1.,0.]])),(("y",),np.array([[0.,1.]]))]
    mask=np.ones(len(D.t),bool);zero=np.zeros((1,2))
    p,rec=branches(D,q,raw,mask,"fixture",zero,2)
    if rec is None:raise ArithmeticError("Actual marked subset exchange failed on two distinct controls")
    v,u=D.delta(p,np.arange(len(D.t)))
    err=float(spectrum(S.legacy.components(D.V+v,D.U+u)).max())
    replay=float.fromhex(rec["alpha"])*weights_to_field(np.stack([v for _,v in raw]),[float.fromhex(v) for v in rec["controls"]])
    if err>1e-9 or not np.array_equal(replay,p):raise ArithmeticError(("Distinct physical columns or stored scalar controls failed",err))
    S.emit("two-distinct-real-column-exchange-fixture",terminal_peak=err,exact_compact_replay=True)


def main(o):
    A.fixture();flow.fixture();C.fixture();numerical_fixture()
    if o.fixture:return
    augment_observer()
    o.work.mkdir(parents=True,exist_ok=False)
    current=o.manifest;updates=[]
    for i in range(o.steps):
        current,new=stage(current,o.work/f"step-{i+1}",o.exchanges)
        if new is None:break
        updates.append(new)
    z=json.loads(current.read_text());entry.checked(z)
    with o.out.open("x") as f:json.dump(z,f,indent=2,allow_nan=False);f.write("\n")
    if o.github_output:
        with o.github_output.open("a") as h:
            print("field="+z["physical_sha"],"metric="+z["complete_fixed_metric"],
                  "peak="+str(z["terminal_common_grid_peak"]),"accepted="+str(len(updates)),sep="\n",file=h)
    S.emit("selected-shortened-ring-position",steps=len(updates),physical=z["physical_sha"],frozen=z["frozen"],
           complete_metric=z["complete_fixed_metric"],manifest=S.digest(o.out),complete_geometry=z["terminal_whole_geometry"])


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--fixture",action="store_true")
    for k in ("manifest","work","out","github-output"):p.add_argument("--"+k,type=Path)
    p.add_argument("--steps",type=int,default=2);p.add_argument("--exchanges",type=int,default=2)
    o=p.parse_args()
    if not o.fixture and (not(o.work and o.out and o.manifest) or o.steps<1 or o.exchanges<1):
        p.error("Supply the selected complete entity, work directory and output manifest")
    main(o)
