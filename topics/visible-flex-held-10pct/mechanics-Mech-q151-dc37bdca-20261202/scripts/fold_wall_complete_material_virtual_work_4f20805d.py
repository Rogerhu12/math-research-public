"""Measure direct and adjoint virtual work of all 35 fixed-material phase snapshots on both saved fields."""
import json
from pathlib import Path
import time

import numpy as np

import amplitude_radial_finish_4f20805d as pieces
import fold_source_blocks_4f20805d as blocks
from q151_ritz import ORD, dot
from fold_true_material_phase_directions_4f20805d import DEGREES, require, radial


def apply_directions(basis, V):
    """All five derivative jets of the physical displacement columns, independently of the adjoint."""
    bulk=V[:basis.size].reshape((*basis.shape,V.shape[1]))
    mer=[np.einsum('rmk,mkcp->rmcp',b,bulk,optimize=True) for b in basis.B]
    coeff=V[basis.size:].T
    fields=[]
    for d,(i,j) in enumerate(ORD[1:],1):
        v=np.einsum('rmcp,um->pruc',mer[i],basis.H[j],optimize=True)
        extra=np.stack([f[d] for f in basis.extra])
        v+=(coeff@extra.reshape(extra.shape[0],-1)).reshape(v.shape)
        fields.append(v)
    return fields


def forces(block,x):
    y=block.jets(x)
    n,j,e,k=block.forms_at(y)
    wm,S=block.s.invariant(e,block.Cm); wb,B=block.s.invariant(k,block.Cb)
    p,q,r,s,t=y[1:]
    sv,bv=([v[...,None] for v in m] for m in (S,B))
    gn=bv[0]*r+2*bv[1]*s+bv[2]*t
    gc=(gn-dot(gn,n)[...,None]*n)/np.maximum(j,1e-18)[...,None]
    f=np.stack((sv[0]*p+sv[1]*q+np.cross(q,gc),sv[1]*p+sv[2]*q+np.cross(gc,p),
                bv[0]*n,2*bv[1]*n,bv[2]*n))
    return y,f,wm,wb,j


def checkpoint(path,**values):
    tmp=path.with_suffix('.part')
    with tmp.open('wb') as f:
        np.savez_compressed(f,**values)
    tmp.replace(path)


def accumulate(a,rule,model,fields,V,ok,sig):
    roles=tuple(sorted(fields))
    ntest=V.shape[1]
    trials=[j for j in (DEGREES.index(85),DEGREES.index(95),ntest-1) if ok[j]]
    steps=np.array([1e-4,-1e-4,5e-5,-5e-5])
    state=dict(energies=np.zeros((2,2)),gradient=np.zeros((2,model.size)),
               direct=np.zeros((2,ntest)),abs_work=np.zeros((2,ntest)),
               shifts=np.zeros((2,len(trials),4)),areas=np.full((2,len(trials),4),np.inf),
               base_minarea=np.full(2,np.inf))
    points=blocks.spans(rule)
    order=rule.meta['order']
    require(len(points)==(328 if order==3 else 556) and len(rule.u)==128,'Different source layout')
    folder=a.out/'work_prefixes'/sig
    folder.mkdir(parents=True,exist_ok=True)
    file=folder/f'G{order}_physical_work.npz'
    done=0
    if file.exists():
        with np.load(file,allow_pickle=False) as z:
            require(str(z['contract'])==sig and np.array_equal(z['trial_ids'],trials),'Different saved material field group')
            done=int(z['done'])
            for k,v in state.items():
                value=z[k]
                require(value.shape==v.shape and value.dtype==v.dtype and np.isfinite(value).all(),'Invalid partial '+k)
                state[k]=value.copy()
        require(0<done<=len(points),'Invalid signed source cursor')
    start=done
    for i in range(start,len(points)):
        if time.monotonic()>=a.deadline: raise TimeoutError('Saved original 64-ring joint phase-work prefix')
        chart,side,part=points[i]
        only=pieces.ChartBlock(rule,chart,side,part)
        (block,j0,_),=radial.SplitQuadrature(model,only,False).blocks()
        jets=apply_directions(block.basis,V)
        for z,role in enumerate(roles):
            x=fields[role]
            y,f,em,eb,j=forces(block,x)
            state['energies'][z]+=(em.sum(),eb.sum())
            state['base_minarea'][z]=min(state['base_minarea'][z],float(np.min(j/j0)))
            state['gradient'][z]+=block.basis.adj(f)
            for force,dv in zip(f,jets,strict=True):
                v=dv.reshape(ntest,-1); ff=force.ravel()
                state['direct'][z]+=v@ff
                state['abs_work'][z]+=np.abs(v)@np.abs(ff)
            for jcol,col in enumerate(trials):
                for istep,t in enumerate(steps):
                    moved=y.copy()
                    for n,dv in enumerate(jets,1):
                        moved[n]+=t*dv[col]
                    _,area,es,ks=block.forms_at(moved)
                    me=block.s.invariant(es,block.Cm)[0]
                    be=block.s.invariant(ks,block.Cb)[0]
                    state['shifts'][z,jcol,istep]+=(me-em).sum()+(be-eb).sum()
                    state['areas'][z,jcol,istep]=min(state['areas'][z,jcol,istep],float(np.min(area/j0)))
        if (i+1)%4==0 or i+1==len(points):
            checkpoint(file,contract=sig,done=i+1,trial_ids=np.asarray(trials,dtype=int),**state)
    return state,roles,trials,steps,dict(rule=rule.meta,blocks=len(points),restored=start,
                checkpoint=str(file.relative_to(a.out)),checkpoint_sha256=radial.sha(file))


