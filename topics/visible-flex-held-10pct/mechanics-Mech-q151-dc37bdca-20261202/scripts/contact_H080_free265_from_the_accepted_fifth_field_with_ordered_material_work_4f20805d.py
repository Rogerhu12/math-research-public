"""Continue a complete accepted 265-degree state with no newly registered pair."""
import argparse
import json
import os
from pathlib import Path
import re
import sys
from unittest.mock import patch

DISPATCH={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
          'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
    env=os.environ.copy()
    env.update(DISPATCH)
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],env)
import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io


HERE=Path(__file__).resolve()
THIRD=["scripts/contact_H080_free265_resume_exact_recorded_finger_pairs_at_step_0003_4f20805d.py","58c40d156f10417e4b81f3072069e1e448b0da595ac0ddd077c0c39b4c21ab0d"]
prior=io.module(THIRD)
later=prior.later
second=prior.second
raw=prior.raw
audit=prior.audit
adapted=later.adapted
own=later.scoped(later.own,HERE=HERE)
ORDERED=["scripts/ordered_local_paired_tiles_at_4096_and_8192_angles_4f20805d.py","484e4db3dfa9809170d210bcadd92ce7ea6e91493f555a54169ef577c45100f9"]
MATERIALS=["scripts/preserve_and_fold_independent_H060_F51_paired_material_tiles_in_original_order_4f20805d.py","e6b2d29c646af544ef89ecc7b0f33031e3258b14ea76526d06daca093d46284e"]
JETS4096=["scripts/verify_live_64_angle_shoulder_batches_with_original_chart_guards_4f20805d.py","3cb759251e49d37379ae3ba3a594eba91da4331c935a529ed162950d33a2e93c"]
JETS=["scripts/verify_H060_8192_angle_shoulder_batches_in_each_physical_stream_4f20805d.py","7c503ead8ee561223a18bf2a76c7bf201c2827ec56e8964c4aec95b4436dc784"]
FIRST=["parameters/contact_H080_free265_resume_1937_tiles_with_two_recorded_finger_pairs_4f20805d.json","365422b6e6e58bccda21ec40df315f68104cd2b7076bd94333aec86eed32a516"]
binding,context=prior.binding,prior.context


def contract(p):
    source=io.doc(FIRST)
    base,keys=prior.contract(source)
    old=p['continued']
    prev=io.doc(old['plan'])
    verify=io.doc(old['readback'])
    cur=verify['current']
    io.require(p['entry']==own() and prior.DISPATCH==DISPATCH and
               (old['plan']==FIRST or prev['entry']==own()) and
               all({k:v for k,v in z.items() if k not in ('entry','continued')}==
                   {k:v for k,v in source.items() if k not in ('entry','continued')} for z in [p,prev]),
               'Changed original physical inputs')
    io.require(verify['archive_read_complete'] and
               (verify['physical'],verify['physical_job'],verify['original_archive'])==
               (old['plan'],old['job'],old['archive']) and
               verify['stop']['type']=='TimeoutError' and
               cur['accepted_new_steps']>=5 and cur['original_scale_stationary'] is False and
               verify['same_point_recovery']['qualified_replays']>0 and
               verify['accepted_parent_recovery']['qualified_replays']>0 and
               len(verify['later_registered_parents'])==1 and
               verify['later_registered_parents'][0]['index']==3 and
               verify['later_registered_parents'][0]['recovery_replays']>0 and
               verify['later_registered_parents'][0]['original_decisions_retained'],
               'No complete accepted parent with original predecessor checks')
    return base,keys


