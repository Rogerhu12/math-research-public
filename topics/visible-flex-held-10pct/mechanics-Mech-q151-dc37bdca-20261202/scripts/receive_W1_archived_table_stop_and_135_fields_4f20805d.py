"""Replay the actual native-table stop and the source-angle measurements for 135 positive-amplitude fields."""
import argparse
import csv
import hashlib
import json
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check(ok,msg):
    if not ok:
        raise ValueError(msg)


def receive(base,p):
    out={}
    for tag,s in p.items():
        root=base/s['directory']
        mb=(root/'run.json').read_bytes()
        m=json.loads(mb)
        check(digest(mb)==s['manifest_sha256'] and str(m['run_id'])==str(s['run_id']) and
              m['case']==s['directory'].split('extension-1-')[-1] and m['source_sha']==s['production_revision'],
              'Changed original workflow')
        def payload(k):
            b=(root/'output'/k).read_bytes()
            check(digest(b)==m['outputs'][k]['sha256']==s['files'][k] and len(b)==m['outputs'][k]['bytes'],
                  'Changed original numerical member '+k)
            return b
        d={k:json.loads(payload(k)) for k in s['files'] if k.endswith('.json')}
        if tag=='W1':
            env=d['native_material_environment.json'];f=d['W1_physical_failure.json'];stop=d['incomplete.json']
            check(env['matched'] and len(env['charts'])==4 and len(env['official_raw_member_dtypes_sha256'])==12 and
                  all(z['q_exact'] and z['material_exact'] for z in env['charts'].values()) and
                  stop['reason']==f['reason']=='Changed one of four official material source tables' and
                  f['frames'][-2]['function']=='_block' and f['frames'][-2]['line']==88 and
                  'restored_W1_reference.json' not in m['outputs'], 'Different physical stage')
            out[tag]=dict(s,captured_grid=env['cache_sha256'],four_original_tables=env['charts'],
                    prior_source_grid_payloads_exact=True,stop=stop,actual_failure_frames=f['frames'],
                    this_run_new_equilibria=0,added_W1_physical_reference_blocks=0)
            continue
        sm=d['angular_path_summary.json'];so=d['angular_source.json']
        data=payload('angular_path_fields.csv')
        rows=list(csv.DictReader(data.decode().splitlines()))
        allg=('original_signed_stationary','even_replay_stationary','combined_stationary')
        check(sm['contract']==so['contract'] and sm['fields_csv_sha256']==digest(data) and
              so['original_even_source_blocks_reintegrated']==0 and so['first_variation_at_same_field'] and
              so['even_rule']['axes']==so['odd_rule']['axes'] and
              len({q['point'] for q in rows})==len(rows)==sm['points']==sm['passing_combined_stationarity']==135 and
              all(q[k].lower()=='true' for q in rows for k in allg),'Different same-field integral')
        result={}
        for k,t in sm['numerical_comparisons'].items():
            failed={}
            for q in rows:
                lo,hi=float(q[k+'_128']),float(q[k+'_256']);diff=abs(hi-lo)
                check(hi!=0 and diff==float(q[k+'_absdiff']) and diff/abs(hi)==float(q[k+'_relative_to_256']),
                      'Different fine-denominator computation')
                if diff/abs(hi)>.02:
                    failed[q['point']]=dict(x_sha256=q['x_sha256'],G5_128=lo,G5_256=hi,
                            absolute_difference=diff,relative_to_abs_256=diff/abs(hi))
            check(135-len(failed)==t['passed_2pct'] and t['fine_nonzero']==135 and not t['zero_denominator_absolute_differences'],
                  'Wrong numerical exception count')
            result[k]=dict(passed=t['passed_2pct'],maximum=t['maximum_relative_to_abs_256'],failed=failed)
        out[tag]=dict(s,original_signed_fields=135,angular_source_stationary_256=135,
               max_full_and_retained_normalized_force=max(max(float(q[k]) for k in
                       ('combined_full_grad_inf','combined_retained_grad_inf')) for q in rows),
               results=result,physical_scope='H150 original48 L2/M5/F15, fixed amplitude; G5 native meridians, 128/256 angles',
               accepted_old_even_reintegrations=0,new_equilibria=0)
    return out


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('base','registration','out'): ap.add_argument('--'+k,required=True,type=Path)
    a=ap.parse_args()
    a.out.write_text(json.dumps(receive(a.base,json.loads(a.registration.read_bytes())),indent=2,allow_nan=False)+'\n')
