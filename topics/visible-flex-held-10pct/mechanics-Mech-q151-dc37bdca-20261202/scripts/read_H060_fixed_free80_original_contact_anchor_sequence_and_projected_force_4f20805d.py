"""Compare the original H060 contact call sequence with the direct signed 8192 field replay."""
import argparse
from contextlib import ExitStack
from hashlib import sha256
import importlib
import inspect
import json
from pathlib import Path
import sys
from types import FunctionType
from unittest.mock import patch

HERE = Path(__file__).resolve()
ORIGINAL = 'contact_H060_fixed_free80_finish_the_independent_rules_on_the_committed_8192_field_4f20805d'
ENTRY = 'b1cdb0aa6f95121a0f68495584ec9bb3c408b9a92555bb7f7e0135850113e8e1'
PLAN = 'f294eda648416d0a7646fcbab439ec4146d15844d64d13b1e209f6131b67ed56'
FIRST = ['results/runs/47983050557/extension-1-read-H060-primary-8192-replay-checks-before-independent-material-tiles/output/H060_primary_8192_signed_replay_comparison.json',
         'd236ebf73625122feb39628fbd45677c4143998c0e74539db85dec915dc6ec5d']
OUT = 'H060_original_contact_anchor_sequence_and_exact_8192_projected_force.json'
CALL = '                state=ctrl.read(high,x,d)\n'
CHECK = """            check(high.traversals==0 and raw(state[1])==m['projected']==q['projected_total'] and
                  abs(state[0]/1000-m['field']['total_potential_J'])<1e-12 and ctrl.allowed(state[2]),
                  'Different signed primary force, energy or stationarity')
"""


class Finished(BaseException):
    pass


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def attachment(path):
    return dict(file=path.name,bytes=path.stat().st_size,sha256=digest(path))


def layout(value):
    return dict(shape=list(value.shape),strides=list(value.strides),dtype=value.dtype.str,
                address_mod64=value.ctypes.data % 64)


def original_points(native, folder, proof, seed, origin, contract, raw):
    import numpy as np
    z, travel = seed
    keep = np.r_[np.arange(4119),np.arange(4131,4203)]
    native.check(z.shape==(4203,) and raw(keep)==contract['retained_indices'] and
                 raw(z[keep])==origin['x'] and not np.any(z[4119:4131]) and raw(travel)==origin['d'],
                 'Different signed 4185 field in the 4197 space')
    pointer=json.loads((folder/'progress.json').read_bytes())
    path=folder/pointer['file']
    registered=proof['physical_field']
    native.check(digest(path)==pointer['state_sha256']==registered['endpoint'] and
                 pointer['observed']==proof['retained_4096_field'], 'Different original 4197 endpoint')
    with np.load(path,allow_pickle=False) as f:
        x0,d0=f['x'].copy(),f['d'].copy()
    native.check((raw(x0),raw(d0))==(registered['x'],registered['d']) and np.array_equal(d0,travel),
                 'Different original unrevised 8192 field')
    return (z,travel),(x0,d0)