def physical_history(a,p,ctrl,cur):
    """Restore only the neighbour selector's state; never evaluate old stresses or forces."""
    from types import SimpleNamespace
    from contact_waist_4f20805d import SIGNS, rotate_z
    cp=ctrl.cp
    folder=a.out/'search'
    states={}
    tag=cur['source'][2]
    last=cur['accepted_new_steps']
    for index in reversed(range(3,last+1)):
        path=folder/'states'/(tag+'.npz')
        io.require(io.digest(path)==tag,'Different accepted state')
        state=later.arrays(path)
        m=json.loads(state['metadata'].item())
        x,d=state['x'],state['d']
        io.require(m['index']==index and [m['x'],m['d'],m['gs']]==[raw(x),raw(d),raw(state['gs'])],
                   'Different accepted point or original shell derivative')
        states[index]=(tag,x,d,m)
        tag=m['parent']
    _,x3,d3,_=states[3]
    before=prior.preheat(SimpleNamespace(a=a,p=p),ctrl,x3,d3)
    record,=(folder/'registered_later_0003_replays').glob('*/readback.json')
    history=json.loads(record.read_bytes())
    io.require(history['anchor_resume_qualified'] and history['anchor_state'][2]==states[3][0] and
               io.digest(record)=='8c52a00ec8659d423b7bf0677680cc41d053606de8acff7c0efd7387aac61c2b' and
               before==history['candidate_geometry'],'Different original state-3 candidate traversal')
    rot=rotate_z(np.eye(3),ctrl.theta).T
    trace=[]
    def visit(x,d,extra=0.):
        centers=cp.rest_centers.copy()
        centers[:,1]+=SIGNS*d
        body=centers@rot
        counts=[]
        for band in cp.bands:
            ri,ui=band.candidates(x,body,cp.radius+extra,ctrl.shell.h)
            counts.append(len(ri))
        trace.append(counts)
    for i in range(3,last):
        tag,x,d,m=states[i]
        _,y,e,following=states[i+1]
        # State three has a repeated recovery comparison. The next parent
        # is measured once and assembling its tangent also visits that parent.
        visit(x,d)
        visit(x,d,0. if i==3 else 1.e-8)
        dec=following['decision']
        direct=folder/io.safe(dec['direction_member'])
        direction=later.arrays(direct)
        delta=direction['delta']
        info=json.loads(direction['metadata'].item())
        io.require(dec['direction_member']=='directions/%d.npz'%i and info['owner']['state']==tag
                   and info['owner']['operator']==ctrl.operator_identity and info['owner']['index']==i
                   and dec['direction_sha256']==info['delta']==raw(delta),'Different archived direction')
        chosen=folder/io.safe(dec['decision_member'])
        io.require(io.digest(chosen)==dec['decision_sha256'] and
                   chosen.parent.parent==folder/('step_%04d'%i),'Changed acceptance record')
        end=int(chosen.parent.name.split('_')[1])
        for j in range(end+1):
            loc=chosen.parent.parent/('group_%03d'%j)/'decision.json'
            if i<5:
                io.require(end==0 and io.digest(loc)==["55b460068189194663c6fe1aae38ca9f2ebb92e20605fc541f35d34b6e7fafce","32720bca387c3363dbe19626c7bcf8dd33235bc7765a6d8c9d62d12aeb98af31"][i-3],
                           'Different historical paired decision')
            row=json.loads(loc.read_bytes())
            owner=row['owner']
            io.require(owner['parent']==tag and owner['operator']==ctrl.operator_identity and
                       owner['direction']==raw(delta) and owner['index']==i and len(row['responses'])==2
                       and len(owner['alphas'])==2 and
                       row['selected']==(None if j<end else dec['selected']),'Different trial order')
            for k,t in enumerate(owner['alphas']):
                response=row['responses'][k]
                xx,dd=ctrl.trial(x,d,t*delta)
                pair=[raw(xx),raw(dd)]
                io.require(owner['points'][k]==pair and response['alpha']==t,'Different trial coordinates')
                if 'endpoint' in response:
                    io.require(response['endpoint']==pair,'Different evaluated trial')
                    # The original measure sees the trial. Contact work then
                    # queries parent and trial, in that order, on each band.
                    # For the stored fifth point, the accepted half-step was
                    # measured last. Its actual live check below performs that visit.
                    if last==5 and i==4 and k==1:
                        io.require(row['selected']==k and pair==[raw(y),raw(e)] and response['eligible'],
                                   'Different last archived half step')
                        continue
                    visit(xx,dd)
                    visit(x,d)
                    visit(xx,dd)
                else:
                    io.require(response['reason']=='nonfinite physical material field' and
                               not response['eligible'],'Unknown contact route')
                if row['selected']==k:
                    io.require(response['eligible'] and t==dec['alpha'] and pair==[raw(y),raw(e)]
                               and loc==chosen,'Different accepted point')
    return dict(start=3,end=last,visits=len(trace),candidate_counts=raw(np.array(trace,dtype=np.int64)),
                anchors=[raw(b.anchor_x) for b in cp.bands],positions=[raw(b.anchor_pos) for b in cp.bands],
                old_forces_evaluated=0,old_material_evaluated=0)


