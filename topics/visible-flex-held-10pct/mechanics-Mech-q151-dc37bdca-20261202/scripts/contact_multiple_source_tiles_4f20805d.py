"""Evaluate multiple genuine states with one source-geometry construction per streamed radial tile."""
from copy import copy
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace

import numpy as np


def _raw(x):
    return hashlib.sha256(np.ascontiguousarray(x).tobytes()).hexdigest()


def _atomic_state(path,meta,values):
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as stream:
        p=Path(stream.name)
        np.savez_compressed(stream,metadata=json.dumps(meta,sort_keys=True),**values)
        stream.flush();os.fsync(stream.fileno())
    p.replace(path)


def evaluate_many(rule,states,identity,checkpoint=None,restore=None,save_every=64):
    """Return each state's original Koiter energy, coefficient gradient and six extrema.

    Callers provide the existing StreamedShell, immutable state vectors and a physical
    source identity. The affine factors of each material tile are constructed once
    even when no disk factor cache is requested. Each elastic response is computed
    independently by the frozen scalar StreamedShell.evaluate implementation.
    """
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_dense_seed_residual_4f20805d import elastic,matrix
    names=list(states)
    if not names or save_every<1 or any(states[k].shape!=(rule.size,) or not np.isfinite(states[k]).all() for k in names):
        raise ValueError('Need named finite state vectors in the same displacement chart')
    arithmetic=Path(__file__).with_name('contact_parent_stream_rule_4f20805d.py')
    run=dict(schema='q151-held-many-source-tiles-v1',source=identity,scalar_implementation_sha256=hashlib.sha256(arithmetic.read_bytes()).hexdigest(),
             stream_implementation_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             rule=rule.rule,names=names,state_raw_sha256={k:_raw(states[k]) for k in names},
             tile_count=len(rule.schedule),tile_rings=[len(rule.schedule[0][2]),len(rule.schedule[-1][2])])
    n=len(names)
    s={'energy_Nmm':np.zeros((n,2)), 'gradient':np.zeros((n,rule.size)), 'min_area':np.full(n,np.inf),
       'extrema':np.empty((n,3,2))}
    s['extrema'][:,:,0]=np.inf
    s['extrema'][:,:,1]=-np.inf
    begin=0
    checked={}
    if restore:
        with np.load(restore,allow_pickle=False) as f:
            meta=json.loads(f['metadata'].item())
            if meta['identity']!=run or not 0<=meta['done']<=len(rule.schedule):
                raise ValueError('Different source, rule, tile layout or physical coefficient states')
            for key,a in s.items():
                if f[key].shape!=a.shape or _raw(f[key])!=meta['payload'][key]:
                    raise ValueError('Partial source integration payload differs '+key)
                s[key]=f[key].copy()
            begin=meta['done'];checked=meta['explicit_checks']
    target={}
    groups={}
    for i,(chart,side,_,_) in enumerate(rule.schedule):
        groups.setdefault((chart,side),[]).append(i)
    for (chart,side),indices in groups.items():
        target[indices[len(indices)//2]]=chart+str(side)
    start=time.monotonic()
    built=0
    for i in range(begin,len(rule.schedule)):
        rule.guard()
        block,ref_area=rule.block(i)
        built+=1
        one=SimpleNamespace(size=rule.size,schedule=[rule.schedule[i]],guard=rule.guard,calls=0,total_seconds=0.,
                            block=lambda _,b=block,j=ref_area:(copy(b),j))
        explicit=cart=None
        if i in target:
            explicit=block if rule.en is None else rule.explicit_block(i)[0]
            cart=matrix(explicit)
        for j,k in enumerate(names):
            x=states[k]
            _,g,info=StreamedShell.evaluate(one,x)
            s['gradient'][j]+=g
            measured=np.array([info['membrane_J'],info['bending_J']])*1000
            s['energy_Nmm'][j]+=measured
            s['min_area'][j]=min(s['min_area'][j],info['min_area_ratio'])
            for face,label in enumerate(('middle','exterior','interior')):
                s['extrema'][j,face,0]=min(s['extrema'][j,face,0],info['quadrature_strain_extrema'][label+'_min'])
                s['extrema'][j,face,1]=max(s['extrema'][j,face,1],info['quadrature_strain_extrema'][label+'_max'])
            if cart is not None:
                u,dg=elastic(explicit.grid.y0,cart,x,explicit.s.weights,explicit.Cm,explicit.Cb)
                ae=float(np.max(abs(measured-u)))
                ag=float(np.linalg.norm(g-dg))
                rg=ag/max(float(np.linalg.norm(dg)),np.finfo(float).tiny)
                if ae>1.e-7+1.e-7*max(abs(u)) or (rg>1.e-7 and ag>1.e-11):
                    raise ValueError('The independent Cartesian block disagrees at '+target[i]+'/'+k)
                checked.setdefault(target[i],{})[k]=dict(energy_component_error_Nmm=ae,gradient_l2_abs=ag,gradient_relative=rg)
        if checkpoint is not None and ((i+1)%save_every==0 or i+1==len(rule.schedule)):
            _atomic_state(checkpoint,dict(identity=run,done=i+1,explicit_checks=checked,
                          payload={k:_raw(v) for k,v in s.items()}),s)
    if any(set(checked.get(v,{}))!=set(names) for v in target.values()):
        raise ValueError('Missing actual-field Cartesian checks on a material chart/hemisphere')
    results={}
    for j,k in enumerate(names):
        um,ub=s['energy_Nmm'][j]
        info=dict(membrane_J=float(um/1000),bending_J=float(ub/1000),shell_J=float((um+ub)/1000),
                  min_area_ratio=float(s['min_area'][j]),quadrature_strain_extrema={})
        for m,label in enumerate(('middle','exterior','interior')):
            info['quadrature_strain_extrema'][label+'_min']=float(s['extrema'][j,m,0])
            info['quadrature_strain_extrema'][label+'_max']=float(s['extrema'][j,m,1])
        results[k]=(um+ub,s['gradient'][j].copy(),info)
    return results,dict(identity=run,restored_tiles=begin,new_geometry_tiles=built,source_states=n,
                        elapsed_seconds=time.monotonic()-start,explicit_checks=checked)
