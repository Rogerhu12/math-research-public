"""Joint-angle torque and work checks across the three local held-mean L2 refinements."""
import argparse
import gzip
import hashlib
import json
import math
from pathlib import Path
from zipfile import ZipFile


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def describe(rows, fixed):
    if sorted(rows['increasing']) != sorted(rows['decreasing']):
        raise ValueError('The two continuation branches must share angle nodes')
    angles=sorted(rows['increasing'])
    profiles={}
    for direction in ('increasing','decreasing'):
        sequence=angles if direction=='increasing' else list(reversed(angles))
        steps=[]
        for a,b in zip(sequence,sequence[1:]):
            l,r=rows[direction][a],rows[direction][b]
            work=math.radians(b-a)*(l['drive_torque_Nm']+r['drive_torque_Nm'])/2
            difference=r['total_potential_J']-l['total_potential_J']
            steps.append(dict(from_deg=a,to_deg=b,work_J=work,delta_potential_J=difference,
                              work_minus_delta_potential_J=work-difference))
        profiles[direction]=dict(steps=steps,work_J=math.fsum(s['work_J'] for s in steps),
            delta_potential_J=math.fsum(s['delta_potential_J'] for s in steps))
    paired=[]
    for i,a in enumerate(angles):
        l,r=rows['increasing'][a],rows['decreasing'][a]
        width=(angles[min(i+1,len(angles)-1)]-angles[max(i-1,0)])/2
        dm=l['drive_torque_Nm']-r['drive_torque_Nm']
        paired.append(dict(theta_deg=a,increasing_torque_Nm=l['drive_torque_Nm'],
            decreasing_torque_Nm=r['drive_torque_Nm'],increasing_minus_decreasing_torque_Nm=dm,
            weighted_local_work_J=math.radians(width)*dm,increasing_minus_decreasing_U_J=l['total_potential_J']-r['total_potential_J'],
            independently_resolved_field_pair=all(fixed[d][a] for d in rows),
            stationary_pair=l['stationary'] and r['stationary'],
            spectral_states=[l['stability_status'],r['stability_status']]))
    sweep_work=math.fsum(x['work_J'] for x in profiles.values())
    paired_work=math.fsum(x['weighted_local_work_J'] for x in paired)
    if abs(sweep_work-paired_work)>2e-13:
        raise ValueError('Paired-angle work and signed branch integration disagree')
    return dict(sweeps=profiles,paired=paired,signed_sweep_sum_J=sweep_work,
        paired_node_sum_J=paired_work,endpoint_delta_potential_sum_J=math.fsum(x['delta_potential_J'] for x in profiles.values()),
        largest_absolute_torque_gap=max(paired,key=lambda x:abs(x['increasing_minus_decreasing_torque_Nm'])))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--archive',type=Path,required=True)
    p.add_argument('--refinement-output',type=Path)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    archive_hash=digest(a.archive.read_bytes())
    if archive_hash!='31d53cd70618008583093104232e7a1dfda8a37c1d1818feb5e9b1df20a803e7':
        raise ValueError('Unexpected archived L2 source')
    with ZipFile(a.archive) as zip_f:
        cases=json.loads(zip_f.read('cycle.json'))
        fine=json.loads(gzip.decompress(zip_f.read('readback.json.gz')))
    gate={v['index']:v['passes_discrete_2pct'] for v in fine['records'] if v['group']=='loaded'}
    rows={}; flags={}
    for direction,indices in (('increasing',(5,6,7)),('decreasing',(137,138,139))):
        rows[direction]={round(cases['states'][i]['theta_deg'],9):cases['states'][i] for i in indices}
        flags[direction]={round(cases['states'][i]['theta_deg'],9):gate[i] for i in indices}
    result=dict(source_run=46979218720,archive_sha256=archive_hash,script_sha256=digest(Path(__file__).read_bytes()),
                coarse_indices={'increasing':[5,6,7],'decreasing':[137,138,139]},by_step={'5':describe(rows,flags)})
    if a.refinement_output is not None:
        report=json.loads((a.refinement_output/'angle_path_run.json').read_text())
        if report['stage']!='complete' or report['states_sha256']!=fine['state_archive_sha256']:
            raise ValueError('Expected the completed authentic fine-step report')
        result['refinement_driver_sha256']=report['script_sha256']
        result['new_run']=report.get('run_id')
        for step in (2.5,1.25):
            branch_rows={};branch_flags={}
            for direction,idx in (('increasing',5),('decreasing',137)):
                target=a.refinement_output/f'{direction}-{step:g}'
                src=json.loads((target/'cycle.json').read_text())
                with gzip.open(target/'readback.json.gz','rt') as f: rb=json.load(f)
                if rb['state_archive_sha256']!=digest((target/'states.npz').read_bytes()):
                    raise ValueError('Independent readback checksum differs')
                hits={r['index']:r for r in rb['records']}
                branch_rows[direction]={}; branch_flags[direction]={}
                for i,row in enumerate(src['states']):
                    if i and hits[i]['coefficient_raw_sha256']!=row['x_sha256']:
                        raise ValueError('An independent field coefficient does not match')
                    theta=round(row['theta_deg'],9)
                    branch_rows[direction][theta]=row
                    branch_flags[direction][theta]=gate[idx] if i==0 else hits[i]['passes_discrete_2pct']
            result['by_step'][f'{step:g}']=describe(branch_rows,branch_flags)
    result['physical_equilibria_computed_here']=0
    a.out.write_text(json.dumps(result,allow_nan=False,indent=2)+'\n')


if __name__=='__main__':
    main()
