"""Fixed-amplitude controls from the signed original records, with streamed, per-field material readbacks."""
from copy import copy
import hashlib
from itertools import islice
import json
import time
from types import SimpleNamespace
import numpy as np

import amplitude_multithickness_fixed_path_inputs_4f20805d as inputs
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
import amplitude_source_B_registration_4f20805d as reg

radial,nested,require=inputs.radial,inputs.nested,inputs.require


def controls(a,case,spec,model,directory):
    """Only original target and ancestry data are needed once there is a true same-body source equilibrium."""
    original=case['original']
    summary=inputs.geometry.load_signed(a.base,case['summary'],case['summary_sha256'])
    anchor=summary['artifact']
    require(str(summary['run'])==original[0] and summary['case']==original[1] and anchor['id']==original[2] and
          anchor.get('sha256',anchor.get('advertised_sha256'))==original[3] and summary['source_revision']==radial.REVISION
          and summary['h_mm']==case['h_mm'] and summary['grid']==[48,128,17,5] and summary['n_coeff']==576,'Wrong original target family')
    path,receipt,mf=radial.archive_source(SimpleNamespace(base=a.base,archive=None,source=original,kind='amplitude'),directory)
    doc=json.loads(path.read_bytes())
    v=doc['provenance']
    payload=[v[k] for k in ('input_sha256','script_sha256','parameter_sha256','settings','numpy')]
    signature=hashlib.sha256(json.dumps(payload,sort_keys=True).encode()).hexdigest()
    require(radial.sha(receipt)==case['run_receipt_sha256'] and mf['source_sha']==radial.REVISION and
        radial.sha(path)==summary['source_sha256'][path.name] and doc['checkpoint_signature']==signature and
        doc['size']==case['size'] and doc['h_mm']==case['h_mm'] and doc['scale']==model.scale==case['scale'] and
        doc['kind']=='amplitude' and doc['raw_angles_deg']==list(model.angles) and doc['stationarity_gate']==radial.GATE and
        [doc[k] for k in ('nr','nt','K','M')]==[48,128,17,5] and abs(doc['C0_mm']-model.natural_C)<=1e-10,
        'The original body, controls, material or signed path differs')
    rows=radial.verified_rows(path,radial.choose_root(path.parent/'states',path,doc),doc,mf)
    require(len(rows)==250,'Incomplete signed original fixed-amplitude grid')
    controls={}
    for angle in spec['degrees']:
        for i in spec['indices']:
            ordinal=50*[0,30,45,60,90].index(angle)+i
            z=rows[ordinal]
            c=z['row']['target_mm']
            require(z['group']=='from-full' and z['degree']==angle and z['idx']==i and
                    abs(c-model.natural_C*(24-i)/24)<=1e-10,'Wrong original angular amplitude control')
            controls[angle,i]=dict(degree=angle,index=i,target_mm=c,source_ordinal=ordinal,
                original_registered_x_sha256=z['x_sha256'],original_registered_parent=z['parent'],
                native_source_stationarity=z['row']['stationary'])
    return controls,dict(producer=original,manifest_sha256=case['run_receipt_sha256'],control_table_sha256=radial.sha(path),
                          original_path_signature=signature,original_rows_checked=250)


