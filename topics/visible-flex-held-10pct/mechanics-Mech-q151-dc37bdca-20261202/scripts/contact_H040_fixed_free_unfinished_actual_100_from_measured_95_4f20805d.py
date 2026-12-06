"""Continue the H040 fixed-gap path at its saved 100 degree predecessor trial."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import traceback
from types import FunctionType
from unittest.mock import patch

import contact_H040_fixed_free_H080_soft_sync_from_both_actual_232_sources_4f20805d as previous


HERE=Path(__file__).resolve()
SOURCE='29d2c663aac84880089b598d26b88f4c1d2bd697cdda09578d37347fef13b18a'
ARCHIVE='c783a73a6f0c830e00693b9020dfccf2eb439c4f6d10b43f21bc533e0c7c1027'
POINTER='7aa3f883b42e2181722b9d7c0c5d94569763fd5a5a2701a6f1249d3cd4f06b7e'
require=previous.check


def actual_stop(a,reg,z,names,history,pointer_raw,deaths):
    if any(item.get('type')=='TimeoutError' for _,item in deaths):
        return True
    require(not deaths and reg['archive_id']==15983336328 and reg['archive_sha256']==ARCHIVE and
            reg['producer_entry'][1]==SOURCE and sha256(pointer_raw).hexdigest()==reg['pointer_sha256']==POINTER and
            reg['physical_model']['fixture']=='H040-fixed-free' and reg['spring_coordinates']==0 and
            reg['accepted_count']==20 and set(map(int,history['nodes']))==set(range(20)),
            'Different archive, numerical stop or measured prefix')
    count=reg['accepted_count']
    row=history['nodes'][str(count-1)]
    last=history['candidates'][str(count-1)+'/'+row['selected']]
    current=history['candidates'][str(count)+'/source_predecessor']
    pending=reg['verified_candidate']
    require(last['completed'] and last['state']==reg['last_endpoint'].removeprefix('path_objects/') and
            set(k for k,v in history['candidates'].items() if v['index']==count)=={str(count)+'/source_predecessor'} and
            all(current.get(k)==v for k,v in pending.items()) and current['completed'] is False and
            current['rule']=='g5t512' and (current['seed_x'],current['seed_d'])==(last['x_sha256'],last['d_sha256']) and
            'path_objects/'+current['state'] in names and 'materials/saved_g5_'+current['x_sha256']+'.npz' in names and
            not any(Path(k).name.startswith('failure') and k.endswith('.json') for k in names),
            'Different incomplete control or missing numerical field')
    previous.history.old.shared.save(a.out/'actual_incomplete_100_source.json',dict(
        archive=reg['archive_sha256'],pointer=POINTER,accepted_count=count,
        last_endpoint=reg['last_endpoint'],observed_failure_documents=[],pending=pending,
        numerical_stop_reason=None,material_rule=current['rule']))
    return True


def run(a):
    require(previous.digest(Path(previous.__file__).read_bytes())==SOURCE and
            previous.digest(a.resume.read_bytes())==a.resume_sha256,'Different original numerical entry or archive request')
    request=json.loads(a.resume.read_bytes())
    source=previous.ROOT/request['producer_entry'][0]
    require(request['producer_entry'][1] in (SOURCE,previous.digest(HERE.read_bytes())) and
            previous.digest(source.read_bytes())==request['producer_entry'][1],'Different physical producer')
    old=previous.history.old
    changed=old.changed
    line="require(any(v.get('type')=='TimeoutError' for n,v in deaths),'Different numerical stop')"
    def with_stop(function, replacements, **scope):
        if function is old.previous.restore_archive:
            replacements=[*replacements,(line,"require(actual_stop(a,reg,z,names,h,pointer_raw,deaths),'Different numerical stop')")]
            scope['actual_stop']=actual_stop
        return changed(function,replacements,**scope)
    target=previous.run
    env=dict(target.__globals__,__file__=str(source))
    bound=FunctionType(target.__code__,env,target.__name__,target.__defaults__,target.__closure__)
    with patch.object(old,'changed',with_stop):
        return bound(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for field in ('registration','resume','cache','grid-dir','out'):
        parser.add_argument('--'+field,type=Path,required=True)
    for field in ('registration','resume'):
        parser.add_argument('--'+field+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,choices=range(145),default=144)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    opts=parser.parse_args()
    try:
        raise SystemExit(run(opts))
    except Exception as error:
        opts.out.mkdir(parents=True,exist_ok=True)
        previous.history.old.shared.save(opts.out/'failure_chronological_archive.json',dict(
            type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-6000:]))
        raise
