"""Continue a later unfinished pair with strict comparisons at every new anchor."""
import argparse
from hashlib import sha256
from io import BytesIO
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
binding=adapted(later.binding,[("anchor['entry'] in (SECOND,own())",
    "anchor['entry']==(SECOND if index==3 else THIRD if key==sorted(k for k in p if k.startswith(TAG))[1] else own())",1)],
    THIRD=THIRD,own=own)
context=later.scoped(later.context,binding=binding)


def contract(p):
    base,keys=later.scoped(later.contract,own=own)(p)
    io.require(p['degree']==265 and keys[0]==audit.KEY and len(keys)>1 and
               p[audit.KEY]==audit.SPEC[::2] and prior.DISPATCH==DISPATCH,
               'Different retained 265 degree group')
    # The first later anchor must come from the actual two-finger recovery.
    original=io.doc(io.doc(p[keys[1]])['source']['plan'])
    prior.contract(original)
    return base,keys


ORDERED=["scripts/ordered_local_paired_tiles_at_4096_and_8192_angles_4f20805d.py","484e4db3dfa9809170d210bcadd92ce7ea6e91493f555a54169ef577c45100f9"]
MATERIALS=["scripts/preserve_and_fold_independent_H060_F51_paired_material_tiles_in_original_order_4f20805d.py","e6b2d29c646af544ef89ecc7b0f33031e3258b14ea76526d06daca093d46284e"]
JETS4096=["scripts/verify_live_64_angle_shoulder_batches_with_original_chart_guards_4f20805d.py","3cb759251e49d37379ae3ba3a594eba91da4331c935a529ed162950d33a2e93c"]
JETS=["scripts/verify_H060_8192_angle_shoulder_batches_in_each_physical_stream_4f20805d.py","7c503ead8ee561223a18bf2a76c7bf201c2827ec56e8964c4aec95b4436dc784"]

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


def precondition(fn,**kw):
    if fn is not second.ParentReplay.measure or kw.get('INDEX')!=5:
        return later.scoped(fn,**kw)
    compare=later.scoped(fn,**kw)
    def measured(self,ctrl,high,oracle,x,d,folder,ptr,m):
        if ptr['sha256']==self.state and self.active is None:
            cur=self.prior['current']
            history=physical_history(self.a,self.p,ctrl,cur)
            io.save(self.a.out/'H080_free265_current_selector.json',
                    dict(accepted=cur['source'],route=history))
        return compare(self,ctrl,high,oracle,x,d,folder,ptr,m)
    return measured


def run(a):
    p=io.doc([a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256])
    paired=io.module(p['paired_response'])
    lanes=io.module(ORDERED)
    io.require(Path(lanes.jets4096.__file__).resolve()==io.signed(JETS4096) and
               Path(lanes.tiles.__file__).resolve()==io.signed(MATERIALS) and
               Path(lanes.jets.__file__).resolve()==io.signed(JETS),'Different ordinal tile or geometry code')
    with patch.object(paired,'paired_group',lanes.attach(paired.paired_group)):
        return adapt_run(a)


def adapt_run(a):
    return adapted(later.run,[("previous['entry']==(SECOND if len(keys)==1 else own())",
        "previous['entry']==(THIRD if len(keys)==2 else own())",1)],THIRD=THIRD,
        contract=contract,scoped=precondition,own=own,context=context,binding=binding,HERE=HERE)(a)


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
