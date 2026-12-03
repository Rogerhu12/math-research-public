"""Stream a shared G5 grid while preserving a separate accumulator for each physical field."""
from copy import copy
import json
import time
import numpy as np

import amplitude_H060_phase45_actual_active_correction_4f20805d as active

radial=active.radial
sweep=active.sweep
reg=sweep.registration


def recover(path,identity,dimension):
    data=dict(energy=np.zeros(2),peak=np.zeros(3),area=np.ones(1)*np.inf,gradient=np.zeros(dimension))
    moment=reg.new_moments()
    ptr=path/'cursor.json'
    if not ptr.is_file():
        return data,moment,0,None
    prev=json.loads(ptr.read_bytes())
    n=prev['blocks']
    f=path/prev['file']
    active.require(prev['contract']==identity and 0<n<=556 and f.name==f'source_block_{n}.npz' and
                   radial.sha(f)==prev['sha256'],'Changed physical G5 field prefix')
    with np.load(f,allow_pickle=False) as z:
        for k,v in data.items():
            src=z[k]
            active.require(src.shape==v.shape and src.dtype==v.dtype and np.isfinite(src).all(),'Invalid source tensor')
            v[:]=src
        active.require(z['moments'].shape==(1,27),'Wrong Kabsch moment shape')
        moment=reg.restored(z['moments'][0])
        active.require(moment.blocks==n,'Invalid B-registration coverage')
    return data,moment,n,prev


def fields(a,shell,rule,origin,remaining):
    """Completed fields require zero new source blocks even if the neighboring histories change."""
    xmap={s['field']['x_sha256']:s['x'] for s in remaining.values()}
    if not xmap:
        return {}
    root=a.out/'G5'
    root.mkdir(parents=True,exist_ok=True)
    identity=active.nested.signature(dict(origin=origin,rule=rule.meta,layout=sweep.bank.layout(shell),h_mm=shell.h))
    active.require(rule.meta['order']==5 and rule.meta['nt']==128 and rule.meta['cap_panels']==32,
                   'Wrong independently integrated fine rule')
    dirs={}
    states={}
    for key,x in xmap.items():
        active.require(radial.digest(x)==key,'Changed requested field')
        sig=active.nested.signature(dict(identity=identity,x=key))
        directory=root/sig
        directory.mkdir(exist_ok=True)
        data,mom,start,prev=recover(directory,sig,shell.size)
        dirs[key]=(directory,sig)
        states[key]=dict(data=data,mom=mom,n=start,prev=prev,initial=start)
    first=min(s['n'] for s in states.values())
    if first<556:
        # Calibrate both implementations on one real field for this material and quadrature.
        probe=min(xmap)
        calibration=root/'calibration'/identity
        calibration.mkdir(parents=True,exist_ok=True)
        sweep.bank.calibrate(calibration,shell,rule,identity,{probe:xmap[probe]},{probe:[shell.h]})
        reader=radial.SplitQuadrature(shell,sweep.bank.RemainingRule(rule,first),False)
        for index,(block,jac,sign) in enumerate(reader.blocks(),first+1):
            B=reg.reference_B(block,verify=index in (1,556))
            updated=[]
            for key,x in xmap.items():
                s=states[key]
                if index<=s['n']:
                    continue
                active.require(index==s['n']+1,'Nonconsecutive fine source blocks')
                y=block.jets(x)
                view=copy(block)
                view.jets=lambda _,value=y:value
                _,energy,pk,area,g=next(sweep.bank.coefficients(view,x,[shell.h],jac,sign))
                d=s['data']
                d['energy']+=energy
                d['peak'][:]=np.maximum(d['peak'],pk)
                d['area'][0]=min(d['area'][0],area)
                d['gradient']+=g
                reg.update(s['mom'],B,y[0],block.s.weights)
                s['n']=index
                updated.append(key)
            timed=time.monotonic()>=a.deadline
            if index%8==0 or index==556 or timed:
                for key in updated:
                    s=states[key]
                    folder,sig=dirs[key]
                    s['prev']=sweep.save_cursor(folder,sig,index,s['data'],[s['mom']],s['prev'])
                if timed and index<556:
                    raise TimeoutError('Each active fine-field prefix was saved on its last actual source block')
    outputs={}
    for key,s in states.items():
        active.require(s['n']==556 and s['mom'].blocks==556,'Missing actual G5 coverage')
        d=s['data']
        em,eb=map(float,d['energy'])
        mid,ex,inside=map(float,d['peak'])
        outputs[key]=dict(gradient=d['gradient'],observables=dict(membrane_J=em,bending_J=eb,total_J=em+eb,
            quadrature_mid_abs=mid,quadrature_exterior_abs=ex,quadrature_interior_abs=inside,
            maximum_surface_abs=max(ex,inside),min_area_ratio=float(d['area'][0]),**s['mom'].result()),
            readback=dict(verified_blocks=556,reused_blocks=s['initial'],new_blocks=556-s['initial'],
                          accumulator=dirs[key][1]))
    return outputs
