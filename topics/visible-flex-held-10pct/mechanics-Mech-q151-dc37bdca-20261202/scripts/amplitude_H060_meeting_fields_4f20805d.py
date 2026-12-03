"""Read two real endpoint fields per seam and integrate both midpoint candidates on each shared G5 tile."""
from copy import copy
import json
from pathlib import Path
import time
import numpy as np

import amplitude_H060_phase45_actual_active_correction_4f20805d as active
import amplitude_source_B_registration_4f20805d as registration
from fold_source_checkpoint_4f20805d import reference_probes

radial=active.radial
require=active.require


def source(a,p,tmp,model):
    inputs={r['label']:r for pair in p['meetings'] for r in pair['ends']}
    fields={}
    for i,s in enumerate(p['source_groups']):
        run,att,case,_,_=s['producer'].split('/')
        receipt=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
        m=json.loads(receipt.read_bytes())
        require(radial.sha(receipt)==s['manifest_sha256'] and m['source_sha']==s['producer_commit'] and
                m['case']==s['case']==case,'Different source endpoint producer')
        group=[r for r in inputs.values() if r['group']==i]
        names=[n for r in group for n in (r['doc'],r['field']['member'])]
        folder,proof=active.spectrum.fetch_members(a,s['producer'],names,tmp)
        for r in group:
            d=json.loads((folder/r['doc']).read_bytes())
            entry=r['field']
            require(proof['members'][r['doc']]==r['doc_sha256'] and proof['members'][entry['member']]==entry['npz_sha256'] and
                    m['outputs'][entry['member']]['npy_raw_payload_sha256']['x.npy']==entry['x_sha256'] and
                    d['field']==entry and d['node_contract']==r['node_contract'] and d['L2_source_qualified'] and
                    d['degree']==r['degree'] and d['target_mm']==r['C_mm'] and
                    d['G5']['total_J']==r['snapshot_current_G5_J'] and d['G5']['C_reaction_N']==r['snapshot_C_reaction_N'] and
                    d['material_ring_q']==model.grid.q[model.rings].tolist() and
                    d['actual_previous_parent']['x_sha256']==r['actual_parent'],'Wrong amplitude, field or ancestry')
            x=active.nested.checked_x(folder/entry['member'],entry['x_sha256'],r['node_contract'])
            off,J=model.projected_equator(np.deg2rad(r['degree']))
            require(np.max(abs(off+J@x-[r['C_mm'],0.]))<=1e-8 and np.max(abs(model.gauge@x))<=1e-8,
                    'Actual endpoint misses its original ring or body frame')
            fields[r['label']]=dict(x=x,doc=d)
    return fields


def saved_metric(a,p,model,q,tmp):
    s=p['reference']
    run,att,case,_,_=s['producer'].split('/')
    receipt=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    require(radial.sha(receipt)==s['receipt_sha256'],'Different signed H060 source metric')
    m=json.loads(receipt.read_bytes())
    prefix=str(Path(s['index']).parent)+'/'
    names=[n for n in m['outputs'] if n.startswith(prefix)]
    folder,proof=active.spectrum.fetch_members(a,s['producer'],names,tmp)
    require(proof['members'][s['index']]==s['index_sha256'],'Different source natural index')
    identity=Path(s['index']).parent.name
    matrices,audit=active.sweep.take_metric(folder,identity,model.size)
    H=matrices['direct']
    require(radial.digest(H)==audit['physical_matrix_sha256']==s['matrix_sha256'] and
            audit['source_blocks']==328,'Wrong source metric or thickness')
    current=active.nested.signature(dict(rule=q.rule.meta,layout=active.sweep.bank.layout(model)))
    errors=[]
    if current!=identity:
        probes=reference_probes(model.size)
        total=np.zeros_like(probes)
        zero=np.zeros(model.size)
        count=0
        for block,_,_ in q.blocks():
            action=block.hessian_action(zero)
            for j,v in enumerate(probes.T):
                total[:,j]+=action(v)
            count+=1
        errors=(np.linalg.norm(total-H@probes,axis=0)/np.maximum(1.,np.linalg.norm(total,axis=0))).tolist()
        require(count==328 and max(errors)<=2e-8,'Different source natural action on registered coordinates')
    return H,dict(original_layout=identity,current_layout=current,portable_HVP_relative=errors,
                  source_matrix_sha256=radial.digest(H),new_reference_matrices=0)


def shape(a,b,weights):
    reg=registration.new_moments()
    registration.update(reg,a,b,weights)
    r=reg.result()
    return dict(RMS_mm=r['B_registered_rms_mm'],direct_RMS_mm=r['B_unregistered_rms_mm'],
                area_A_mm2=r['B_registration_area_A_mm2'],max_direct_mm=float(np.max(np.linalg.norm(a-b,axis=-1))))


