"""Read the missing azimuths of a registered 256-point material orbit and combine its two first variations."""
from copy import copy
import hashlib
import json
from pathlib import Path
import shutil
import time
import numpy as np

import amplitude_nested_spectrum_4f20805d as archive
import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_blocks_4f20805d as blocks

PHASE='angular_half_first_variation'
PEAKS=('mid_abs','exterior_abs','interior_abs')
ENERGIES=('energy_J','membrane_J','bending_J')


def require(test,reason):
    if not test:
        raise ValueError(reason)


def half_rule(rule):
    """Input q, w and the even angular orbit must already equal the signed original source rule."""
    m=rule.meta
    require(m['order']==5 and m['nt']==128 and m['cap_panels']==32 and not m.get('uniform_256_subset'),
            'Expected the original source G5 radial rule and 128 azimuths')
    all_u=np.arange(256)*2*np.pi/256
    require(np.array_equal(rule.u,all_u[::2]) and radial.digest(rule.u)==m['u_sha256'] and
            radial.digest(rule.wu)==m['angular_weights_sha256'] and np.array_equal(rule.wu,np.full(128,2*np.pi/128)) and
            abs(float(np.sum(rule.wu))-2*np.pi)<=32*np.finfo(float).eps and
            np.array_equal(rule.wu*.5,np.full(128,2*np.pi/256)),
            'The original 128 uniformly weighted angles do not coincide with the even 256 angles')
    for chart in ('shoulder','cap'):
        q,w=rule.axes[chart];source=m['axes'][chart]
        require(len(q)==len(w)==source['nodes'] and radial.digest(q)==source['q_sha256'] and
                radial.digest(w)==source['weights_sha256'],'Changed signed meridian material coordinates '+chart)
    odd=copy(rule)
    odd.u=all_u[1::2].copy()
    odd.meta=dict(m,u_sha256=radial.digest(odd.u),uniform_256_subset='odd')
    return odd


def restore_half(a,folder,producer,tmp):
    """Import the active content-addressed numeric bank for this relative output directory."""
    if not producer:
        return []
    run,att,case,_,_=producer.split('/')
    manifest_path=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    manifest=json.loads(manifest_path.read_bytes())
    prefix=folder.relative_to(a.out)
    suffix='/states/blocks/'+PHASE+'/index.json'
    expected=(str(prefix)+'/' if prefix!=Path('.') else '')+'bank-'
    names=[n for n in manifest['outputs'] if n.startswith(expected) and n.endswith(suffix) and
           '/' not in n[len(expected):-len(suffix)]]
    if not names:
        return []
    root,proof=archive.fetch_members(a,producer,names,tmp)
    members=set(names)
    for name in names:
        info=json.loads((root/name).read_bytes())
        require(info['phase']==PHASE and 0<=info['completed']<=info['total']==556 and
                manifest['outputs'][name]['sha256']==proof['members'][name],'Wrong odd-orbit prefix')
        for pieces in info['members'].values():
            for v in pieces:
                require(v['file']==v['sha256']+'.npz','Invalid numeric odd-orbit member')
                members.add(str(Path(name).parent/v['file']))
    extra=sorted(members-set(names))
    if extra:
        archive.fetch_members(a,producer,extra,tmp)
    for n in sorted(members):
        path=a.out/n;path.parent.mkdir(parents=True,exist_ok=True)
        if path.exists():
            require(radial.sha(path)==manifest['outputs'][n]['sha256'],'Different local angular prefix')
        else:
            shutil.copy2(root/n,path)
    return [dict(path=n,sha256=proof['members'][n],source=producer) for n in names]


