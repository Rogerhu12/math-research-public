"""Resume an archived neighbouring trial using the actual corresponding registered parent.

The first and second registrations keep their original scope. A later parent
must have an audited complete state and a particular unfinished pair. The
state and work are signed separately. No lookup by nearest field is used.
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

import contact_H080_neighbours_resume_the_registered_second_parent_and_its_paired_work_4f20805d as second
import inspect
import textwrap
from types import FunctionType, SimpleNamespace

HERE=Path(__file__).resolve()
SECOND=["scripts/contact_H080_neighbours_resume_the_registered_second_parent_and_its_paired_work_4f20805d.py","969f09b16ada954be8f359c0e2bba6a152d793a8f934f96a6ddaf86cdaab218c"]
ROOT_PLANS={265:["parameters/contact_H080_free265_resume_the_registered_second_parent_and_505_paired_tiles_4f20805d.json","a9156b0197ed5c2a04627dffab630caf32dd18591721999ce86e5cbaaa76ffb1"],
            275:["parameters/contact_H080_free275_resume_the_registered_second_parent_and_3827_paired_tiles_4f20805d.json","037606aac6ada5c05576236e5a1e9d5b1693a8991f9375badd1447a36b8058af"]}
TAG='registered_further_parent_'
POLICY='q151-H080-specific-later-accepted-pair-v1'
raw,arrays,signature=second.raw,second.arrays,second.signature


def own():
    return [HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)]


def scoped(fn,**kw):
    f=FunctionType(fn.__code__,dict(fn.__globals__,**kw),fn.__name__,fn.__defaults__,fn.__closure__)
    f.__kwdefaults__=fn.__kwdefaults__
    return f


def adapted(fn,edits,**kw):
    before=src=textwrap.dedent(inspect.getsource(fn))
    for a,b,count in edits:
        io.require(src.count(a)==count,'Different registered material replay checkpoint')
        src=src.replace(a,b)
    undo=src
    for a,b,count in reversed(edits):
        io.require(undo.count(b)==count,'Ambiguous registered replay checkpoint')
        undo=undo.replace(b,a)
    io.require(undo==before,'Changed numerical replay code')
    env=dict(fn.__globals__,**kw)
    exec(compile(src,str(HERE)+'::'+fn.__name__,'exec'),env)
    return env[fn.__name__]


def contract(p):
    io.require(io.module(SECOND) is second and p['entry']==own() and second.DISPATCH==DISPATCH,
               'Different physical replay sources')
    base=io.doc(ROOT_PLANS[p['degree']])
    clean={k:v for k,v in p.items() if k not in ('entry','continued') and not k.startswith(TAG)}
    io.require(clean=={k:v for k,v in base.items() if k not in ('entry','continued')} and
               base['entry']==SECOND,'Changed original physical or source inputs')
    second.settings(base)
    keys=sorted(k for k in p if k.startswith(TAG))
    io.require(keys and all(re.fullmatch(TAG+r'[0-9]{4}',k) and int(k[-4:])>=3 for k in keys),
               'No specific registered continuation')
    return base,keys


def binding(p,key):
    spec=io.doc(p[key])
    index=int(key[-4:])
    old=spec['source']
    prior=io.doc(old['readback'])
    cur=prior['current']
    anchor=io.doc(old['plan'])
    io.require(spec['schema']==POLICY and spec['index']==index and spec['degree']==p['degree'] and
               anchor['degree']==p['degree'] and anchor['entry'] in (SECOND,own()) and
               prior['archive_read_complete'] is True and prior['accepted_parent_recovery']['qualified_replays']>=1
               and prior['same_point_recovery']['qualified_replays']>=1 and
               (prior['physical'],prior['physical_job'],prior['original_archive'])==
               (old['plan'],old['job'],old['archive']) and
               cur['accepted_new_steps']==index and cur['source']==spec['state'] and
               prior['stop']['type']=='TimeoutError' and cur['original_scale_stationary'] is False,
               'Different archived nonstationary parent or actual material stop')
    ref=spec['material_readback']
    path=io.signed(ref)
    io.require([Path(ref[0]).name,path.stat().st_size,ref[1]] in prior['material']
               and Path(ref[0]).parent==Path(old['readback'][0]).parent,
               'Unregistered material page')
    pending,=[r for r in io.doc(ref)['records'] if r['member']==spec['work']]
    owner=pending['owner']
    io.require(pending['total']==4436 and 0<pending['done']<4436 and owner['index']==index and
               re.fullmatch('search/step_%04d/group_[0-9]{3}/work.npz'%index,spec['work'][0]) and
               owner['parent']==cur['source'][2] and owner['operator']==cur['actual']['operator_identity'] and
               len(owner['points'])==len(owner['alphas'])==2 and owner['alphas'][0]>0 and
               owner['alphas'][1]==.5*owner['alphas'][0],'Different original pair or physical owner')
    return spec,prior,pending


def context(p,key,saved,direction_ref):
    spec,prior,pending=binding(p,key)
    cur=prior['current'];idx=spec['index']
    io.require(direction_ref[0]=='search/directions/%d.npz'%idx and
               raw(saved['gs']+saved['gc'])==raw(saved['physical'])==cur['actual']['physical_total'] and
               raw(saved['gd']+saved['d'])==raw(saved['travel'])==cur['actual']['travel_total'] and
               [raw(saved[k]) for k in ('x','d','gs','gc')]==
               [cur['x'],cur['d'],cur['shell_gradient'],cur['actual']['contact_gradient']],
               'Different registered parent payload')
    binding_raw=dict(zip(('x','d','shell_gradient','saved_contact','saved_physical','saved_travel',
                          'saved_contact_travel'),(raw(saved[k]) for k in
                          ('x','d','gs','gc','physical','travel','gd'))))
    evidence=dict(source_binding=dict(expected_saved_raw=binding_raw),differences=dict(contact=None,physical=None))
    verify=scoped(second.verify_direction,INDEX=idx)
    root='search/registered_later_%04d'%idx
    spec=dict(spec,direction=direction_ref,accepted_readback=spec['source']['readback'])
    return SimpleNamespace(INDEX=idx,EXTRA=key,SEED=root+'_inputs',REPLAYS=root+'_replays',
        POLICY=POLICY,raw=raw,verify_direction=verify,verify_work=second.verify_work,
        vector_comparison=second.vector_comparison,energy_comparison=second.energy_comparison,
        norminf=second.norminf,norm2=second.norm2,
        spec=spec,prior=prior,evidence=evidence,pending=pending,
        settings=lambda unused:(None,prior,evidence,pending))


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(ref)
    io.FIXED={r['path']:r for r in p['fixed_sources']}
    io.CACHE=a.grid_dir/'fixed_source'
    base,keys=contract(p)
    original=io.module(second.ORIGINAL)
    io.require(original.DISPATCH==DISPATCH and a.minutes==270,'Changed numerical execution')
    parent=second.ParentReplay
    key=keys[-1]
    spec,prior,pending=binding(p,key)
    idx=spec['index']
    old=p['continued']
    previous=io.doc(old['plan'])
    if key not in previous:
        io.require(old==spec['source'] and
                   {k:v for k,v in previous.items() if k not in ('entry','continued')}==
                   {k:v for k,v in p.items() if k not in ('entry','continued',key)} and
                   previous['entry']==(SECOND if len(keys)==1 else own()),
                   'Different first continuation of an unfinished group')
    else:
        io.require(previous['entry']==own() and
                   {k:v for k,v in previous.items() if k!='continued'}==
                   {k:v for k,v in p.items() if k!='continued'},'Different repeated continuation')
    verify=io.doc(old['readback'])
    io.require(verify['archive_read_complete'] is True and
               verify['current']['source']==prior['current']['source'] and
               verify['current']['accepted_new_steps']==idx,'Changed pending parent')
    restore_original=io.restore

    class Replay(parent):
        def __init__(self):
            self.a,self.p,self.original=a,p,original
            self.prior,self.pending=prior,pending
            self.original_search,self.original_direction=original.search,original.direction_at
            self.active=None
            self.state=prior['current']['source'][2]

        def restore(self,request,args,transport):
            io.require(request==p and args is a,'Different actual continuation')
            # The signed old plan must be used for the original origin and input comparison.
            restore_original(dict(previous,continued=old),a,transport)
            earlier=parent(a,base,original,restore_original)
            second.previous.ParentReplay(a,earlier.base,original,restore_original).protect_original_input()
            earlier.protect_original_input()
            for tag in keys:
                reg,root,_=binding(p,tag)
                loc=a.out/io.safe(root['current']['source'][0])
                io.require(signature(a.out,loc)==root['current']['source'],'Different immutable state')
                direct=a.out/'search/directions'/('%d.npz'%reg['index'])
                c=context(p,tag,arrays(loc),signature(a.out,direct))
                obj=self if tag==key else object.__new__(Replay)
                obj.a,obj.p,obj.spec,obj.evidence,obj.prior,obj.pending=a,p,c.spec,c.evidence,c.prior,c.pending
                scoped(parent.protect_original_input,EXTRA=tag,SEED=c.SEED,verify_direction=c.verify_direction)(obj)
            self.here=a.out/c.REPLAYS/(os.environ['GITHUB_RUN_ID']+'_'+os.environ['GITHUB_RUN_ATTEMPT'])
            self.measure=scoped(parent.measure,HERE=HERE,EXTRA=key,INDEX=idx,POLICY=POLICY).__get__(self)
            fn=adapted(parent.direction,[("folder/'directions/2.npz'","folder/REGISTERED_DIRECTION",1)],
                       REGISTERED_DIRECTION='directions/%d.npz'%idx,SEED=c.SEED,
                       verify_direction=c.verify_direction,POLICY=POLICY)
            self.direction=fn.__get__(self)

    recovery=Replay()
    with patch.object(io,'restore',recovery.restore),patch.object(original,'search',recovery.search),patch.object(original,'HERE',HERE):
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