def fine(a,model,rule,pairs,contract):
    """One G5 geometry traversal. A pair's pointer covers just its two actual histories."""
    counts={}
    states={}
    outputs={}
    for name,group in pairs.items():
        fields=[group[k] for k in ('L','R','ZL','ZR')]
        sig=active.nested.signature(dict(source=contract,name=name,fields=list(map(radial.digest,fields)),rule=rule.meta))
        files=a.out/'fine'/name/sig
        files.mkdir(parents=True,exist_ok=True)
        state=dict(sums=np.zeros((2,2)),peaks=np.zeros((2,3)),area=np.full(2,np.inf),
                   grad=np.zeros((2,model.size)),mom=[registration.new_moments() for i in range(6)],maxima=np.zeros(6))
        pointer=files/'cursor.json'
        n=0
        if pointer.is_file():
            ptr=json.loads(pointer.read_bytes())
            f=files/ptr['file']
            require(ptr['contract']==sig and radial.sha(f)==ptr['sha256'],'Invalid independent meeting checkpoint')
            with np.load(f,allow_pickle=False) as z:
                n=int(z['blocks'])
                for k in ('sums','peaks','grad','area','maxima'):
                    val=z[k]
                    require(val.shape==state[k].shape and np.isfinite(val).all(),'Incomplete G5 tensors')
                    state[k][:]=val
                state['mom']=[registration.restored(v) for v in z['mom']]
            require(n==ptr['blocks'] and 0<n<=556 and len(state['mom'])==6 and all(m.blocks==n for m in state['mom']),
                    'Invalid G5 coverage at a real meeting')
        states[name]=(state,fields,files,sig)
        counts[name]=n
    if not states:
        return outputs
    def save(name):
        state,_,root,sig=states[name]
        n=counts[name]
        f=root/f'after_{n}.npz'
        pointer=root/'cursor.json'
        prev=json.loads(pointer.read_bytes()) if pointer.is_file() else None
        active.sweep.write_npz(f,**{k:v for k,v in state.items() if k!='mom'},
            mom=np.stack([registration.packed(m) for m in state['mom']]),blocks=n)
        radial.save(pointer,dict(contract=sig,blocks=n,file=f.name,sha256=radial.sha(f)))
        if prev and prev['file']!=f.name:
            (root/prev['file']).unlink(missing_ok=True)
    start=min(counts.values())
    reader=radial.SplitQuadrature(model,active.sweep.bank.RemainingRule(rule,start),False)
    for index,(b,j0,sign) in enumerate(reader.blocks(),start+1):
        for name,(state,xs,_,_) in states.items():
            if index<=counts[name]:
                continue
            ys=[b.jets(x) for x in xs]
            for i,x in enumerate(xs[2:]):
                if i==1 and np.array_equal(x,xs[2]):
                    continue
                view=copy(b)
                view.jets=lambda _,y=ys[i+2]:y
                _,e,k,area,g=next(active.sweep.bank.coefficients(view,x,[model.h],j0,sign))
                state['sums'][i]+=e
                state['peaks'][i]=np.maximum(state['peaks'][i],k)
                state['area'][i]=min(state['area'][i],area)
                state['grad'][i]+=g
            if np.array_equal(xs[2],xs[3]):
                for key in ('sums','peaks','grad','area'):
                    state[key][1]=state[key][0]
            B=registration.reference_B(b,verify=(index==1))
            positions=[(ys[0][0],ys[1][0]),(ys[2][0],ys[3][0]),(ys[0][0],ys[2][0]),(ys[1][0],ys[3][0]),
                       (B,ys[2][0]),(B,ys[3][0])]
            for j,(v,w) in enumerate(positions):
                registration.update(state['mom'][j],v,w,b.s.weights)
                state['maxima'][j]=max(state['maxima'][j],float(np.max(np.linalg.norm(v-w,axis=-1))))
            counts[name]=index
            if index%24==0 or index==556 or time.monotonic()>=a.deadline:
                save(name)
        if time.monotonic()>=a.deadline and index<556:
            for name in states:
                if counts[name]==index:
                    save(name)
            raise TimeoutError('Saved all participating G5 meeting pairs at a physical material block')
    for name,(st,_,_,_) in states.items():
        require(counts[name]==556,'Incomplete G5 meeting')
        obs=[dict(membrane_J=float(e[0]),bending_J=float(e[1]),total_J=float(sum(e)),
                  quadrature_mid_abs=pk[0],quadrature_exterior_abs=pk[1],quadrature_interior_abs=pk[2],
                  min_area_ratio=st['area'][i]) for i,(e,pk) in enumerate(zip(st['sums'],st['peaks'],strict=True))]
        pairs_out={}
        for j,label in enumerate(('ends','meeting','left_motion','right_motion','left_B','right_B')):
            val=st['mom'][j].result()
            pairs_out[label]=dict(registered_RMS_mm=val['B_registered_rms_mm'],
                unregistered_RMS_mm=val['B_unregistered_rms_mm'],area_A_mm2=val['B_registration_area_A_mm2'],
                max_direct_mm=st['maxima'][j])
        outputs[name]=dict(obs=obs,g=st['grad'],shapes=pairs_out)
    return outputs
