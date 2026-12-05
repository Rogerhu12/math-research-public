"""Use the retained Cartesian adjoint at the next actual H6 fixed/sync or soft/free state."""
import inspect
import json
from pathlib import Path
from types import FunctionType

import contact_H060_measured_first_return_from_complete_archive_4f20805d as previous


HERE = Path(__file__).resolve()
PREVIOUS = 'b2b293928ad1f1f1de4909b07408cbb2e95c47a58bb4ef9222b54a0938323159'
RETAINED = '6337a1798c205d527392435b56f6b475ce00179ea98ae6c827cd545d0b1c731f'
check,digest = previous.check,previous.digest


def changed(function, before, after, **names):
    body = inspect.getsource(function)
    check(body.count(before) == 1, 'Different measured H6 continuation implementation')
    scope = dict(function.__globals__, **names)
    exec(compile(body.replace(before,after),str(HERE)+'::'+function.__name__,'exec'),scope)
    return scope[function.__name__]


def prior_timing(a, plan):
    """Report measurements already present in the verified parent ZIP."""
    from hashlib import sha256
    from zipfile import ZipFile
    r=plan['actual_archive']
    result=dict(parent_run=r['run_id'],archive_id=r['archive_id'],archive_sha256=r['archive_sha256'],
                material_calls=None,material_refreshes=None)
    path=a.grid_dir/('original_'+str(r['archive_id'])+'.zip')
    try:
        with ZipFile(path) as bundle:
            names=set(bundle.namelist())
            for member,key in (('actual_material_search_call_times.json','material_calls'),
                               ('material_tangent_refreshes.json','material_refreshes')):
                if member not in names:
                    continue
                raw=bundle.read(member)
                doc=json.loads(raw)
                item=dict(source_member=member,bytes=len(raw),sha256=sha256(raw).hexdigest())
                if key=='material_calls':
                    item['clock']=doc['clock']
                    item['scope']=doc['scope']
                    sums={}
                    for name,labels in doc['calls'].items():
                        for label,values in labels.items():
                            row=sums.setdefault(label,{})
                            for metric,value in values.items():
                                row[metric]=row.get(metric,0)+value
                    item['totals_by_distinct_call_kind']=sums
                    item['source_control_groups']=len(doc['calls'])
                else:
                    for field in ('source_sha256','source_bytes','source_lines','invalid_lines',
                                  'total_refreshes','omitted_refreshes','reason_counts'):
                        item[field]=doc[field]
                result[key]=item
        previous.owner.save(a.out/'previous_actual_material_call_times.json',result)
        print('PREVIOUS_ACTUAL_MATERIAL_CALL_TIMES '+json.dumps(result,separators=(',',':'),allow_nan=False),flush=True)
    except (OSError,KeyError,TypeError,ValueError) as exc:
        print('PREVIOUS_ACTUAL_MATERIAL_TIMES_UNAVAILABLE',str(exc),flush=True)


def run(args):
    check(digest(previous.__file__) == PREVIOUS and digest(args.plan) == args.plan_sha256 and
          digest(HERE.with_name('contact_639_retained_cartesian_cross_adjoint_4f20805d.py')) == RETAINED,
          'Different actual archive or retained Cartesian adjoint')
    plan=json.loads(args.plan.read_bytes())
    source=plan['actual_archive']['producer_entry']
    programs={'scripts/'+Path(previous.__file__).name:PREVIOUS,'scripts/'+HERE.name:digest(HERE)}
    check(programs.get(source[0]) == source[1], 'Different measured predecessor execution')
    old_program = "['scripts/'+HERE.name,digest(HERE)]"
    this_program = "['scripts/'+receiving_entry.name,digest(receiving_entry)]"
    checked_restore = changed(previous.restore,old_program+') and',old_program+', '+this_program+') and',
                      receiving_entry=HERE)
    def restore(a, p, old):
        checked_restore(a,p,old)
        prior_timing(a,p)
    hook = '        carry.install(stack)'
    measured = changed(previous.follow_measured,hook,
        hook+'\n        from contact_639_retained_cartesian_cross_adjoint_4f20805d import install as retained'
        +'\n        retained(stack,a.out)')
    # The original run dispatches the profile child from HERE and installs its two named callbacks.
    active=FunctionType(previous.run.__code__,dict(previous.run.__globals__,HERE=HERE,restore=restore,follow_measured=measured),
                        previous.run.__name__,previous.run.__defaults__,previous.run.__closure__)
    return active(args)


if __name__=='__main__':
    import argparse
    import traceback
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        previous.owner.save(args.out/('failure_'+args.stage+'.json'),dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-4000:]))
        raise
