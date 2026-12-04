"""Nested equatorial and broad shoulder directions for the actual H010 5-degree W1 state."""
from copy import copy
import json
import time

import numpy as np
from scipy.interpolate import BSpline
import amplitude_H010_registered_local_source_basis_4f20805d as carrier
from amplitude_H010_registered_local_source_basis_4f20805d import mer, angular, ORD
from amplitude_outer_actual_L2_to_L3_radial_border_4f20805d import (
    columns, sweeps, radial, RemainingRule, local_material_tangent, require, atomic_json, E, NU,
)
from fold_source_checkpoint_4f20805d import reference_probes


def build(old,x,rule,plan):
    require(old.size==2937 and old.basis.shape==(11,86,3) and len(old.basis.extra)==99 and
        old.M==5 and old.K==57 and len(x)==old.size, 'Different 5-degree W1 carrier')
    source=np.unique(np.asarray(old._geom.data['knots']))
    used=np.asarray(old.local_edges)
    chosen=[]; records=[]; functions=[]
    def register(targets):
        targets=np.asarray(targets,dtype=float)
        ids=[int(np.argmin(abs(source-abs(t)))) for t in targets]
        marks=np.sign(targets)*source[ids]
        require(np.all(np.diff(marks)>0) and np.max(abs(marks-targets))<=plan['max_knot_offset'] and
                np.any(~np.isin(marks,used)), 'Added support did not resolve distinct original source spans')
        records.append(dict(target=targets.tolist(),actual=marks.tolist(),absolute_source_indices=ids))
        chosen.extend(marks.tolist())
        functions.append(BSpline.basis_element(marks,extrapolate=False))
    for target in plan['signed_cubic_supports']:
        register(target)
    require(len(functions)==7,'Seven measured free-meridian directions required')
    sample=np.unique(np.r_[chosen,np.linspace(min(chosen),max(chosen),2001)])
    values=np.zeros((len(sample),len(functions)))
    for i,f in enumerate(functions):
        contained=(sample>=f.t[f.k])&(sample<=f.t[-f.k-1])
        values[contained,i]=f(sample[contained])
    sv=np.linalg.svd(values,compute_uv=False)
    require(sv[-1]>1e-9*sv[0] and np.max(abs(values[sample==0]))>0,
            'Scalar radial family unresolved at the material equator')
    all_edges=np.unique(np.r_[old.local_edges,chosen])
    model=copy(old)
    model.registered_cache=None
    model.local_metric_ready=False
    model.parent=old
    model.local_functions=functions
    model.local_edges=all_edges.tolist()
    model.basis=mer.augmented_basis(old.basis,old.grid,functions)
    model.size=model.basis.size+len(model.basis.extra)
    model.s=copy(old.s)
    model.s.basis,model.s.size=model.basis,model.size+2
    model.s.xrest=np.zeros(model.s.size)
    model.s._last=model._reference=None
    model.gauge=model.pose_rows(model.registration_weights,model.grid.yr[0])
    u=model.grid.u
    er=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    rows=[]
    for trig in (np.cos,np.sin):
        f=np.zeros_like(model.grid.y0[0])
        f[model.rings]=er*(2*trig(2*u)/(len(model.rings)*len(u)))[:,None]
        rows.append(model.position_adjoint(f))
    model.observables=np.asarray(rows)
    n=old.basis.shape[1]
    model.parent_indices=np.r_[np.arange(model.basis.size).reshape(model.basis.shape)[:,:n,:].ravel(),
                               np.arange(model.basis.size,model.size)]
    require(len(functions)==7 and model.size==3168 and len(model.parent_indices)==old.size and
            all(np.array_equal(a,b[:,:,:n]) for a,b in zip(old.basis.B,model.basis.B,strict=True)) and
            np.allclose(old.gauge,model.gauge[:,model.parent_indices],atol=2e-13,rtol=2e-12) and
            np.allclose(old.observables,model.observables[:,model.parent_indices],atol=2e-13,rtol=2e-12),
            'An original physical direction or material/body control changed')

    shell=model; edges=np.unique(np.abs(chosen))
    y=np.zeros(shell.size);y[shell.parent_indices]=x
    require(np.array_equal(y[shell.parent_indices],x) and
            all(left is right for left,right in zip(old.basis.extra,shell.basis.extra,strict=True)),
            'Nonzero original material coordinates changed')
    diff=np.zeros(6);norm=np.ones(6)
    nfun=len(shell.local_functions)
    err=np.zeros((6,11,nfun));size=np.ones_like(err)
    def verify(basis,grid):
        independent=angular.spline_jets(grid,shell.local_functions)
        for column in range(11):
            m=(column+1)//2
            a=m*grid.u
            trig=((np.ones_like(a),np.zeros_like(a),np.zeros_like(a)) if column==0 else
                  (np.cos(a),-m*np.sin(a),-m*m*np.cos(a)) if column%2 else
                  (np.sin(a),m*np.cos(a),-m*m*np.sin(a)))
            for k,(dr,du) in enumerate(ORD):
                actual=basis.B[dr][:,column,old.basis.shape[1]:]
                want=independent[dr]
                az=max(abs(basis.H[du][:,column]-trig[du]))
                delta=np.max(abs(actual-want),axis=0)*max(abs(basis.H[du][:,column]))+az*np.max(abs(want),axis=0)
                err[k,column]=np.maximum(err[k,column],delta)
                size[k,column]=np.maximum(size[k,column],np.max(abs(want),axis=0)*max(abs(trig[du])))
    def equal_jets(a,b):
        nonlocal diff,norm
        diff=np.maximum(diff,np.max(abs(a-b),axis=(1,2,3)))
        norm=np.maximum(norm,np.max(abs(a),axis=(1,2,3)))
    verify(shell.basis,shell.grid)
    equal_jets(old.jets(x),shell.jets(y))
    adj=0.
    rng=np.random.default_rng(201056)
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            qq=rule.axes[chart][0]
            if chart=='shoulder':
                where=np.clip(np.searchsorted(qq,edges),0,len(qq)-1)
                q=np.unique(np.r_[0.,old.grid.q[old.rings],qq[where],qq[np.maximum(0,where-1)],qq[::397]])
            else:q=qq[::19]
            u=rule.u[[0,1,13,51,116,193,254]]+.423*np.pi/256
            for start in range(0,len(q),8):
                axis=q[start:start+8]
                a=old.sample(chart,axis,u,side);b=shell.sample(chart,axis,u,side)
                equal_jets(a.jets(x),b.jets(y));verify(b.basis,b.grid)
                v=rng.normal(size=shell.size)
                applied=b.basis.apply(v);f=rng.normal(size=applied.shape)
                lhs=float(b.jet_adjoint(f)@v);rhs=float(np.vdot(f,applied))
                adj=max(adj,abs(lhs-rhs)/max(1.,abs(lhs),abs(rhs)))
    oldoff,oldrows=old.projected_equator(np.deg2rad(5.))
    off,rows=shell.projected_equator(np.deg2rad(5.))
    cs=off+rows@y
    require(max(diff/norm)<=1e-9 and np.max(err/size)<=1e-7 and adj<=1e-8 and
            max(abs(cs-oldoff-oldrows@x))<=1e-9 and max(abs(shell.gauge@y-old.gauge@x))<=1e-8,
            'Physical parent, independent new cubic six-jets, controls or adjoint changed')
    return shell,y,dict(parent_dimension=old.size,new_dimension=shell.size,added_dof=231,
            retained_meridional_columns=86,added_cubic_directions=len(functions),
            signed_source_supports=records,scalar_singular_values=sv.tolist(),
            actual_ring_q=old.grid.q[old.rings].tolist(),retained_indices_sha256=radial.digest(shell.parent_indices),
            embedded_x_sha256=radial.digest(y),sampled_six_jet_relative=(diff/norm).tolist(),
            independent_new_six_jet_relative=np.max(err/size,axis=(1,2)).tolist(),adjoint_error=adj,
            old_and_new_C_S_mm=[(oldoff+oldrows@x).tolist(),cs.tolist()])

