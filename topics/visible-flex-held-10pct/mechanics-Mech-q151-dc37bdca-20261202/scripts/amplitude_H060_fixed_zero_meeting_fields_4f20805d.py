"""Read signed common-zero data and measure true terminal shapes on one shared source grid."""
from copy import copy
import json
from pathlib import Path
import time
import numpy as np

import amplitude_H060_phase_release_G5_fields_4f20805d as bank
import amplitude_H060_meeting_fields_4f20805d as meeting

active=bank.active
sweep=active.sweep
radial=active.radial
reg=sweep.registration
require=active.require


def common(a,p,tmp):
    rec=p['zero']
    folder,proof,manifest=active.inputs.archive(a,rec,list(rec['documents']),tmp)
    doc=json.loads((folder/'zero90_local_result.json').read_bytes())
    field=doc['field']
    x=active.nested.checked_x(folder/field['member'],field['x_sha256'],field['contract'])
    require(doc['two_complete_space_gradient_gates'] and manifest['outputs'][field['member']]['npy_raw_payload_sha256']['x.npy']
            ==field['x_sha256']==rec['x_sha256'],'Different common-zero field')
    basis=active.geo.load_signed(a.base,p['basis_plan'],p['basis_plan_sha256'])
    accepted=active.geo.load_signed(a.base,p['L2_reception'],p['L2_reception_sha256'])
    sequence=[e['name'] for e in basis['cases']]
    require(set(sequence)=={'full90','well30','zero90'},'Different source ordering')
    signed=active.nested.signature(dict(source=accepted['contract'],fields=[
        accepted['states'][n]['corrected']['x_sha256'] for n in sequence]))
    ptr=json.loads((folder/'fine_bank.json').read_bytes())
    i=sequence.index('zero90')
    with np.load(folder/'states/fine_read.npz',allow_pickle=False) as f:
        require(str(f['contract'])==ptr['contract']==signed and int(f['completed'])==ptr['completed']==556 and
                ptr['sha256']==proof['members']['states/fine_read.npz'],'Different signed common-zero gradient bank')
        g=f['gradients'][i].copy()
        energy=f['totals'][i]
        require(g.shape==x.shape==(2985,) and np.isfinite(g).all() and
            max(abs(energy-[doc['G5'][k] for k in ('membrane_J','bending_J')]))<=1e-12,'Wrong zero row in source arrays')
    return x,g,doc


def storage(folder,identity,dimension,energetic):
    data=dict(maxima=np.zeros(6),max_direct_mm=np.zeros(1))
    if energetic:
        data.update(energy=np.zeros(2),peak=np.zeros(3),area=np.array([np.inf]),gradient=np.zeros(dimension))
    mom=reg.new_moments()
    pointer=folder/'cursor.json'
    if not pointer.is_file():
        return dict(d=data,mom=mom,done=0,prev=None)
    p=json.loads(pointer.read_bytes())
    n=p['blocks']
    f=folder/p['file']
    require(p['contract']==identity and 0<n<=556 and f.name==f'source_block_{n}.npz' and radial.sha(f)==p['sha256'],
            'Different source-field prefix')
    with np.load(f,allow_pickle=False) as z:
        for k,val in data.items():
            y=z[k]
            require(y.shape==val.shape and y.dtype==val.dtype and np.isfinite(y).all(),'Invalid terminal source payload')
            val[:]=y
        require(z['moments'].shape==(1,27),'Wrong displacement registration tensor')
        mom=reg.restored(z['moments'][0])
        require(mom.blocks==n,'Wrong physical area coverage')
    return dict(d=data,mom=mom,done=n,prev=p)


