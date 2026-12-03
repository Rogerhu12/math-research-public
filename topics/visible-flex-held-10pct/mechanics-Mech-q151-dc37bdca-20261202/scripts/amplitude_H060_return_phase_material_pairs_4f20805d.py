"""Evaluate return equilibria and their registered separation from signed outward fields on shared G5 material blocks."""
from copy import copy
import json
import time
import numpy as np
import amplitude_H060_fixed_zero_meeting_fields_4f20805d as terminal

active=terminal.active
radial=terminal.radial
reg=terminal.reg
require=terminal.require


def process(a,model,rule,contract,groups):
    numeric=active.nested.signature(dict(rule=rule.meta,geometry=active.sweep.bank.layout(model),origin=contract))
    states={}
    xs={}
    exact={}
    for name,v in groups.items():
        keys=[]
        for x in (v['opposite'],v['x'],v['previous']):
            key=radial.digest(x)
            xs[key]=x
            keys.append(key)
        energetic=v['existing_fine'] is None
        sig=active.nested.signature(dict(source=numeric,pair=keys,integrate=energetic,name=name))
        path=a.out/'G5'/sig
        path.mkdir(parents=True,exist_ok=True)
        d=dict(maximum=np.zeros((2,6)),maximum_position=np.zeros(2))
        if energetic:
            d.update(energy=np.zeros(2),g=np.zeros(model.size),peak=np.zeros(3),area=np.full(1,np.inf))
        moments=[reg.new_moments() for _ in range(3)]
        done=0
        prev=None
        ptr=path/'cursor.json'
        if ptr.exists():
            prev=json.loads(ptr.read_bytes())
            done=prev['blocks']
            f=path/prev['file']
            require(prev['contract']==sig and f.name==f'source_block_{done}.npz' and radial.sha(f)==prev['sha256']
                    and 0<done<=556,'Wrong return-pair prefix')
            with np.load(f,allow_pickle=False) as z:
                for k,t in d.items():
                    require(t.shape==z[k].shape and np.isfinite(z[k]).all(),'Invalid shape, force or energy prefix')
                    t[:]=z[k]
                moments=[reg.restored(m) for m in z['moments']]
                require(len(moments)==3 and all(m.blocks==done for m in moments),'Invalid registered history prefix')
        states[name]=dict(sig=sig,path=path,d=d,m=moments,done=done,prev=prev,keys=keys,energetic=energetic)
    for name,v in groups.items():
        if v['existing_fine'] is not None:
            exact[name]=v['existing_fine']
    start=min(v['done'] for v in states.values())
    if start<556:
        todo=[n for n,z in states.items() if z['energetic']]
        if todo:
            key=states[todo[0]]['keys'][1]
            setup=a.out/'G5'/'calibration'/numeric
            setup.mkdir(parents=True,exist_ok=True)
            active.sweep.bank.calibrate(setup,model,rule,numeric,{key:xs[key]},{key:[model.h]})
        seq=radial.SplitQuadrature(model,active.sweep.bank.RemainingRule(rule,start),False).blocks()
        for n,(b,j0,sign) in enumerate(seq,start+1):
            B=reg.reference_B(b,verify=n in (1,556))
            ys={}
            for v in states.values():
                if v['done']>=n:continue
                require(n==v['done']+1,'Nonconsecutive return-field material spans')
                for key in v['keys']:
                    if key not in ys:ys[key]=b.jets(xs[key])
                o,z,prior=(ys[k] for k in v['keys'])
                d=v['d']
                for i,ref in enumerate((o,prior)):
                    delta=z-ref
                    d['maximum'][i]=np.maximum(d['maximum'][i],np.max(abs(delta),axis=(1,2,3)))
                    d['maximum_position'][i]=max(d['maximum_position'][i],float(np.max(np.linalg.norm(delta[0],axis=-1))))
                    reg.update(v['m'][i],ref[0],z[0],b.s.weights)
                reg.update(v['m'][2],B,z[0],b.s.weights)
                if v['energetic']:
                    view=copy(b);view.jets=lambda _,j=z:j
                    _,e,pk,ratio,g=next(active.sweep.bank.coefficients(view,xs[v['keys'][1]],[model.h],j0,sign))
                    d['energy']+=e;d['g']+=g;d['peak'][:]=np.maximum(d['peak'],pk);d['area'][0]=min(d['area'][0],ratio)
                v['done']=n
            expired=time.monotonic()>=a.deadline
            if n%8==0 or n==556 or expired:
                for v in states.values():
                    if v['done']==n and (not v['prev'] or v['prev']['blocks']!=n):
                        v['prev']=active.sweep.save_cursor(v['path'],v['sig'],n,v['d'],v['m'],v['prev'])
            if expired and n<556:raise TimeoutError('Saved the signed return fields and registered pair moments')
    output={}
    for name,v in states.items():
        require(v['done']==556 and all(m.blocks==556 for m in v['m']),'Incomplete return-field material surface')
        d=v['d']
        shapes={}
        for i,k in enumerate(('versus_outgoing','versus_incoming')):
            r=v['m'][i].result()
            shapes[k]=dict(registered_RMS_mm=r['B_registered_rms_mm'],direct_RMS_mm=r['B_unregistered_rms_mm'],
                area_A_mm2=r['B_registration_area_A_mm2'],six_jet_max_abs=d['maximum'][i].tolist(),
                max_direct_position_mm=float(d['maximum_position'][i]))
        if name in exact:
            fine=exact[name]
        else:
            em,eb=map(float,d['energy']);m,ex,inside=map(float,d['peak'])
            fine=dict(g=d['g'],obs=dict(membrane_J=em,bending_J=eb,total_J=em+eb,quadrature_mid_abs=m,
                quadrature_exterior_abs=ex,quadrature_interior_abs=inside,maximum_surface_abs=max(ex,inside),
                min_area_ratio=float(d['area'][0]),**v['m'][2].result()))
        output[name]=dict(fine=fine,shapes=shapes,original_fine_reused=name in exact)
    return output
