"""Reproduce the M13 and D60 material-angle checks and the 0.010-mm K81 barrier receipt."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path


def require(ok, why):
    if not ok:
        raise ValueError(why)


def digest(buf):
    return hashlib.sha256(buf).hexdigest()


def relative(lo, hi):
    return abs(hi-lo)/abs(hi) if hi else None


def close(a,b):
    return math.isclose(a,b,rel_tol=5e-13,abs_tol=1e-28)


def read(base,spec):
    run,attempt,case,_,_=spec['producer'].split('/')
    folder=base/'results/runs'/run/f'extension-{attempt}-{case}'
    raw=(folder/'run.json').read_bytes()
    mf=json.loads(raw)
    require(digest(raw)==spec['manifest_sha256'] and str(mf['run_id'])==run and str(mf['attempt'])==attempt and
            mf['source_sha']==spec['source_commit'] and mf['case']==case and mf['script_sha256']==spec['script_sha256'] and
            mf['solver_step']=='success','Unmatched signed numerical producer')
    data={}
    for member,sha in spec['members'].items():
        b=(folder/'output'/member).read_bytes()
        require(digest(b)==sha==mf['outputs'][member]['sha256'],'Changed output '+member)
        data[member]=json.loads(b) if member.endswith('.json') else list(csv.DictReader(io.StringIO(b.decode('utf-8'))))
    return mf,data


def m13(mf,docs):
    d=docs['angular_result.json']
    arrays=mf['outputs']['same_field.npz']
    for name,entry in {**d['response_comparisons'],**d['control_comparisons']}.items():
        gap=relative(entry['original_128'],entry['combined_256'])
        require(close(gap,entry['relative_to_abs_256']) and (gap<=.02)==entry['adjacent_2pct'],'M13 comparison '+name)
    require(d['complete'] and d['full_and_retained_both_rules_passed'] and arrays['sha256']==d['stored_gradients_sha256'] and
            arrays['npy_raw_payload_sha256']['x.npy']==d['x_sha256'],'M13 actual field changed')
    for key in ('G5_same_x_128','G5_same_x_256'):
        v=d[key]
        require(v['projected_inf']<=2e-5 and v['stationarity_pass'] and v['constraint_pose_pass'],'M13 source equilibrium')
    return dict(x_sha256=d['x_sha256'],source_contract=d['contract'],actual_gradient_file=arrays,full128=d['G5_same_x_128'],
            full256=d['G5_same_x_256'],retained_M11=d['M11_restriction_at_same_M13_x'],observables=d['response_comparisons'],
            controls=d['control_comparisons'],all_material_observables_2pct=all(o['adjacent_2pct'] for o in d['response_comparisons'].values()),
            new_equilibria=0,new_deformed_spectra=0)


def diameter(mf,docs):
    d=docs['angular_path_summary.json']
    rows=docs['angular_path_fields.csv']
    require(len(rows)==d['points']==60 and {(int(r['alpha_deg']),int(r['index'])) for r in rows}==
            {(a,i) for a in (0,30,45) for i in range(4,24)} and
            len(set(r['x_sha256'] for r in rows))==60,'Wrong D path field inventory')
    require(d['fields_csv_sha256']==mf['outputs']['angular_path_fields.csv']['sha256'],'Wrong signed field CSV')
    source_pass=sum(r['combined_stationary'].lower()=='true' for r in rows)
    require(source_pass==d['passing_combined_stationarity'] and all(float(r['h_mm'])==.6 for r in rows),'D source stationarity')
    compared={}
    for key,info in d['numerical_comparisons'].items():
        bad=[];ratios=[]
        for r in rows:
            lo=float(r[key+'_128']);hi=float(r[key+'_256']);gap=relative(lo,hi)
            if gap is not None:
                require(close(gap,float(r[key+'_relative_to_256'])),'D relative column '+key)
                ratios.append(gap)
            if gap is None or gap>.02:
                bad.append(dict(alpha_deg=int(r['alpha_deg']),index=int(r['index']),x_sha256=r['x_sha256'],
                                original_128=lo,combined_256=hi,absolute_difference=abs(lo-hi),relative_to_abs_256=gap))
        require(len(ratios)==info['fine_nonzero'] and len(rows)-len(bad)==info['passed_2pct'] and
                close(max(ratios),info['maximum_relative_to_abs_256']),'D aggregate '+key)
        compared[key]=dict(passing_2pct=info['passed_2pct'],maximum_relative_to_abs_256=max(ratios),exceptions=bad)
    return dict(source_contract=d['contract'],registered_cases=[0,30,45],indices=[4,23],points=len(rows),
                combined_stationary=source_pass,metrics=compared,fields_csv_sha256=d['fields_csv_sha256'],
                new_equilibria=0,radial_displacement_space_tested=False)


def wall(mf,data):
    d=data['wall_results.json']; compare=d['same_wall_K65_K81_comparison'];b=d['common_wall_barrier']
    require(d['actual_h_mm']==.010 and d['target_K']==81 and d['M']==5 and d['native_grid']==[64,128,25,5] and
            b['real_pair_both_rules'] and b['barrier_source_2pct'],'Different absolute-wall barrier')
    rows={}
    for stage in ('G3','G5'):
        new={};old=compare[stage]
        for role in ('minimum','saddle'):
            item=d['points'][role][stage];o=item['observation'];state=mf['outputs'][item['state']]
            require(item['x_sha256']==old[role]['actual_K81_x_sha256']==state['npy_raw_payload_sha256']['x.npy'] and
                    item['npz_sha256']==state['sha256'] and item['status']=='solved' and o['radial_type']==role and
                    o['fixed_section_minimum_resolved'] and o['negative']==o['near_zero']==0 and o['all_fixed_coefficients']==2680,
                    'Incorrect branch/tangent at '+stage+'/'+role)
            for key,pair in old[role]['observations'].items():
                cur=item['C_mm'] if key=='C_mm' else max(o['exterior_abs'],o['interior_abs']) if key=='maximum_both_faces' else o[key]
                require(close(cur,pair['K81']) and close(relative(pair['K65'],cur),pair['relative_to_abs_K81']) and
                       (pair['relative_to_abs_K81']<=.02)==pair['adjacent_2pct'],'Invalid same-h '+key)
            new[role]=dict(x_sha256=item['x_sha256'],field_sha256=state['sha256'],C_mm=item['C_mm'],observation=o,
                           same_wall_K65_K81=old[role]['observations'])
        a0=new['saddle']['observation']['energy_J']-new['minimum']['observation']['energy_J']
        require(close(a0,b[stage]['saddle_minus_well_J']) and close(a0,old['saddle_minus_well_J']['K81']) and
                close(a0/b['prescribed_bending_J'],b[stage]['ratio_to_prescribed']) and
                close(relative(old['saddle_minus_well_J']['K65'],a0),old['saddle_minus_well_J']['relative_to_abs_K81']),
                'Pair energy difference or common-wall denominator mismatch')
        rows[stage]=dict(roots=new,barrier=b[stage],barrier_space=old['saddle_minus_well_J'])
    ref=data['K81_natural_reference.json']
    return dict(original_ring_grid=d['native_grid'],angle_deg=90,h_mm=.010,M=5,K=81,reference_native_sha256=ref['matrix_sha256'],
                reference_curvature_field_used_for_stability=False,prescribed_bending_J=b['prescribed_bending_J'],
                G3_G5_barrier_relative_to_fine=b['barrier_G3_G5_relative_to_abs_G5'],real_pair=rows,
                no_new_critical_center=True,thin_limit_established=False,material_angle_128_to256_on_K81_tested=False)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--plan',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args()
    plan=json.loads(a.plan.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    for case,fn in (('M13',m13),('D60',diameter),('K81',wall)):
        spec=plan[case];mf,source=read(a.base,spec)
        out=dict(source=spec,observation=fn(mf,source))
        (a.out/spec['filename']).write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
