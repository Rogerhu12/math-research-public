"""Complete the natural membrane and bending matrices for four measured broad-shoulder fields."""
import json
import time
from copy import copy

import numpy as np
from amplitude_outer_actual_L2_to_L3_radial_border_4f20805d import (
    columns, sweeps, radial, RemainingRule, local_material_tangent, require, atomic_json, E, NU
)


def enlarged(a,bank,model,Hm,Hb,ident):
    kept=model.parent_indices
    cut=model.parent.basis.shape[1]
    add=np.arange(model.basis.size).reshape(model.basis.shape)[:,cut:,:].ravel()
    require(len(kept)==3447 and cut==104 and len(add)==264 and model.size==3711 and
        np.array_equal(np.sort(np.r_[kept,add]),np.arange(model.size)), 'Wrong radial embedding')
    saved=sweeps.take_metric(a.out,ident,model.size)
    if saved is not None:
        return saved
    old={'direct':Hm} if Hb is None else {'membrane':Hm,'bending':Hb}
    effects={'direct':(model.Cm,model.Cb),'membrane':(E/(2*(1-NU**2)),0.),'bending':(0.,E/(24*(1-NU**2)))}
    cache=a.out/'natural_border'/ident;cache.mkdir(parents=True,exist_ok=True)
    pointer=cache/'cursor.json'
    cols={k:np.zeros((model.size,len(add))) for k in old}
    totals={k:np.zeros(model.size) for k in old}
    worst={k:0. for k in old};skews={k:0. for k in old}
    start=0;previous=None
    if pointer.is_file():
        previous=json.loads(pointer.read_bytes())
        f=cache/previous['file']
        start=previous['done']
        require(previous['identity']==ident and 0<start<=328 and radial.sha(f)==previous['sha256'] and
                previous['file']==f'border_{start}.npz','Different local-metric checkpoint')
        with np.load(f,allow_pickle=False) as z:
            for k in old:
                for key,arr in [(k,cols[k]),(k+'_total',totals[k])]:
                    require(z[key].shape==arr.shape and np.isfinite(z[key]).all(),'Invalid saved border')
                    arr[:]=z[key]
        worst,skews=previous['maximum_action_error'],previous['skew_sum']
    p=np.sin(.63*np.arange(1,model.size+1));p/=np.linalg.norm(p)
    w=np.zeros(model.size);w[add]=np.cos(.41*np.arange(1,len(add)+1));w/=np.linalg.norm(w)
    zero=np.zeros(model.size)
    q=radial.SplitQuadrature(model,RemainingRule(bank.rule,start),False) if start else bank
    done=start
    if done<328:
        for b,_,_ in q.blocks():
            done+=1
            for k in old:
                physical=copy(b);physical.Cm,physical.Cb=effects[k]
                op=physical.hessian_action(zero)
                ap,aw=op(p),op(w)
                tangent=local_material_tangent(physical,zero)
                left=columns(physical,tangent,cut,add)
                right=columns(physical,tangent.swapaxes(-1,-2),cut,add)
                lerr=np.linalg.norm(left@w[add]-aw)/max(1.,np.linalg.norm(aw))
                rerr=np.linalg.norm(right.T@p-ap[add])/max(1.,np.linalg.norm(ap[add]))
                require(max(lerr,rerr)<=2e-8,'Analytic local rectangle disagrees with source tangent actions')
                worst[k]=float(max(worst[k],lerr,rerr))
                skews[k]+=float(np.linalg.norm(left-right))
                cols[k]+=.5*(left+right);totals[k]+=ap
            if done%24==0 or done==328 or time.monotonic()>=a.deadline:
                dest=cache/f'border_{done}.npz'
                sweeps.write_npz(dest,**cols,**{k+'_total':v for k,v in totals.items()})
                rec=dict(identity=ident,done=done,file=dest.name,sha256=radial.sha(dest),
                         maximum_action_error=worst,skew_sum=skews)
                atomic_json(pointer,rec)
                if previous and previous['file']!=dest.name:(cache/previous['file']).unlink(missing_ok=True)
                previous=rec
                if done<328 and time.monotonic()>=a.deadline:raise TimeoutError('Saved radial metric component prefix')
    require(done==328,'Incomplete source metric')
    out={};errors={}
    for k,Hsmall in old.items():
        H=np.empty((model.size,model.size))
        H[np.ix_(kept,kept)]=Hsmall
        H[:,add]=cols[k];H[add,:]=cols[k].T
        nn=cols[k][add]
        H[np.ix_(add,add)]=.5*(nn+nn.T)
        check=float(np.linalg.norm(H@p-totals[k])/max(1.,np.linalg.norm(totals[k])))
        require(np.array_equal(H,H.T) and check<=2e-8 and skews[k]/max(1.,np.linalg.norm(H))<=1e-7,
                'Full local natural metric does not reproduce a complete independent physical action')
        out[k]=H;errors[k]=check
    audit=dict(source_blocks=328,restored_blocks=start,source_rule=bank.rule.meta,old_dimension=len(kept),
        exact_old_matrix_sha256={k:radial.digest(v) for k,v in old.items()},new_columns=len(add),
        component_sha256={k:radial.digest(v) for k,v in out.items()},maximum_block_action_relative=worst,
        complete_action_relative=errors,natural_reference_only=True)
    sweeps.retain_metric(a.out,ident,out,audit)
    return out,audit