def physical(a,root,shell,rule,origin,jobs,prepared=None):
    """A geometry block serves all active x/h pairs. Each has its own hash-bound numerical prefix."""
    order=rule.meta['order']
    total=328 if order==3 else 556
    require(order in (3,5) and rule.meta['nt']==128 and rule.meta['cap_panels']==(16 if order==3 else 32),
            'Wrong material integration rule')
    if not jobs:
        return {}
    root.mkdir(parents=True,exist_ok=True)
    layout=nested.signature(dict(contract=origin,rule=rule.meta,geometry=sweeps.bank.layout(shell)))
    xs={radial.digest(v['x']):v['x'] for v in jobs.values()}
    by_x={key:sorted({v['h'] for v in jobs.values() if radial.digest(v['x'])==key}) for key in xs}
    states={}
    for key,hs in by_x.items():
        for h in hs:
            sig=nested.signature(dict(layout=layout,x=key,h=h))
            folder=root/sig
            folder.mkdir(exist_ok=True)
            ds=dict(energy=np.zeros(2),peak=np.zeros(3),area=np.full(1,np.inf),gradient=np.zeros(shell.size))
            m=reg.new_moments()
            prev=None
            n=0
            f=folder/'cursor.json'
            if f.exists():
                prev=json.loads(f.read_bytes())
                n=prev['blocks']
                buf=folder/prev['file']
                require(0<n<=total and prev['contract']==sig and buf.name==f'source_block_{n}.npz' and
                        radial.sha(buf)==prev['sha256'],'Invalid readback prefix')
                with np.load(buf,allow_pickle=False) as z:
                    for k,ref in ds.items():
                        arr=z[k]
                        require(arr.shape==ref.shape and arr.dtype==ref.dtype and np.isfinite(arr).all(),'Invalid saved '+k)
                        ref[:]=arr
                    require(z['moments'].shape==(1,27),'Wrong registered moment dimensions')
                    m=reg.restored(z['moments'][0])
                    require(m.blocks==n,'Missing material weights in saved readback')
            states[key,h]=dict(d=ds,mom=m,done=n,start=n,prev=prev,sig=sig,folder=folder)
    first=min(s['done'] for s in states.values())
    if first<total:
        # Validate each distinct participating thickness once at this physical rule.
        hs=sorted(set(h for key,h in states))
        label=nested.signature(dict(rule=layout,thicknesses=hs))
        cal=root/'calibration'/label
        cal.mkdir(parents=True,exist_ok=True)
        sweeps.bank.calibrate(cal,shell,rule,label,xs,by_x)
        if prepared is not None and prepared.cached is not None:
            require(prepared.shell is shell and prepared.rule is rule,'Changed source cache or geometry')
            sequence=islice(prepared.blocks(),first,None)
        else:
            sequence=radial.SplitQuadrature(shell,sweeps.bank.RemainingRule(rule,first),False).blocks()
        for n,(b,jac,sign) in enumerate(sequence,first+1):
            ref=reg.reference_B(b,verify=n in (1,total))
            changed=[]
            for key,x in xs.items():
                hs=[h for h in by_x[key] if n>states[key,h]['done']]
                if not hs:
                    continue
                y=b.jets(x)
                view=copy(b)
                view.jets=lambda _,jets=y:jets
                for h,e,pk,area,g in sweeps.bank.coefficients(view,x,hs,jac,sign):
                    s=states[key,h]
                    require(n==s['done']+1,'Nonconsecutive source accumulation')
                    d=s['d']
                    d['energy']+=e
                    d['peak'][:]=np.maximum(d['peak'],pk)
                    d['area'][0]=min(d['area'][0],area)
                    d['gradient']+=g
                    reg.update(s['mom'],ref,y[0],b.s.weights)
                    s['done']=n
                    changed.append(s)
            expired=time.monotonic()>=a.deadline
            if n%8==0 or n==total or expired:
                for s in changed:
                    s['prev']=sweeps.save_cursor(s['folder'],s['sig'],n,s['d'],[s['mom']],s['prev'])
                if expired and n<total:
                    raise TimeoutError('Saved each active physical field at its latest source material block')
    result={}
    for name,v in jobs.items():
        key=radial.digest(v['x'])
        s=states[key,v['h']]
        require(s['done']==total and s['mom'].blocks==total,'Incomplete signed material readback')
        d=s['d']
        em,eb=map(float,d['energy'])
        mid,ex,inside=map(float,d['peak'])
        result[name]=dict(identity=key,gradient=d['gradient'],observables=dict(
            membrane_J=em,bending_J=eb,total_J=em+eb,quadrature_mid_abs=mid,quadrature_exterior_abs=ex,
            quadrature_interior_abs=inside,maximum_surface_abs=max(ex,inside),min_area_ratio=float(d['area'][0]),
            **s['mom'].result()),blocks=total,resumed_blocks=s['start'],accumulator=s['sig'])
    return result
