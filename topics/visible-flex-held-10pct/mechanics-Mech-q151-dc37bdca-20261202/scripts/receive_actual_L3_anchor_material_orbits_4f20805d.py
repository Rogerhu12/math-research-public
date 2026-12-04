"""Read the signed G5 source-angle comparisons of 15 actual L3 fields."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(ok, message):
    if not ok:
        raise ValueError(message)


def receive(root, item):
    folder = root/'results'/'runs'/str(item['run_id'])/('extension-1-'+item['case'])
    manifest = folder/'run.json'
    check(sha(manifest)==item['manifest_sha256'], 'Changed Actions receipt')
    m = json.loads(manifest.read_bytes())
    check(m['solver_step']=='success' and m['source_sha']==item['source_revision']
          and int(m['run_id'])==item['run_id'] and m['case']==item['case'] and m['script_sha256']==item['entry_sha256'],
          'Different original worker, run or case')
    members = {}
    for name,expected in item['outputs'].items():
        f = folder/'output'/name
        check(f.stat().st_size==m['outputs'][name]['bytes'] and sha(f)==expected==m['outputs'][name]['sha256'],
              'Changed array-free angular output '+name)
        members[name] = f
    d = json.loads(members['angular_anchors.json'].read_bytes())
    check(d['signed_csv_sha256']==item['outputs']['angular_observables.csv'] and d['source_size']==item['size']
          and d['field_count']==len(d['states'])==item['count'] and d['new_equilibria']==d['new_deformed_hessians']==0
          and d['radial_displacement_dictionary']=='L3/F15/M5', 'Controls or count differ')
    with members['angular_observables.csv'].open(newline='') as stream:
        records = list(csv.DictReader(stream))
    rows = {(r['label'],r['quantity']):r for r in records}
    check(len(rows)==len(records)==12*item['count'], 'Incomplete angular quantity table')
    largest,entries,untested = {},{},[]
    evaluated = passed = total_stationary = 0
    for name,s in d['states'].items():
        check(s['old_field_unchanged'] and s['old_128_stationary'] and not s['new_deformed_stability'],
              'Unidentified source state or old physical result')
        station = max(s['full_inf_256'],s['retained_L2_inf_256'])<=2e-5
        check(station==s['combined_256_stationary'] and len(s['source_comparison'])==12,'Signed source gate differs')
        total_stationary += int(station)
        for key,v in s['source_comparison'].items():
            r = rows[name,key]
            for field in ('coarse','fine','absolute','fine_relative'):
                check((None if r[field]=='' else float(r[field]))==v[field], 'CSV numeric field differs')
            a,b = v['coarse'],v['fine']
            ab = None if a is None or b is None else abs(a-b)
            rel = ab/abs(b) if ab is not None and b!=0. else None
            flag = None if rel is None else rel<=.02
            check(ab==v['absolute'] and rel==v['fine_relative'] and flag==v['pass_2pct']
                  and (r['pass_2pct'] or None)==(str(flag) if flag is not None else None),'Fine-denominator test differs')
            if flag is None:
                untested.append(dict(label=name,quantity=key,absolute=ab,coarse=a,fine=b))
            else:
                check(math.isfinite(rel), 'Nonfinite comparison')
                evaluated += 1
                passed += int(flag)
                if key not in largest or rel>largest[key]['relative_to_abs_fine']:
                    largest[key]=dict(label=name,relative_to_abs_fine=rel,absolute=ab,coarse=a,fine=b)
        entries[name] = {k:s[k] for k in ('x_sha256','gradient_256_sha256','state_receipt_sha256',
            'original_G5_accumulator_sha256','odd_G5_accumulator_sha256','full_inf_256','retained_L2_inf_256','combined_256_stationary')}
    check(total_stationary==d['stationary_256_count'], 'Stationarity count differs')
    return dict(producer=item,field_count=item['count'],stationary_256=total_stationary,enumerated=len(rows),
        finite_fine_comparisons=evaluated,passed_finite=passed,undefined_relative_comparisons=untested,
        worst_by_quantity=largest,fields=entries)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--plan',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    plan=json.loads((args.base/args.plan).read_bytes())
    groups={r['size']:receive(args.base,r) for r in plan['groups']}
    result=dict(groups=groups,scope='G5 source-angle 128 versus interleaved 256, original rings, same physical L3/F15/M5 fields',
        stationary_256=sum(v['stationary_256'] for v in groups.values()),
        finite_comparisons=sum(v['finite_fine_comparisons'] for v in groups.values()),
        finite_passes=sum(v['passed_finite'] for v in groups.values()),new_equilibria=0,
        new_deformed_spectra=0,independent_binary_reopen_by_receiver=False,
        change_in_displacement_space_assessed_by_this_reader=False)
    args.out.write_text(json.dumps(result,sort_keys=True,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
