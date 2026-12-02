"""Recheck H150 free-path audit tables against the producer receipt, saved JSON and compressed readbacks.

python scripts/free_paths_verify_observed_4f20805d.py results/free_paths_H150_h010_K17_readback_audit_4f20805d.json
The archive digest is GitHub metadata. The checkpoint payload hashes are signed by the run receipt.
"""
import argparse
import gzip
import hashlib
import json
from math import isclose
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent


def sha(data):
    return hashlib.sha256(data).hexdigest()


def signed(path, expected):
    data = path.read_bytes()
    if sha(data) != expected:
        raise ValueError('File SHA-256 mismatch: '+str(path))
    return json.loads(gzip.decompress(data) if path.suffix == '.gz' else data)


def read_path(run_path, run, summary):
    files = run['outputs']
    for prefix in ('source','readback'):
        name = summary[prefix+'_output']
        if files[name]['sha256'] != summary[prefix+'_sha256']:
            raise ValueError(name+' differs from original manifest')
    native = signed(run_path.parent/'output'/summary['source_output'],summary['source_sha256'])
    fixed = signed(run_path.parent/'output'/summary['readback_output'],summary['readback_sha256'])
    states, rows = native['states'],fixed['records']
    if not (fixed['complete'] and len(rows)==len(states)==fixed['planned_states']==summary['states']):
        raise ValueError('Incomplete state coverage')
    if not (native['checkpoint_signature']==fixed['request']['checkpoint_signature']==summary['checkpoint_signature']
            and fixed['request']['path_sha256']==summary['source_sha256']
            and fixed['producer']==native['provenance'] and fixed['producer']['source_revision']==run['source_sha']
            and fixed['request']['source_sha256']==summary['reader_source_sha256']
            and fixed['request']['geometry_sha256']==summary['geometry_source_sha256']):
        raise ValueError('Producer, model, geometry or reader identity differs')
    prefix = native['checkpoint_signature'][:16]
    members = {k.split('/')[-1]:v for k,v in files.items() if '/'+prefix+'/' in k and k.endswith('.npz')}
    if len(members)!=len(states):
        raise ValueError('Checkpoint member count differs')
    counts = dict.fromkeys(('npz','x','parent_link','parent_payload','record_payload','identities',
                            'global_2pct','regional_2pct','fine_projected_gradient','native_stationary',
                            'coarse_projected_gradient','all_three_field_checks'),0)
    worst = None
    coarse_max = 0.
    parent = 'natural-A'
    global_fail,regional_fail = {},{}
    for i,(s,r) in enumerate(zip(states,rows)):
        if native['kind']=='amplitude' and s['index']==0:
            parent=f"initial-{s['branch']}-{s['degree']:g}"
        entry = members[r['filename']]
        raw = entry['npy_raw_payload_sha256']
        h = lambda value:sha(value.encode('utf-32le'))
        checks = dict(npz=entry['sha256']==r['npz_sha256'],x=raw['x.npy']==r['x_sha256'],
                      parent_link=parent==r['parent'],parent_payload=h(parent)==raw['parent.npy'],
                      record_payload=h(json.dumps(s,allow_nan=False))==raw['record.npy'],
                      identities=r['ordinal']==i and all(r[k]==s[k] for k in ('branch','degree','index','target_mm')))
        if not all(checks.values()):
            raise ValueError(f"Checkpoint identity failed at {i}: {checks}")
        for key in checks:
            counts[key] += 1
        parent = r['x_sha256']
        for key,flag in [('global_2pct',r['global_2pct']),('regional_2pct',r['regional_2pct']),
                ('native_stationary',s['stationary']),('fine_projected_gradient',r['fine_residual_within_native_gate']),
                ('coarse_projected_gradient',r['projected_gradient_coarse']['projected_inf']<=native['stationarity_gate']),
                ('all_three_field_checks',r['global_2pct'] and r['regional_2pct'] and r['fine_residual_within_native_gate'])]:
            counts[key]+=int(flag)
        coarse_max = max(coarse_max,r['projected_gradient_coarse']['projected_inf'])
        if worst is None or r['projected_gradient_fine']['projected_inf']>worst['value']:
            worst=dict(value=r['projected_gradient_fine']['projected_inf'],branch=r['branch'],index=r['index'],
                       degree=r['degree'],native=r['saved_projected_gradient'],target_mm=r['target_mm'])
        for key,v in r['global_comparison'].items():
            if v is not None and v>.02:
                global_fail[key]=global_fail.get(key,0)+1
        for key in r['failed_regional_metrics']:
            regional_fail[key]=regional_fail.get(key,0)+1
    if ({k:counts[k] for k in summary['counts']} != summary['counts']
            or summary['worst_fine_projected_gradient'] != worst
            or summary['global_metric_failures'] != global_fail or summary['regional_metric_failures'] != regional_fail
            or not isclose(coarse_max,summary['maximum_coarse_projected_gradient'],rel_tol=2e-13,abs_tol=1e-15)):
        raise ValueError('Published state counts or gradient extrema differ')
    print(native['kind'], len(rows), 'checkpoint chains verified;', counts, flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('audit',type=Path)
    parser.add_argument('--base',type=Path,default=BASE)
    args=parser.parse_args()
    audit=json.loads(args.audit.read_text())
    spec=audit['source']
    run_path=args.base/'results'/'runs'/spec['run_id']/('extension-1-'+spec['case'])/'run.json'
    run=signed(run_path,spec['receipt_sha256'])
    if (str(run['run_id']),str(run['attempt']),run['case'],run['source_sha'],run['solver_step']) != (
            spec['run_id'],spec['attempt'],spec['case'],spec['source_commit'],'success'):
        raise ValueError('Run identity differs')
    for summary in audit['paths']:
        read_path(run_path,run,summary)


if __name__=='__main__':
    main()
