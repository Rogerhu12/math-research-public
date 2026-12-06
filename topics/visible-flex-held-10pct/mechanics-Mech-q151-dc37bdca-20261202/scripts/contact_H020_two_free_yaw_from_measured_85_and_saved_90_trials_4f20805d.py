"""Continue the two thin free-yaw histories from their saved 90 degree trials."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import traceback
from types import FunctionType
from unittest.mock import patch

import contact_H020_free_H080_fixed_sync_from_signed_sequential_material_fields_4f20805d as previous


HERE=Path(__file__).resolve()
SOURCE='9d17b7a4f91e60976af4fad44c01ddf5c67c9bdbfa42051f92650b23f733332e'
RECEIPT='4b14898eebd91156532d0f570789545031a23772ceb47442517b3ac60a55c570'
require=previous.check


def actual_stop(a,reg,z,names,history,pointer_raw,deaths):
    if any(item.get('type')=='TimeoutError' for _,item in deaths):
        return True
    path, expected = reg['source_formal']
    raw = (previous.ROOT / path).read_bytes()
    require(expected == RECEIPT == sha256(raw).hexdigest() and not deaths, 'Different source readback or recorded failure')
    formal, = [row for row in json.loads(raw)['cases'] if row['original_archive']['archive_id'] == reg['archive_id']]
    original = formal['original_archive']
    for field in ('job_id','run_id','source_commit','archive_id','archive_sha256','archive_bytes'):
        require(original[field] == reg[field], 'Different source archive field: ' + field)
    springs = reg['spring_coordinates']
    require(formal['thickness_mm'] == .2 and formal['lower_pole'] == 'free_yaw' and
            reg['physical_model']['fixture'] == [.2,formal['waist'],'free'] and (formal['waist'],springs) in
            (('fixed',0),('compliant',2)) and formal['observed_stops'] == {} and
            reg['producer_entry'][1] == SOURCE and sha256(pointer_raw).hexdigest() ==
            reg['pointer_sha256'] == formal['verified_original_pointer']['sha256'] and
            reg['accepted_count'] == formal['accepted_count'] == 18 and set(map(int,history['nodes'])) == set(range(18)),
            'Different thin grip, numerical stop or measured prefix')
    row=history['nodes']['17']
    last=history['candidates']['17/'+row['selected']]
    key='18/source_predecessor'
    current=history['candidates'][key]
    pending=formal['next_candidates'][key]
    require(last['completed'] and last['state']==formal['current_endpoint'].removeprefix('path_objects/') and
            set(k for k,v in history['candidates'].items() if v['index']==18)=={key} and
            all(current.get(k)==v for k,v in pending.items()) and current['completed'] is False and
            current['rule']=='g5t512' and (current['seed_x'],current['seed_d'])==(last['x_sha256'],last['d_sha256']) and
            'path_objects/'+current['state'] in names and 'materials/saved_g5_'+current['x_sha256']+'.npz' in names and
            not any(Path(k).name.startswith('failure') and k.endswith('.json') for k in names),
            'Different incomplete control or missing original field')
    previous.history.old.shared.save(a.out/'actual_incomplete_90_source.json',dict(
        archive=reg['archive_sha256'],pointer=reg['pointer_sha256'],accepted_count=18,
        last_endpoint=formal['current_endpoint'],observed_failure_documents=[],pending=pending,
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
