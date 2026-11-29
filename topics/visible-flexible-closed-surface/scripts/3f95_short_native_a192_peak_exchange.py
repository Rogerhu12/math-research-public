#!/usr/bin/env python3
"""Exchange actual physical near-maximum coordinates on the existing 192/42 frozen bridge."""
import json
from pathlib import Path

import numpy as np

TARGET="053a8fa098ac2de8830b193ceda25038ea20ae080cd9c80c491001f711bee00e"
PARENT="074ee8edcc950211380eb7cae95e2d60ee6930379ce1c94d0794a5fd306be4a7"
COEFFICIENT="77ffa6e4881df044eadfb76190e9fe0c571beb80df348234ce4c96cce5ccad67"
HOT=(.04639175257731959,.06357388316151202,.17353951890034364)


def scan(proj,stage,states,t,n,geometry=False):
    """Evaluate the true six physical fields at common angles in blocks; compare identical samples."""
    period=2*np.pi/3
    u=period*np.arange(n)/n
    g=proj.design.target_frozen(stage.ports,proj.D,t,*stage.frozen)
    result=[dict(values=np.zeros((len(t),2)),locations=np.zeros((len(t),2)),
                 k=0.,norm=0.,mixed=0.,support=float("inf"),area=float("inf"),feasible=True) for x in states]
    p=stage.ports
    caches=[getattr(p,k,None) for k in ("_full_lift","_full_left","left_fields","left_tables","native_tables")]
    caches.append(p.family.tables)
    keep=[set(q) if isinstance(q,dict) else set() for q in caches]
    for j in range(0,n,64):
        us=u[j:j+64]
        m=proj.design.Field(p,proj.D,t,us,*stage.space)
        for x,out in zip(states,result):
            V,U=[v.reshape(*m.shape,3) for v in m.jets(x,((1,0),(0,1)))]
            E=np.einsum("tuc,tuc->tu",V,V)/g[:,0,None]-1.
            G=np.einsum("tuc,tuc->tu",U,U)/g[:,1,None]-1.
            F=np.einsum("tuc,tuc->tu",U,V)/np.sqrt(g[:,0]*g[:,1])[:,None]
            mean=(E+G)/2
            gap=np.hypot((E-G)/2,F)
            for b,arr in enumerate((abs(mean-gap),abs(mean+gap))):
                ids=np.argmax(arr,axis=1)
                vals=arr[np.arange(len(t)),ids]
                high=vals>out["values"][:,b]
                out["values"][high,b]=vals[high]
                out["locations"][high,b]=us[ids[high]]
            if geometry:
                obs=proj.design.observe(m,x,g,stage.cap)
                for k in ("k","norm","mixed"):out[k]=max(out[k],obs[k])
                for k in ("support","area"):out[k]=min(out[k],obs[k])
                out["feasible"] &= proj.geo.sample_feasible(obs)
        for q,old in zip(caches,keep):
            if isinstance(q,dict):
                for key in set(q)-old:del q[key]
    for out in result:
        out["rows"]=sorted([dict(t=float(t[i]),u=float(out["locations"][i,j]),branch=j,
                                 gram=float(out["values"][i,j])) for i in range(len(t)) for j in range(2)],
                           key=lambda z:-z["gram"])
        out["peak"]=out["rows"][0]
        del out["locations"],out["values"]
        if not geometry:
            for k in ("k","norm","mixed","support","area","feasible"):out.pop(k)
    return result


def original_observers(proj,stage,ancestor):
    models=[ancestor.train,stage.train,stage.common]
    return [(m if m is not ancestor.train else proj.design.Field(stage.ports,proj.D,m.t,m.u,*stage.space),
             proj.design.target_frozen(stage.ports,proj.D,m.t,*stage.frozen)) for m in models]


def choose_sites(rows,max_sites):
    period=2*np.pi/3
    selected=[]
    for row in rows:
        u=min(row["u"],period-row["u"])
        pair=(row["t"],u)
        if all(abs(pair[0]-t)>.0006 or abs(u-v)>.008 for t,v in selected):
            selected.append(pair)
        if len(selected)==max_sites:break
    return selected


def observe_all(proj,stage,models,x):
    return [proj.design.observe(m,x,g,stage.cap) for m,g in models]