def read_half(a,folder,model,x,rule,identity,include_bend_gradient=False):
    """Use one genuine odd orbit. The complete force is in the original physical coefficient order."""
    require(x.shape==(model.size,) and np.isfinite(x).all() and model.h>0,'Wrong physical coordinates or thickness')
    odd=half_rule(rule)
    field=radial.digest(x)
    spec=dict(source_identity=identity,entry_sha256=radial.sha(Path(__file__)),physical_field_sha256=field,
        thickness_mm=float(model.h),coordinates=len(x),include_bending_first_variation=bool(include_bend_gradient),
        original_rule=rule.meta,odd_rule=odd.meta)
    sig=hashlib.sha256(json.dumps(spec,sort_keys=True).encode()).hexdigest()
    base=folder/('bank-'+sig)
    q=radial.SplitQuadrature(model,odd,False)
    q.fold_output=base;q.fold_external={};q.fold_coverage={};q.fold_skipped_indices=[];q.fold_cost_log=[]
    q.fold_source_contract=spec
    acc=dict(gradient=np.zeros_like(x),energy_Nmm=np.zeros(3),peak_abs=np.zeros(3),min_area=np.array([np.inf]))
    if include_bend_gradient:
        acc['gradient_bend']=np.zeros_like(x)
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Odd material angle read stopped at its saved source-block prefix')
    def update(state,b,j0,sign,i):
        view=copy(b)
        y=view.jets(x)
        data=view.forms_at(y)
        _,jac,eps,curv=data
        view.jets=lambda _:y
        view.forms_at=lambda _:data
        total,g=view.energy_gradient(x)
        em=float(view.s.invariant(eps,view.Cm)[0].sum())
        if include_bend_gradient:
            bend=copy(view);bend.Cm=0.
            eb,gb=bend.energy_gradient(x)
            state['gradient_bend']+=gb
        else:
            eb=float(view.s.invariant(curv,view.Cb)[0].sum())
        state['gradient']+=g
        state['energy_Nmm']+=np.array([total,em,eb])
        state['min_area'][0]=min(state['min_area'][0],float(np.min(jac/j0)))
        for k,e in enumerate((eps,eps-sign*view.h*curv/2,eps+sign*view.h*curv/2)):
            u,v,w=e
            mean=.5*(view.s.ai[0]*u+2*view.s.ai[1]*v+view.s.ai[2]*w)
            radius=np.sqrt(np.maximum(0.,mean**2-view.s.detai*(u*w-v*v)))
            state['peak_abs'][k]=max(state['peak_abs'][k],float(np.max(abs(mean)+radius)))
    result,total=blocks.tiles(q,PHASE,x,(),acc,guard,update)
    require(total==556 and all(np.isfinite(v).all() for v in result.values()),'Incomplete or nonfinite odd orbit')
    et,em,eb=result['energy_Nmm']/1000.
    obs=dict(energy_J=float(em+eb),membrane_J=float(em),bending_J=float(eb),min_area_ratio=float(result['min_area'][0]))
    obs.update({k:float(v) for k,v in zip(PEAKS,result['peak_abs'],strict=True)})
    obs['surface_abs']=max(obs['exterior_abs'],obs['interior_abs'])
    require(obs['min_area_ratio']>0,'Nonpositive material area on the actual odd orbit')
    index=base/'states'/'blocks'/PHASE/'index.json'
    receipt=dict(q.fold_coverage[PHASE],physical_field_sha256=field,source_identity=identity,dimension=len(x),
        operator_energy_minus_positive_components_J=float(et-em-eb),
        index=str(index.relative_to(a.out)),original_u_sha256=rule.meta['u_sha256'],odd_u_sha256=odd.meta['u_sha256'],
        paired_256_u_sha256=radial.digest(np.arange(256)*2*np.pi/256),angular_weight_per_half=2*np.pi/128,
        numerical_force_sha256=radial.digest(result['gradient']),numerical_bending_force_sha256=(
            radial.digest(result['gradient_bend']) if include_bend_gradient else None))
    radial.save(base/'finished.json',dict(observables=obs,block_receipt=receipt))
    return dict(gradient=result['gradient'],gradient_bend=result.get('gradient_bend'),observables=obs,block_receipt=receipt)


def combine(even,odd):
    g0,g1=even['gradient'],odd['gradient']
    require(g0.shape==g1.shape and np.isfinite(g0).all() and np.isfinite(g1).all(),'Unequal angular first-variation spaces')
    b0,b1=even.get('gradient_bend'),odd.get('gradient_bend')
    require((b0 is None)==(b1 is None),'Different bending-component selections')
    if b0 is not None:
        require(b0.shape==b1.shape==g0.shape and np.isfinite(b0).all() and np.isfinite(b1).all(),'Wrong bending force shapes')
    a,b=even['observables'],odd['observables']
    require(all(np.isfinite([a[k],b[k]]).all() for k in (*ENERGIES,*PEAKS,'min_area_ratio')),'Invalid orbit measurements')
    obs={k:.5*(a[k]+b[k]) for k in ENERGIES}
    obs.update({k:max(a[k],b[k]) for k in PEAKS})
    obs['min_area_ratio']=min(a['min_area_ratio'],b['min_area_ratio'])
    obs['surface_abs']=max(obs['exterior_abs'],obs['interior_abs'])
    return dict(gradient=.5*(g0+g1),gradient_bend=(None if b0 is None else .5*(b0+b1)),observables=obs)
