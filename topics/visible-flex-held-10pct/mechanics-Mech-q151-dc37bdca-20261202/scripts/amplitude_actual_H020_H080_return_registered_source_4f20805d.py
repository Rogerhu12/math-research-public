"""Resume an actual H.2 or H.8 return field using its registered Git manifest and measured source arrays."""
import argparse
from pathlib import Path
import hashlib
import importlib
import inspect
import json

import amplitude_actual_history_mapped_return_search_4f20805d as transport


def registered_manifest(path,parent,out):
    raw=path.read_bytes()
    stored=parent['manifest']
    git=hashlib.sha1(b'blob '+str(len(raw)).encode('ascii')+b'\0'+raw).hexdigest()
    checksum=hashlib.sha256(raw).hexdigest()
    transport.require(len(raw)==stored['bytes'] and git==stored['git_blob_sha1'],
                      'The actual continuation manifest differs from the registered Git object')
    (out/'continuation_manifest_replay.json').write_text(json.dumps(dict(producer=parent['producer'],
        bytes=len(raw),git_blob_sha1=git,sha256=checksum),indent=2)+'\n')
    return True


def main():
    parser=argparse.ArgumentParser(add_help=False)
    parser.add_argument('--plan',required=True,type=Path)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    args,_=parser.parse_known_args()
    plan=args.plan if args.plan.is_absolute() else args.base/args.plan
    transport.require(transport.cached.sha(plan)==args.plan_sha,'Different actual history plan')
    p=json.loads(plan.read_bytes())
    spec=p['fixed_sample_transport']['actual_return_search']
    choices={.2:'amplitude_actual_iteration_cached_history_4f20805d',
             .8:'amplitude_H080_actual_zero_face_history_4f20805d'}
    module=choices[p['h_mm']]
    transport.require(spec['previous_driver']==module+'.py' and
        transport.cached.sha(__file__)==spec['source_operators'][Path(__file__).name] and
        transport.cached.sha(Path(transport.__file__))==spec['source_operators'][Path(transport.__file__).name],
        'Changed registered return-stage adapter')
    previous=importlib.import_module(module)
    text=inspect.getsource(transport.attached)
    old="cached.sha(path)==saved_parent['manifest_sha256']"
    transport.require(text.count(old)==1,'The original manifest validation point changed')
    scope=dict(transport.attached.__globals__,registered_manifest=registered_manifest)
    exec(compile(text.replace(old,'registered_manifest(path,saved_parent,a.out)'),
                 transport.__file__+'::registered_Git_manifest','exec'),scope)
    transport.bind(transport.run,attached=scope['attached'])(previous,__file__)


if __name__=='__main__':main()
