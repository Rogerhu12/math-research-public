"""Recover the captured native grid and resume the measured W1 matrix and field."""
import argparse
from pathlib import Path
import tempfile
import time

import numpy as np

import amplitude_H010_W1_restore_metric_and_correct_4f20805d as correction
import amplitude_nested_spectrum_4f20805d as artifacts
import capture_W1_original_native_material_grid_4f20805d as grid_capture

env=correction.environment


def require(ok,msg):
    if not ok:
        raise ValueError(msg)


def install(a,p,tmp):
    producer=p['producer']
    run,attempt,case,_,_=producer.split('/')
    base=a.base/'results'/'runs'/run/('extension-'+attempt+'-'+case)
    manifest=env.signed(base,'run.json',p['manifest_sha256'])
    root='W1_native_material_capture/'
    cap=env.signed(base/'output',root+'capture.json',p['capture_sha256'])
    original=env.signed(a.base,p['restoration_request'],p['restoration_request_sha256'])
    carrier=env.signed(a.base,original['carrier'],original['carrier_sha256'])
    cfg=env.signed(a.base,grid_capture.DEFAULT_PLAN,grid_capture.PLAN_SHA256)
    require(manifest['source_sha']==cap['source_sha']==p['producer_source'] and str(manifest['run_id'])==cap['producing_run']==run
            and str(manifest['attempt'])==cap['attempt']==attempt and manifest['case']==cap['case']==case
            and cap['entry_sha256']==env.digest(Path(grid_capture.__file__)) and cap['plan_sha256']==grid_capture.PLAN_SHA256
            and cap['captured'] and cap['original_carrier_sha256']==original['carrier_sha256']
            and manifest['solver_step']=='success' and cap['grid']==cfg['grid_filename'],
            'Capture does not identify the original material coordinate registration')
    choices=[z for z in cap['cases'] if z.get('archive_member')==cfg['grid_filename']]
    require(len(choices)==1,'Expected a unique actual native cache')
    accepted=choices[0]
    member=root+cfg['grid_filename']
    archived=manifest['outputs'][member]
    require(archived['bytes']==p['grid_bytes']==accepted['archive_bytes'] and
            archived['sha256']==p['grid_sha256']==accepted['archive_sha256']==accepted['cache_sha256'] and
            cap['cases'] and manifest['outputs'][root+'capture.json']['sha256']==p['capture_sha256'],
            'Different official native grid file')
    folder,proof=artifacts.fetch_members(a,producer,[member],tmp)
    require(proof['receipt_sha256']==p['manifest_sha256'],'Different source manifest')
    raw=folder/member
    check=grid_capture.inspect_grid(raw,raw.parent,a.grid_dir,carrier['rebuilt_native_source'],
                                    carrier['representation']['exact_material_q_groups'],cfg,True)
    require(check['archive_sha256']==archived['sha256'] and check['charts']==accepted['charts'] and
            check['candidate_native_13_sha256']==accepted['candidate_native_13_sha256'] and
            all(v['q_exact'] and v['material_exact'] for v in check['charts'].values()),
            'The four historical native tables or the thirteen capture identities changed')
    # The manifest hashes native array bytes in their stored dtype. inspect_grid also supplies float64 source identities.
    import hashlib
    def raw_sha(array):
        return hashlib.sha256(np.ascontiguousarray(array).view(np.uint8)).hexdigest()
    with np.load(a.grid_dir/cfg['grid_filename'],allow_pickle=False) as z:
        payloads={k+'.npy':raw_sha(z[k]) for k in z.files}
    require(payloads==archived['npy_raw_payload_sha256'],'Different numerical payload from the official manifest')
    record=dict(matched=True,request_sha256=a.plan_sha,original_W1=original['original_entry_sha256'],
        source_producer=producer,source_revision=manifest['source_sha'],source_manifest_sha256=p['manifest_sha256'],
        capture_sha256=p['capture_sha256'],archive_member=member,cache_sha256=archived['sha256'],
        charts=check['charts'],captured_native_13_sha256=check['candidate_native_13_sha256'],
        official_raw_member_dtypes_sha256=payloads,environment_probes=0,source_grid_integrations=0,
        source_note='Four material tensors and four radial coordinate arrays were compared to the K41 historical measurements. Other native array identities are those of the actual captured grid.')
    env.persist(a.out/'native_material_environment.json',record)
    return original


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for n in ('cache','out','grid-dir','plan'):
        parser.add_argument('--'+n,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--resume')
    parser.add_argument('--minutes',type=float,default=272.)
    parser.add_argument('--max-steps',type=int,default=75)
    a=parser.parse_args()
    p=env.signed(a.base,str(a.plan),a.plan_sha)
    require(0<a.minutes<=295 and a.max_steps>0 and
            all(env.digest(a.base/k)==v for k,v in p['sources'].items()), 'Different native recovery or whitening code')
    a.out.mkdir(exist_ok=True,parents=True)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    a.absolute_deadline=time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            original=install(a,p,Path(tmp))
        # The full-dimensional solver signs its progress against the actual workflow entry.
        correction.bound(correction.compute,__file__=__file__)(a,original)
    except Exception as exc:
        env.persist(a.out/'incomplete.json',dict(status='failed',reason=str(exc),exception=type(exc).__name__))
        raise


if __name__=='__main__':
    main()
