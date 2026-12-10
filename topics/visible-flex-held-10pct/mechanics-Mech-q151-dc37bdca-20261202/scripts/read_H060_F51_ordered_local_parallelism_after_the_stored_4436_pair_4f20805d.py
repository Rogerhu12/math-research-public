"""Read the complete F51 search after the verified independent material prefix was installed."""
import argparse
import json
from pathlib import Path
from types import FunctionType
from unittest.mock import patch
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
PHYSICAL=["scripts/contact_H060_F51_ordered_local_parallelism_after_the_stored_4436_pair_4f20805d.py","d1b212c0032e7e1ae15371af664d27c1ce2009aedbab470788c9af2f009752a9"]
TIMED=['scripts/read_H060_F51_original_atomic_material_stages_with_spline_value_reuse_4f20805d.py',
       'f51bebf9d1d70cb5ef650aba9eb483253a3c547a21115ee1c58b8b0a0f1e74cf']


def run(a):
    w=io.module(PHYSICAL)
    timed=io.module(TIMED)
    prior=io.module(timed.PREVIOUS)
    original_past=prior.past_material
    def past(p):
        records=original_past(p)
        r=w.pending(p)
        if p['continued']==r['inherited']:
            name,size,digest=r['parent']['work']
            old=records[name]
            row=r['pending']['state']
            io.require(old['member']==[name,size,digest] and old['done']==r['parent']['done']
                       and row['done']==r['measured_range'][1] and r['measured_range'][0]==old['done'],
                       'Different verified original prior cursor')
            # Only this first restore adds the signed, separately audited contribution prefix.
            # All subsequent completed physical stages read the original material pages as usual.
            records[name]=dict(old,done=row['done'],member=[name,*r['pending']['member'][1:]])
        return records
    def audit(b, module, marker, stage, out):
        p=io.doc(marker['plan'])
        r=w.pending(p)
        delivery=b.doc(w.PROOF)
        arc=r['archive']
        io.require(delivery['input']==p['ordered_material_input'] and delivery['pending']==r['pending']
                   and delivery['inherited']==r['inherited'] and delivery['parent']==r['parent']
                   and delivery['physical_inputs']==r['physical_inputs'] and delivery['archive']==arc
                   and all(delivery['execution'][k]==arc[k] for k in ('run_id','job_id','source_commit'))
                   and delivery['measured_range']==r['measured_range'] and
                   delivery['installed']==[r['parent']['work'][0],*r['pending']['member'][1:]]
                   and delivery['new_material_integrations']==delivery['new_accepted_steps']==0,
                   'Different original independent material delivery')
        row=timed.read_observations(b,module,marker,stage,out)
        row['verified_independent_material_input']=dict(source=b.read[w.PROOF], delivery=delivery)
        return row
    import inspect
    original=inspect.getsource(prior.stage_receipt)
    limit='0 <= total_new <= 128'
    io.require(original.count(limit)==1,'Different original numerical tile count check')
    scope=dict(prior.stage_receipt.__globals__,past_material=past)
    limit_by_plan="0 <= total_new <= w.POLICY['maximum_new_paired_tiles']"
    exec(compile(original.replace(limit,limit_by_plan),str(HERE)+'::actual_tile_budget','exec'),scope)
    verify=scope['stage_receipt']
    scope=dict(timed.run.__globals__,HERE=HERE,PHYSICAL=PHYSICAL,read_observations=audit)
    with patch.object(prior,'stage_receipt',verify),patch.object(prior,'past_material',past):
        return FunctionType(timed.run.__code__,scope)(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