def refine(proj,ancestor,stage,x,parent,work,rounds,steps,top,allow_rebound):
    if stage.space!=(192,42) or stage.frozen is None:
        raise ValueError("Expected the actual native 192/42 frozen state")
    target=proj.metric_id(stage.ports,*stage.frozen,"frozen")
    historical=(target==TARGET and parent["field_sha"]==PARENT and proj.design.arrsha(x)==COEFFICIENT)
    if parent["target_sha"]!=target or parent["coefficient_sha"]!=proj.design.arrsha(x):
        raise ArithmeticError("The exchange did not receive the actual accepted field and matching target")
    if not historical and not allow_rebound:
        raise ArithmeticError("The historical 074e state was not recovered on the current CPU")
    work.mkdir()
    mm=proj.module("3f95_short_arc_frozen_spectral")
    hot=proj.module("3f95_short_arc_hotspot_spectrum")
    models=original_observers(proj,stage,ancestor)
    current=parent
    remembered=set(HOT)
    sites=[]
    records=[]
    for turn in range(1,rounds+1):
        original=observe_all(proj,stage,models,x)
        remembered.update(float(o["peak"][0]) for o in original)
        # Obtain both signed-branch peak rows from the nearly distinct original
        # observers; the existing historical 96 dense circles stay in the pool.
        for m,g in models:
            V,U=[v.reshape(*m.shape,3) for v in m.jets(x,((1,0),(0,1)))]
            mean,d,off=hot.components(V,U,g)
            for a in (abs(mean-np.hypot(d,off)),abs(mean+np.hypot(d,off))):
                i,_=np.unravel_index(a.argmax(),a.shape);remembered.add(float(m.t[i]))
        t=np.unique(np.clip([v+d/192 for v in remembered for d in (-.25,-.0625,0,.0625,.25)],0,1))
        preliminary=scan(proj,stage,[x],t,2048)[0]
        new=choose_sites(preliminary["rows"],12)
        sites=list(dict.fromkeys([*sites,*new]))
        # Only actual coordinates are added. Full inherited common/training
        # grids and all four physical geometry checks keep their own identities.
        tc=np.unique(np.r_[stage.common.t,[t0 for t0,u0 in sites]])
        uc=np.unique(np.r_[stage.common.u,[u0 for t0,u0 in sites]])
        rd=work/("round-%02d"%turn)
        aug=proj.Stage(stage.ports,stage.cap,stage.space,rd,(tc,uc),stage.frozen)
        input_ob=proj.design.observe(aug.common,x,aug.fixed[1],stage.cap)
        proj.emit("native_actual_192_exchange_input",turn=turn,parent=current["field_sha"],target=target,
                  historical_074e_input=historical if turn==1 else False,radial=t.tolist(),
                  added_actual_sites=new,preliminary=preliminary["peak"],augmented=proj.compact(input_ob))
        if not proj.geo.sample_feasible(input_ob):
            proj.emit("native_actual_192_exchange_unresolved",turn=turn,
                      reason="previous field fails added physical geometry sites",geometry=proj.compact(input_ob))
            break
        _,last=mm.refine(proj,aug,x,steps,top)
        allrows=[json.loads(v) for v in aug.records.read_text().splitlines()]
        feasible=[]
        for row in sorted((r for r in allrows if r["step"] and r["feasible"]),key=lambda r:max(r["training"]["gram"],r["common"]["gram"])):
            f=rd/("step-%03d.npz"%row["step"])
            if proj.arc.hashfile(f)!=row["field_sha"]:raise ArithmeticError("An exchanged field archive changed")
            with np.load(f,allow_pickle=False) as z:
                y=z["x"].copy()
                if str(z["target_sha"])!=target or proj.design.arrsha(y)!=row["coefficient_sha"]:
                    raise ArithmeticError("An exchanged field lost its frozen target")
            check=observe_all(proj,stage,models,y)
            if all(proj.geo.sample_feasible(b) and b["gram"]<a["gram"] for a,b in zip(original,check)):
                feasible.append((y,row,check))
            if len(feasible)>=3:break
        if not feasible:
            proj.emit("native_actual_192_exchange_unresolved",turn=turn,
                      reason="no true augmented step also decreased each original grid",last=last["field_sha"])
            break
        validation=set(v[0] for v in new)|remembered
        for _,_,obs in feasible:validation.update(o["peak"][0] for o in obs)
        val_t=np.array(sorted(validation))
        dense=scan(proj,stage,[x]+[v[0] for v in feasible],val_t,16384,geometry=True)
        valid=[j for j,q in enumerate(dense[1:]) if q["feasible"] and q["peak"]["gram"]<dense[0]["peak"]["gram"]]
        # A failure of the parent's own held-out geometry is a real diagnosis.
        if not dense[0]["feasible"] or not valid:
            proj.emit("native_actual_192_exchange_unresolved",turn=turn,reason="held-out common physical circles",
                      dense=[{k:v for k,v in z.items() if k!="rows"} for z in dense])
            break
        pick=min(valid,key=lambda j:dense[j+1]["peak"]["gram"])
        y,row,check=feasible[pick]
        rec=dict(turn=turn,target=target,parent=current["field_sha"],field=row["field_sha"],
                 coefficient=row["coefficient_sha"],space=stage.space,actual_augmented_grid=row["common_grid"],
                 actual_common_target=proj.design.arrsha(stage.fixed[1]),real_circles=val_t.tolist(),
                 original_before=[proj.compact(z) for z in original],original_after=[proj.compact(z) for z in check],
                 dense_before={k:v for k,v in dense[0].items() if k!="rows"},
                 dense_after={k:v for k,v in dense[pick+1].items() if k!="rows"})
        records.append(rec)
        proj.emit("native_actual_192_verified_exchange",**rec)
        x,current=y,row
        remembered.update([dense[0]["peak"]["t"],dense[pick+1]["peak"]["t"]])
    path=work/"actual-192-exchange.json"
    path.write_bytes(proj.canonical(dict(historical_input=historical,initial=parent["field_sha"],
                                      target=target,accepted=records,final=current["field_sha"]))+b"\n")
    proj.emit("native_actual_192_exchange_receipt",target=target,initial=parent["field_sha"],
              final=current["field_sha"],accepted_rounds=len(records),receipt=proj.arc.hashfile(path))
    return x,current
