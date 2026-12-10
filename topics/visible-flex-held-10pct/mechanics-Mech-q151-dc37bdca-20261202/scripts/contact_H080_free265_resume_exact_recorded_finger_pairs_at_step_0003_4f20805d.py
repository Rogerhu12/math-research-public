"""Resume only the signed 1937-tile step-3 pair at 265 degrees.

Try the original broad-phase cache history before the normal two live
measurements. Only a complete observed (gd, travel) pair at this registered
state can authorize recovery. The original comparisons are always reported.
"""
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

import contact_H080_neighbours_resume_the_specific_registered_later_trial_group_4f20805d as later
import inspect

HERE=Path(__file__).resolve()
LEGACY=["scripts/contact_H080_neighbours_resume_the_specific_registered_later_trial_group_4f20805d.py","3aab25a1a6229a9828e6761230c438b3c433ea130c4cbbb274e04c21bcb0da2e"]
SECOND=later.SECOND
second=later.second
PAIR_AUDIT=["scripts/audit_H080_free265_the_two_recorded_finger_pairs_at_step_0003_4f20805d.py","29cf080c023a438c7b1c207f3dbd09d7f130b14d0b39a764aca8923900541027"]
audit=io.module(PAIR_AUDIT)
FRAME=["scripts/contact_H080_neighbour_new_allowed_coordinates_in_the_signed_material_basis_4f20805d.py","e47288258c1ac3e9b98c99517a9886f0ae7ec1f5224b4c55226cb107f780139d"]
CONTACT=["scripts/contact_waist_4f20805d.py","f7b5d40bbe19e7ff86875152440b1d808caafa28d5771caff0cbc8519e0ec8c5"]
SCALAR=["scripts/contact_H080_soft_neighbour_equilibrium_in_explicit_physical_coordinates_4f20805d.py","94635f17e070d51e985b8bba8cfce8f8b8d6e3703af5b930b636c326c6f64cd9"]
PAIRED=["scripts/contact_H020_soft_free295_paired_material_work_and_measured_projected_residual_directions_4f20805d.py","3867619f6faa00c34432fa9c00d5593217248a6e8088d895fd00849830c1d6d6"]
TENSOR=["scripts/contact_H060_fixed_free80_paired_material_differences_after_three_measured_8192_trials_4f20805d.py","9012c6ed0871d467670c2100ae6b7cf89d668409588bd79196f0e4d63300f2b8"]
raw,signature,arrays=later.raw,later.signature,later.arrays
binding,context=later.binding,later.context
plain=second.plain
POINT_SCHEMA='q151-H080-free265-state-0003-broad-phase-v1'


def own():
    return [HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)]


def contract(p):
    original=audit.signed(audit.OLD_PLAN)
    io.require(io.module(LEGACY) is later and later.DISPATCH==DISPATCH and
               second.ORIGINAL==SCALAR and p['frame_worker']==FRAME and
               p['paired_response']==PAIRED and p['paired_tensor']==TENSOR and
               p['entry']==own() and p['degree']==265 and
               {k:v for k,v in p.items() if k not in ('entry','continued')}==
               {k:v for k,v in original.items() if k not in ('entry','continued')} and
               p[audit.KEY]==audit.SPEC[::2] and original['entry']==LEGACY,
               'Different registered state-3 calculation')
    base,keys=later.scoped(later.contract,own=own)(p)
    io.require(keys==[audit.KEY],'No other recovery state is authorized')
    if p['continued']!=original['continued']:
        prev=io.doc(p['continued']['plan'])
        io.require(prev['entry']==own() and
                   {k:v for k,v in p.items() if k!='continued'}=={k:v for k,v in prev.items() if k!='continued'},
                   'Only the original registered archive or this exact wrapper can continue')
    return base,keys


def route(p):
    # The 604 producer entered at state 2, with 505 tiles and this original direction.
    spec=io.doc(p[second.EXTRA])
    src=audit.signed(audit.SPEC)
    old=io.doc(src['source']['plan'])
    updates=audit.signed(audit.UPDATES_626)['records']
    previous,accepted=updates[-2:]
    table=audit.signed(audit.MATERIAL_626)['records']
    groups=[row for row in table if row['member'][0] in
            ('search/step_0002/group_000/work.npz','search/step_0002/group_001/work.npz')]
    io.require(len(groups)==2 and [g['member'][0] for g in groups]==
               ['search/step_0002/group_%03d/work.npz'%i for i in (0,1)] and
               len(updates)==3 and old['entry']==SECOND and old[second.EXTRA]==p[second.EXTRA] and
               previous['index']==2 and previous['source']==spec['state'] and
               accepted['index']==3 and accepted['parent']==spec['state'][2] and
               accepted['source']==audit.OLD_ANCHOR and spec['index']==2 and spec['degree']==265 and
               spec['done']==505 and spec['work'][0]==groups[0]['member'][0],
               'Different measured previous group sequence')
    first,chosen=(v['owner'] for v in groups)
    io.require(all(row['done']==row['total']==4436 and row['owner']['index']==2 and
                   row['owner']['parent']==previous['source'][2] and
                   row['payload']['valid']==raw(np.ones(2,dtype=bool)) for row in groups) and
               first['direction']==chosen['direction'] and first['operator']==chosen['operator'] and
               first['alphas']==[1.,.5] and chosen['alphas'][0]==accepted['alpha'] and
               chosen['points'][0]==[audit.signed(audit.PARENT_626)['current'][k] for k in ('x','d')],
               'Different pair validity, direction, signed geometry or acceptance order')
    return dict(schema=POINT_SCHEMA,previous_state=spec['state'],previous_direction=spec['direction'],
                accepted_state=accepted['source'],accepted_updates=audit.UPDATES_626,
                material=audit.MATERIAL_626,group_owners=[first,chosen],contact=CONTACT,
                call_order=['x2','x2','full','x2','full','half','x2','half'],
                purpose='Candidate geometry only before the two registered live state-3 reads',
                old_forces_evaluated=0,old_material_traversals=0)