def traced_contact(a, native, ctrl, label, evaluate, raw):
    import numpy as np
    calls=[]; gradients=[]
    cp=ctrl.cp
    original_value=cp.value
    def watched_value(*args,**kwargs):
        value=original_value(*args,**kwargs)
        gradients.append(value[1])
        return value
    def watched(band,i):
        original=band.candidates
        def capture(*args,**kwargs):
            anchor=band.anchor_x
            ri,ui=original(*args,**kwargs)
            # Keep the real returned indices in their original order.
            flat=np.asarray(ri*band.weights.shape[1]+ui,dtype='<i8')
            calls.append([i,len(flat),raw(flat),anchor is not band.anchor_x,
                          raw(anchor),raw(band.anchor_x),raw(band.anchor_pos)])
            return ri,ui
        return capture
    with ExitStack() as stack:
        for i,band in enumerate(cp.bands):
            stack.enter_context(patch.object(band,'candidates',watched(band,i)))
        stack.enter_context(patch.object(cp,'value',watched_value))
        result=evaluate()
    native.check(len(gradients)==1 and [r[0] for r in calls]==list(range(len(cp.bands))),
                 'Unexpected number of original contact-band visits')
    refs=[]
    for j in range(0,len(calls),100):
        path=a.out/('H060_'+label+'_band_candidates_'+str(j//100)+'.json')
        native.put(path,dict(columns=['band','count','ordered_flat_indices_sha256','anchor_reset',
                                    'old_anchor_x','new_anchor_x','new_anchor_positions'],rows=calls[j:j+100]))
        refs.append(attachment(path))
    return result,gradients[0],dict(candidate_counts=[r[1] for r in calls],
        ordered_candidates_sha256=sha256(json.dumps([r[:3] for r in calls],separators=(',',':')).encode()).hexdigest(),
        contact_gradient=raw(gradients[0]),sources=refs)


def packed_vector(a, native, label, vector, raw):
    import numpy as np
    path=a.out/('H060_'+label+'_projected_total.npz')
    with path.open('wb') as stream:
        np.savez_compressed(stream,projected_total=vector)
    return dict(attachment(path),array='projected_total',raw_sha256=raw(vector))


def aligned_input(np, array, shape, order, residue):
    size=array.dtype.itemsize
    buffer=np.empty(array.size+64//size,dtype=array.dtype)
    offset=(residue-buffer.ctypes.data)%64
    if offset%size:
        raise ValueError('Alignment incompatible with the actual floating-point type')
    out=buffer[offset//size:offset//size+array.size].reshape(shape,order=order)
    out[...] = array
    if out.ctypes.data%64!=residue:
        raise ValueError('Failed to construct requested array layout')
    return out


def layout_tests(a,native,ctrl,shell,contacts,target,raw):
    import numpy as np
    rows=[];seen=set()
    for label,gc in contacts:
        total=shell+gc
        key=raw(total)
        if key in seen:
            continue
        seen.add(key)
        for order in ('C','F'):
            for wm in (0,16,32,48):
                W=aligned_input(np,ctrl.W,ctrl.W.shape,order,wm)
                native.check(np.array_equal(W,ctrl.W),'Changed displacement coefficients')
                for vm in (0,16,32,48):
                    force=aligned_input(np,total,total.shape,'C',vm)
                    native.check(raw(force)==key,'Changed total force during layout test')
                    projected=W.T@force
                    signature=raw(projected)
                    item=dict(contact_sequence=label,total=key,W_order=order,W_mod64=wm,
                              force_mod64=vm,projected=signature,matches_434=signature==target)
                    rows.append(item)
                    if item['matches_434']:
                        item['member']=packed_vector(a,native,'matched_layout',projected,raw)
                        return rows
                del W
    return rows


def run(a):
    src=HERE.with_name(ORIGINAL+'.py')
    if digest(src)!=ENTRY or digest(a.plan)!=PLAN or a.plan_sha256!=PLAN:
        raise ValueError('Different physical worker or single-field plan')
    native=importlib.import_module(ORIGINAL)
    if Path(native.__file__).resolve()!=src:
        raise ValueError('Different loaded H060 physical worker')
    FunctionType(native.profile.__code__,dict(native.profile.__globals__,HERE=HERE))()
    import numpy as np
    first=native.signed(FIRST)
    native.check(first['checks']==dict(zero_traversals=True,projected_hash=False,
                                      energy_within_original_tolerance=True,allowed=True),
                 'Different measured direct replay outcome')
    doc=dict(source_456=FIRST,original_worker=[src.name,ENTRY],original_plan=[a.plan.name,PLAN],
             new_equilibria=0,new_8192_material_tiles=0,new_independent_source_tiles=0,new_surface_samples=0,
             original_frame_reference_checks_retained=True)
    def save():
        native.put(a.out/OUT,doc)
    def diagnose(folder,proof,seed,origin,contract,high,ctrl,x,d,g,m,q,identity,raw):
        target=q['projected_total']
        native.check(first['primary_source_identity']==identity and
                     first['projected_sha256']['accepted_member']==m['projected']==target and
                     first['signed_inputs']['x']==raw(x) and first['signed_inputs']['d']==raw(d) and
                     first['signed_inputs']['shell_gradient']==raw(g),'Different diagnostic field or frozen model')
        z,x0=original_points(native,folder,proof,seed,origin,contract,raw)
        native.check(np.array_equal(z[1],d) and np.array_equal(x0[1],d),'Different fixed finger positions')
        initial=[(b.anchor_x,b.anchor_pos) for b in ctrl.cp.bands]
        def reset():
            for b,(xx,pp) in zip(ctrl.cp.bands,initial,strict=True):
                b.anchor_x,b.anchor_pos=xx,pp
        def contact(pt):
            return ctrl.cp.value(pt[0],ctrl.theta,pt[1],ctrl.p.penalty)
        def read():
            return ctrl.read(high,x,d)
        def observe(state):
            e,p,f=state
            return dict(projected=raw(p),matches_434=raw(p)==target,
                        matches_direct_456=raw(p)==first['projected_sha256']['actual'],
                        projected_inf=f['projected_inf'],projected_l2=f['projected_l2'],potential_J=e/1000,
                        energy_matches=bool(abs(e/1000-m['field']['total_potential_J'])<1.e-12),
                        allowed=bool(ctrl.allowed(f)),constraint=f['constraint_residual'],proper_pose=bool(f['proper_pose']),
                        finger_N=f['finger_N'],contact_J=f['contact_J'],layout=layout(p))
        doc.update(stage='comparing original contact calls',identity=identity,
                   z=raw(z[0]),x0=raw(x0[0]),x1=raw(x),target=target,W_layout=layout(ctrl.W),sequences={})
        save()
        realised={};contacts=[];bands={}
        try:
            for label,warm in [('direct',[]),('z_x0_x1',[('z',z),('x0',x0)])]:
                reset()
                for _,point in warm:
                    contact(point)
                # Uninstrumented production arithmetic is recorded before the traced repetition.
                realised[label]=read()
                actual=observe(realised[label])
                doc['sequences'][label]=dict(uninstrumented=actual)
                save()
                reset()
                traces={}
                for tag,point in warm:
                    _,_,traces[tag]=traced_contact(a,native,ctrl,label+'_'+tag,lambda:contact(point),raw)
                traced,gc,traces['x1']=traced_contact(a,native,ctrl,label+'_x1',read,raw)
                contacts.append((label,gc))
                bands[label]=traces['x1']['ordered_candidates_sha256']
                doc['sequences'][label].update(traced=observe(traced),traces=traces,
                    total_physical_force=raw(g+gc),traced_and_native_exact=raw(traced[1])==raw(realised[label][1]))
                save()
            doc['same_ordered_candidates_at_x1']=bands['direct']==bands['z_x0_x1']
            doc['same_contact_gradient']=raw(contacts[0][1])==raw(contacts[1][1])
            exact=[label for label,state in realised.items() if raw(state[1])==target]
            doc['native_sequences_matching_434']=exact
            doc['layout_tests']=[] if exact else layout_tests(a,native,ctrl,g,contacts,target,raw)
            chosen=exact[0] if exact else 'z_x0_x1'
            state=realised[chosen]
            doc.update(stage='original sequences measured',original_check_on=chosen,traversals=high.traversals,
                       archived_native_projection=packed_vector(a,native,'selected_native_sequence',state[1],raw))
            save()
            return state
        finally:
            reset()

    source=inspect.getsource(native.run)
    native.check(source.count(CALL)==source.count(CHECK)==1,'Different primary material replay boundary')
    source=source.replace(CALL,'                state=diagnose(folder,proof,seed,origin,contract,high,ctrl,x,d,g,m,q,identity,raw)\n')
    source=source.replace(CHECK,CHECK+'            raise Finished()\n')
    scope=dict(native.run.__globals__,diagnose=diagnose,Finished=Finished)
    exec(compile(source,str(src)+'::contact_sequence_readback','exec'),scope)
    try:
        scope['run'](a)
    except Finished:
        native.check(bool(doc.get('native_sequences_matching_434')),'Original check passed without an exact replay')
        doc['original_check']='passed'
    except ValueError as exc:
        if str(exc)!='Different signed primary force, energy or stationarity' or doc.get('stage')!='original sequences measured':
            raise
        doc['original_check']='failed'
    else:
        raise ValueError('The diagnostic did not reach the original primary check')
    save()


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    run(parser.parse_args())
