"""Continue the measured H.8 fixed-gap Newton search for one more block after four accepted steps."""
import argparse
from contextlib import ExitStack
import inspect
import json
import os
from pathlib import Path
import traceback
from types import SimpleNamespace
from unittest.mock import patch

import contact_H060_soft_sync_H080_fixed_free_archive_early_G5_4f20805d as archive

HERE=Path(__file__).resolve()
BASE_SHA='975f8088eadb1aa0e25821f5fe2a61f307624967a91f4d57934b24c28831d16e'
PARENT='b2c367ec890ca0b91886fcde828ecdb778622b41f5caa7287bf815773e71acef'


def install(stack,args,reg):
    archive.previous_install(stack,args,reg)
    import contact_H080_fixed_gap_local_material_relax_4f20805d as local
    from contact_F15_30deg_fine_4f20805d import raw
    archive.check(reg['physical_model']['fixture']=='H080-fixed-free' and
                  archive.shared.digest(local.__file__)==PARENT,'Different H080 fixed-gap numerical source')
    fn=local._relax
    body=inspect.getsource(fn)
    def change(before,after):
        nonlocal body
        archive.check(body.count(before)==1,'Different original fixed-gap search section')
        body=body.replace(before,after)
    def publish(control,first,x,d,current,events,start,status):
        try:
            rows=[]
            for event in events[start:]:
                if event.get('stage')!='within_control_material_search':
                    continue
                keys=('slot','attempt','material_linearization_x','x_sha256','x_after','carried_material',
                      'accepted','gain_ratio','refresh_at_next_field','failed_direction','material_and_assembly_s')
                row={k:event[k] for k in keys if k in event}
                row['trial_count']=len(event['trials'])
                row['accepted_alpha']=next((v['alpha'] for v in event['trials'] if v.get('accepted')),None)
                rows.append(row)
            key=first[2]['x_sha256']
            path=args.out/('fixed_gap_search_'+float(control.theta).hex()+'_'+key[:16]+'.json')
            data=dict(initial_x=key,current_x=raw(x),d=raw(d),theta_rad=float(control.theta),
                      operator=control.operator_identity,rule=current[2]['source_rule'],
                      projected_inf=current[2]['projected_inf'],potential_Nmm=current[0],
                      completed_accepted_slots=sum(r.get('accepted') is True for r in rows),
                      status=status,searches=rows)
            part=path.with_suffix('.part')
            part.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
            os.replace(part,path)
        except (OSError, ValueError) as exc:
            print('Fixed-gap search receipt unavailable: '+str(exc),flush=True)
    change("    stop = 'four accepted search slots'", "    start_events=len(events)\n    stop='eight accepted search slots'")
    change("    for slot in range(4):", """    for slot in range(8):
        if slot==4:
            # Every earlier slot returned after verifying the accepted true G5 trial.
            publish(control,first,x,d,current,events,start_events,'first four accepted; starting second block')""")
    change("        if control.allowed(current[2]):\n            return x, d, current",
           """        if control.allowed(current[2]):
            publish(control,first,x,d,current,events,start_events,'stationary on original rule')
            return x, d, current
        publish(control,first,x,d,current,events,start_events,'accepted search step')""")
    change("    fallback = _GradientFallback(control, stop)",
           "    publish(control,first,x,d,current,events,start_events,stop)\n    fallback = _GradientFallback(control, stop)")
    scope=dict(fn.__globals__,publish=publish)
    exec(compile(body,str(HERE)+'::fixed_gap_physical','exec'),scope)
    stack.enter_context(patch.object(local,'_relax',scope['_relax']))


def run(a):
    archive.check(archive.shared.digest(archive.__file__)==BASE_SHA,'Different verified full-archive continuation')
    previous=archive.previous
    with ExitStack() as stack:
        stack.enter_context(patch.object(archive,'previous_install',previous.install,create=True))
        stack.enter_context(patch.object(archive,'previous',SimpleNamespace(**dict(vars(previous),install=install))))
        stack.enter_context(patch.object(archive,'HERE',HERE))
        return archive.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('registration','cache','grid-dir','out','resume'):
        parser.add_argument('--'+name,type=Path,required=True)
    for name in ('registration','resume'):
        parser.add_argument('--'+name+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        archive.shared.save(args.out/('failure_'+args.stage+'.json'),dict(type=type(exc).__name__,error=str(exc),
                            trace=traceback.format_exc()[-6000:]))
        raise