def run(a):
    p=io.doc([a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256])
    io.FIXED={r['path']:r for r in p['fixed_sources']}
    io.CACHE=a.grid_dir/'fixed_source'
    contract(p)
    old=p['continued']
    prev=io.doc(old['plan'])
    cur=io.doc(old['readback'])['current']
    recover=io.restore
    def restore(request,args,transport):
        io.require(request==p and args is a,'Different 265 degree inputs')
        recover(dict(prev,continued=old),args,transport)
        name=a.out/io.safe(cur['source'][0])
        ptr=json.loads((a.out/'search/current.json').read_bytes())
        io.require(later.signature(a.out,name)==cur['source'] and ptr['index']==cur['accepted_new_steps']
                   and ptr['sha256']==cur['source'][2] and
                   (a.out/'search'/io.safe(ptr['member']))==name,'Different accepted material state')
        if old['plan']==FIRST:
            io.require(ptr['index']==5 and not (a.out/'search/step_0005').exists()
                       and not (a.out/'search/directions/5.npz').exists(),
                       'Existing trial or direction must be recovered separately')
    lanes=io.module(ORDERED)
    io.require(Path(lanes.jets4096.__file__).resolve()==io.signed(JETS4096) and
               Path(lanes.tiles.__file__).resolve()==io.signed(MATERIALS) and
               Path(lanes.jets.__file__).resolve()==io.signed(JETS),'Different ordinal tile or geometry code')
    paired=io.module(p['paired_response'])
    original=io.module(prior.SCALAR)
    io.require(original.DISPATCH==DISPATCH,'Different numerical dispatch')
    measure=original.measure
    first=[True]
    def live(ctrl,high,oracle,x,d):
        if not first[0]:
            return measure(ctrl,high,oracle,x,d)
        first[0]=False
        io.require([raw(x),raw(d)]==[cur['x'],cur['d']],'Different first live parent')
        saved=later.arrays(a.out/io.safe(cur['source'][0]))
        before=high.traversals
        history=physical_history(a,p,ctrl,cur)
        one=measure(ctrl,high,oracle,x,d)
        two=measure(ctrl,high,oracle,x,d)
        def signature(r):
            return dict(force=[raw(z) for z in (r[5][2],r[6]['contact'],r[6]['contact_travel'],r[3],r[4])],
                        energy_J=r[0]/1000.,proper=r[2]['proper_pose'],operator=r[2]['operator_identity'])
        target=cur['actual']
        wanted=dict(force=[raw(saved[t]) for t in ('gs','gc','gd','physical','travel')],
                    energy_J=target['total_potential_J'],proper=True,operator=target['operator_identity'])
        checks=dict(raw_arrays=signature(one)==signature(two)==wanted,
                    saved=raw(saved['gs']+saved['gc'])==target['physical_total']==wanted['force'][3] and
                          raw(saved['gd']+saved['d'])==target['travel_total']==wanted['force'][4],
                    projected=raw(one[1])==raw(two[1]),no_material=before==high.traversals)
        io.save(a.out/'H080_free265_current_selector_and_contact.json',
                dict(accepted=cur['source'],route=history,expected=wanted,first=signature(one),
                     repeated=signature(two),checks=checks,actual_finger_N=[z[2]['finger_N'] for z in (one,two)]))
        io.require(all(checks.values()),'Restored live forces differ from the original accepted field')
        return one
    # The original owner, live physical gradient, energy, two travel gradients,
    # and any already written direction all have their strict original checks.
    with (patch.object(paired,'paired_group',lanes.attach(paired.paired_group)),
          patch.object(io,'restore',restore),patch.object(original,'measure',live),
          patch.object(original,'HERE',HERE)):
        return original.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    a=parser.parse_args()
    try:
        sys.exit(run(a))
    except Exception as error:
        io.save(a.out/'H080_neighbour_coordinates_stop.json',
                dict(type=type(error).__name__,error=str(error),trace=second.previous.traceback.format_exc()[-4500:]))
        raise
