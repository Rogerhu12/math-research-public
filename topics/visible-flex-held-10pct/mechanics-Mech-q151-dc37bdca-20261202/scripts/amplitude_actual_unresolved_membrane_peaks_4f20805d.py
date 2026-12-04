"""Measure only previously unresolved midsurface peaks on the fixed, signed material fields."""
import argparse
import json
from pathlib import Path
import tempfile
import time

import amplitude_selected_path_midplane_fields_4f20805d as fixed
import fold_selected_wall_midplane_fields_4f20805d as wall
from amplitude_measured_fixed_path_membrane_peaks_512_4f20805d import signed
from amplitude_shared_odd_angle_membrane_sweep_4f20805d import scan, radial, require


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+key,required=True,type=Path)
    p.add_argument('--base',default=Path(__file__).resolve().parents[1],type=Path)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--minutes',type=float,default=265.)
    p.add_argument('--resume')
    a=p.parse_args()
    p=signed(a.base,a.plan,a.plan_sha)
    require(a.minutes>0 and all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),
            'Changed peak operators or invalid budget')
    a.entry_sha=radial.sha(Path(__file__))
    a.deadline=time.monotonic()+a.minutes*60
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    stages={}
    if a.resume:
        run,attempt,case,_,_=a.resume.split('/')
        manifest=json.loads((a.base/f'results/runs/{run}/extension-{attempt}-{case}/run.json').read_bytes())
        require(manifest['script_sha256']==a.entry_sha,'Wrong resume producer')
    else:
        manifest=None
    failures=[]
    for group in p['groups']:
        label=group['label']
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as t:
            tmp=Path(t)
            stage_file=label+'/membrane_peak.json'
            receipt_file=label+'/accepted_summary.json'
            try:
                if manifest and receipt_file in manifest['outputs']:
                    src,_=fixed.previous.fetch(a,a.resume,[stage_file,receipt_file],tmp)
                    receipt=signed(src,receipt_file,manifest['outputs'][receipt_file]['sha256'])
                    require(receipt['request_sha256']==a.plan_sha and receipt['label']==label and
                            radial.sha(src/stage_file)==receipt['result_sha256']==manifest['outputs'][stage_file]['sha256'],
                            'Different completed peak bank')
                    (a.out/label).mkdir(exist_ok=True)
                    for name in (stage_file,receipt_file):
                        (a.out/name).write_bytes((src/name).read_bytes())
                    stages[label]=dict(status='restored_complete',**receipt)
                    continue
                load={'path':fixed.fields,'wall':wall.fields}[group['family']]
                model,rule,data,source_contract=load(a,group,tmp)
                scan(a,label,model,rule,data,source_contract,tmp)
                d=json.loads((a.out/stage_file).read_bytes())
                require(d['complete'] and set(d['points'])==set(group['measured_failing_fields']),
                        'Incomplete active field peak bank')
                receipt=dict(request_sha256=a.plan_sha,label=label,result_sha256=radial.sha(a.out/stage_file),
                             field_count=len(d['points']),passed_sampling_2pct=sum(
                                 v['G5_plus_exact_traces']['passes_2pct'] for v in d['points'].values()))
                radial.save(a.out/receipt_file,receipt)
                stages[label]=dict(status='complete',**receipt)
            except TimeoutError as exc:
                stages[label]=dict(status='time_budget',reason=str(exc))
            except Exception as exc:
                failures.append(label)
                stages[label]=dict(status='failed',kind=type(exc).__name__,reason=str(exc))
            finally:
                radial.save(a.out/'peak_stages.json',dict(stages=stages,request_sha256=a.plan_sha,new_equilibria=0))
    if failures:
        raise RuntimeError('Unsuccessful peak evaluations '+', '.join(failures))


if __name__=='__main__':
    main()