def assess(model,old,D,ids,roots,embeds,order,V,ok,columns,acc):
    nums,roles,trials,steps,receipt=acc
    outputs={}
    for z,role in enumerate(roles):
        src=roots[role]['levels'][order]
        g=nums['gradient'][z]
        g9=g[:old.size]
        require(g.shape==(model.size,) and np.isfinite(g).all() and nums['base_minarea'][z]>0,'Invalid physical source field')
        obs=src['m']['latest_observation']
        es=nums['energies'][z]/1000
        require(all(abs(a-obs[k])<=max(2e-18,1e-7*abs(obs[k])) for a,k in zip(es,('membrane_J','bending_J'))) and
                np.max(abs(g9[ids]-src['force']))<=1e-8,'Original M7 field failed same-rule force or energy replay')
        Dforce=D.T@g9
        new_tests=[]
        for j,datum in enumerate(columns):
            direct=float(nums['direct'][z,j]); split=float(V[:,j]@g)
            leakage=datum['old_leakage_dual_weight']*np.linalg.norm(Dforce)
            summation=32*np.finfo(float).eps*(nums['abs_work'][z,j]+np.abs(V[:,j])@np.abs(g))*receipt['blocks']
            unc=float(abs(split-direct)+leakage+summation)
            entry=dict(direction=datum['direction'],natural_reference_identified=bool(ok[j]),virtual_work=direct,
                normalized=bool(ok[j]),adjoint_work=split,old_section_leakage_bound=float(leakage),
                summation_roundoff_estimate=float(summation))
            if j in trials:
                k=trials.index(j);changes=nums['shifts'][z,k];areas=nums['areas'][z,k]
                fd=(changes[::2]-changes[1::2])/(2*steps[::2])
                poses=[float(model.strains(embeds[role]+t*V[:,j])['registration_min_eigen_mm2']) for t in steps]
                controls=[(model.projected_equator(np.pi/2)[0]+model.projected_equator(np.pi/2)[1]@(
                    embeds[role]+t*V[:,j])).tolist() for t in steps]
                gauge=max(float(np.max(abs(model.gauge@(embeds[role]+t*V[:,j])))) for t in steps)
                feasible=min(poses)>0 and min(areas)>0 and gauge<1e-8 and np.max(abs(np.array(controls)-[src['m']['C_mm'],0.]))<1e-8
                unc+=float(max(abs(fd[1]-direct),abs(fd[0]-fd[1])))
                entry.update(finite_steps=steps.tolist(),energy_changes_J=(changes/1000).tolist(),
                    independent_centered_derivatives=fd.tolist(),actual_C_S_mm=controls,
                    minimum_area_ratio=areas.tolist(),pose_eigen_mm2=poses,maximum_gauge_residual=gauge,
                    finite_trials_preserved_section=bool(feasible))
            entry.update(observed_uncertainty=unc,rejects_stationarity_at_original_inner_gate=
                bool(ok[j] and abs(direct)-unc>src['m']['solver_tolerances']['inner']),
                rejects_engineering_stationarity=bool(ok[j] and abs(direct)-unc>radial.GATE))
            if j in trials and not entry['finite_trials_preserved_section']:
                entry['rejects_stationarity_at_original_inner_gate']=entry['rejects_engineering_stationarity']=False
            new_tests.append(entry)
        outputs[role]=dict(original_M7_x_sha256=src['m']['x_sha256'],x_in_test_coordinates_sha256=radial.digest(embeds[role]),
            energy_replay_J=es.tolist(),G_source_full_gradient_sha256=radial.digest(g),C_mm=src['m']['C_mm'],
            retained_M7_max_physical_force_replay=float(np.max(abs(g9[ids]-src['force']))),
            extended_M9_fixed_section_inf=float(np.max(abs(Dforce))),extended_M9_fixed_section_l2=float(np.linalg.norm(Dforce)),
            columns=new_tests,any_individual_resolved_engineering_descent=any(z['rejects_engineering_stationarity'] for z in new_tests),
            grade='A failure excludes the retained field. Small individual work does not certify joint stationarity.')
    return outputs,receipt