def material(a,model,rule,origin,common_x,parents,candidates):
    shared=radial.digest(common_x)
    xs={radial.digest(x):x for x in (*parents,*candidates) if radial.digest(x)!=shared}
    energetic={radial.digest(x) for x in candidates}
    parent_keys={radial.digest(x) for x in parents}
    require(not (parent_keys&energetic),'A nonzero i23 parent cannot satisfy the zero section')
    root=a.out/'G5'
    root.mkdir(parents=True,exist_ok=True)
    identity=active.nested.signature(dict(origin=origin,rule=rule.meta,layout=sweep.bank.layout(model),
                                         common=shared,h=model.h))
    states={}
    for key in xs:
        flag=key in energetic
        sig=active.nested.signature(dict(source=identity,recovered_x=key,new_energy=flag))
        f=root/sig
        f.mkdir(exist_ok=True)
        data=storage(f,sig,model.size,flag)
        data.update(folder=f,sig=sig,energetic=flag,initial=data['done'])
        states[key]=data
    start=min(s['done'] for s in states.values())
    if start<556:
        recal=[k for k,s in states.items() if s['energetic'] and s['done']<556]
        if recal:
            calibration=root/'calibration'/identity
            calibration.mkdir(parents=True,exist_ok=True)
            k=min(recal)
            sweep.bank.calibrate(calibration,model,rule,identity,{k:xs[k]},{k:[model.h]})
        seq=radial.SplitQuadrature(model,sweep.bank.RemainingRule(rule,start),False).blocks()
        for n,(b,jac,sign) in enumerate(seq,start+1):
            zero=b.jets(common_x)
            updated=[]
            for k,x in xs.items():
                st=states[k]
                if n<=st['done']:
                    continue
                require(n==st['done']+1,'Interrupted material coverage')
                y=b.jets(x)
                d=st['d']
                delta=y-zero
                d['maxima'][:]=np.maximum(d['maxima'],np.max(abs(delta),axis=(1,2,3)))
                d['max_direct_mm'][0]=max(d['max_direct_mm'][0],float(np.max(np.linalg.norm(delta[0],axis=-1))))
                reg.update(st['mom'],zero[0],y[0],b.s.weights)
                if st['energetic']:
                    v=copy(b)
                    v.jets=lambda _,z=y:z
                    _,parts,pk,area,g=next(sweep.bank.coefficients(v,x,[model.h],jac,sign))
                    d['energy']+=parts
                    d['peak'][:]=np.maximum(d['peak'],pk)
                    d['area'][0]=min(d['area'][0],area)
                    d['gradient']+=g
                st['done']=n
                updated.append(k)
            timed=time.monotonic()>=a.deadline
            if n%8==0 or n==556 or timed:
                for k in updated:
                    st=states[k]
                    st['prev']=sweep.save_cursor(st['folder'],st['sig'],n,st['d'],[st['mom']],st['prev'])
                if n<556 and timed:
                    raise TimeoutError('Saved terminal field and position comparison at complete physical blocks')
    out={shared:dict(shape=dict(registered_RMS_mm=0.,unregistered_RMS_mm=0.,max_direct_position_mm=0.,
                                six_jet_max_abs=[0.]*6),known_identical=True)}
    for k,s in states.items():
        require(s['done']==556 and s['mom'].blocks==556,'Incomplete physical comparison')
        d=s['d']
        q=s['mom'].result()
        row=dict(shape=dict(registered_RMS_mm=q['B_registered_rms_mm'],unregistered_RMS_mm=q['B_unregistered_rms_mm'],
                 max_direct_position_mm=float(d['max_direct_mm'][0]),six_jet_max_abs=d['maxima'].tolist(),
                 area_A_mm2=q['B_registration_area_A_mm2']),source_blocks=556,reused_prefix=s['initial'])
        if s['energetic']:
            em,eb=map(float,d['energy'])
            mid,ex,inside=map(float,d['peak'])
            row.update(g=d['gradient'],obs=dict(membrane_J=em,bending_J=eb,total_J=em+eb,
                quadrature_mid_abs=mid,quadrature_exterior_abs=ex,quadrature_interior_abs=inside,
                maximum_surface_abs=max(ex,inside),min_area_ratio=float(d['area'][0])))
        out[k]=row
    return out