def enlarged(a,bank,model,Hm,ident):
    kept=model.parent_indices
    cut=model.parent.basis.shape[1]
    add=np.arange(model.basis.size).reshape(model.basis.shape)[:,cut:,:].ravel()
    require(len(kept)==2937 and cut==86 and len(add)==231 and model.size==3168 and
        np.array_equal(np.sort(np.r_[kept,add]),np.arange(model.size)), 'Wrong radial embedding')
    saved=sweeps.take_metric(a.out,ident,model.size)
    if saved is not None:
        return saved
    old={'direct':Hm}
    effects={'direct':(model.Cm,model.Cb),'membrane':(E/(2*(1-NU**2)),0.),'bending':(0.,E/(24*(1-NU**2)))}
    cache=a.out/'natural_border'/ident;cache.mkdir(parents=True,exist_ok=True)
    pointer=cache/'cursor.json'
    cols={k:np.zeros((model.size,len(add))) for k in old}
    probes=reference_probes(model.size)
    totals={k:np.zeros_like(probes) for k in old}
    worst={k:0. for k in old};skews={k:0. for k in old}
    start=0;previous=None
    if pointer.is_file():
        previous=json.loads(pointer.read_bytes())
        f=cache/previous['file']
        start=previous['done']
        require(previous['identity']==ident and 0<start<=654 and radial.sha(f)==previous['sha256'] and
                previous['file']==f'border_{start}.npz','Different local-metric checkpoint')
        with np.load(f,allow_pickle=False) as z:
            for k in old:
                for key,arr in [(k,cols[k]),(k+'_total',totals[k])]:
                    require(z[key].shape==arr.shape and np.isfinite(z[key]).all(),'Invalid saved border')
                    arr[:]=z[key]
        worst,skews=previous['maximum_action_error'],previous['skew_sum']
    p=probes[:,0]
    w=np.zeros(model.size);w[add]=np.cos(.41*np.arange(1,len(add)+1));w/=np.linalg.norm(w)
    zero=np.zeros(model.size)
    q=radial.SplitQuadrature(model,RemainingRule(bank.rule,start),False) if start else bank
    done=start
    if done<654:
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
                cols[k]+=.5*(left+right)
                totals[k][:,0]+=ap
                for i in range(1,probes.shape[1]):totals[k][:,i]+=op(probes[:,i])
            if done%24==0 or done==654 or time.monotonic()>=a.deadline:
                dest=cache/f'border_{done}.npz'
                sweeps.write_npz(dest,**cols,**{k+'_total':v for k,v in totals.items()})
                rec=dict(identity=ident,done=done,file=dest.name,sha256=radial.sha(dest),
                         maximum_action_error=worst,skew_sum=skews)
                atomic_json(pointer,rec)
                if previous and previous['file']!=dest.name:(cache/previous['file']).unlink(missing_ok=True)
                previous=rec
                if done<654 and time.monotonic()>=a.deadline:raise TimeoutError('Saved radial metric component prefix')
    require(done==654,'Incomplete source metric')
    out={};errors={}
    for k,Hsmall in old.items():
        H=np.empty((model.size,model.size))
        H[np.ix_(kept,kept)]=Hsmall
        H[:,add]=cols[k];H[add,:]=cols[k].T
        nn=cols[k][add]
        H[np.ix_(add,add)]=.5*(nn+nn.T)
        per_probe=np.linalg.norm(H@probes-totals[k],axis=0)/np.maximum(1.,np.linalg.norm(totals[k],axis=0))
        check=float(max(per_probe))
        require(np.array_equal(H,H.T) and check<=2e-8 and skews[k]/max(1.,np.linalg.norm(H))<=1e-7,
                'Full local natural metric does not reproduce a complete independent physical action')
        out[k]=H;errors[k]=per_probe.tolist()
    audit=dict(source_blocks=654,restored_blocks=start,source_rule=bank.rule.meta,old_dimension=len(kept),
        exact_old_matrix_sha256={k:radial.digest(v) for k,v in old.items()},new_columns=len(add),
        component_sha256={k:radial.digest(v) for k,v in out.items()},maximum_block_action_relative=worst,
        complete_action_relative=errors,natural_reference_only=True)
    sweeps.retain_metric(a.out,ident,out,audit)
    return out,audit