def preheat(replay,ctrl,x,d):
    """Use the original candidate selector only. Verify both old trial hashes before any calls."""
    from contact_waist_4f20805d import SIGNS, rotate_z
    import contact_waist_4f20805d as frozen
    r=route(replay.p)
    first,chosen=r['group_owners']
    r.update(applied=False,calls=[])
    io.require(io.digest(Path(frozen.__file__))==CONTACT[1] and
               ctrl.operator_identity==first['operator'] and [raw(x),raw(d)]==chosen['points'][0]
               and ctrl.stiffness==1. and ctrl.p.gtol==2.e-5,'Different registered fixture or current point')
    def read(ref):
        path=replay.a.out/io.safe(ref[0])
        io.require(signature(replay.a.out,path)==ref,'Changed original state or direction')
        return arrays(path)
    old=read(r['previous_state'])
    direction=read(r['previous_direction'])
    delta=direction['delta']
    x2,d2=old['x'],old['d']
    dm=json.loads(direction['metadata'].item())
    io.require(dm['delta']==raw(delta)==first['direction'] and dm['owner']['index']==2 and
               dm['owner']['state']==r['previous_state'][2] and dm['owner']['operator']==first['operator'],
               'Different state-2 physical direction')
    points=[ctrl.trial(x2,d2,t*delta) for t in first['alphas']]
    r['parent_raw']=[raw(x2),raw(d2)]
    r['reconstructed_rejected_points']=[[raw(xx),raw(dd)] for xx,dd in points]
    if r['reconstructed_rejected_points']!=first['points']:
        # No old point is evaluated when a different matrix product reached different coordinates.
        return r
    cp=ctrl.cp
    rotation=rotate_z(np.eye(3),ctrl.theta).T
    states=dict(x2=(x2,d2),full=points[0],half=points[1])
    for name in r['call_order']:
        xx,dd=states[name]
        centers=cp.rest_centers.copy()
        centers[:,1]+=SIGNS*dd
        body=centers@rotation
        counts=[]
        for band in cp.bands:
            ri,ui=band.candidates(xx,body,cp.radius,ctrl.shell.h)
            counts.append(len(ri))
        r['calls'].append(dict(point=name,candidates_by_band=counts,
                               anchor_x=[raw(band.anchor_x) for band in cp.bands]))
    r['applied']=True
    return r


def comparison(doc,data,route_record):
    proof=audit.classify(doc,data)
    # The preceding guard remains separately observable, including any false exact-bit checks.
    doc['candidate_geometry']=route_record
    doc['finger_pair_comparison']=proof
    doc['anchor_resume_qualified']=proof['resume_from_registered_parent']
    return doc


def execution_scope(fn,**kw):
    if fn is not second.ParentReplay.measure:
        return later.scoped(fn,**kw)
    io.require(kw['INDEX']==3 and kw['EXTRA']==audit.KEY and kw['HERE']==HERE,
               'Different measurement scope')
    # Only the registered anchor reaches these lines. Non-anchor measurements
    # retain the complete original exact checks and cannot use this observation.
    old=("    io.save(self.here/'readback.json',plain(report))\n"
         "    io.require(report['qualified'],'Registered same-point replay did not satisfy the measured recovery comparison')")
    new=("    report=joint_compare(plain(report),data,candidate_route)\n"
         "    io.save(self.here/'readback.json',report)\n"
         "    io.require(report['anchor_resume_qualified'],'Different actual two-finger pair or registered recovery condition')")
    return later.adapted(fn,[('    before=high.traversals',
              '    before=high.traversals\n    candidate_route=prepare_candidates(self,ctrl,x,d)',1),(old,new,1)],
              prepare_candidates=preheat,joint_compare=comparison,**kw)


def run(a):
    io.require(io.module(PAIR_AUDIT) is audit,'Different force comparison')
    audit.reference()
    call=later.scoped(later.run,own=own,HERE=HERE,contract=contract,
                      scoped=execution_scope,context=context,binding=binding)
    return call(a)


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
