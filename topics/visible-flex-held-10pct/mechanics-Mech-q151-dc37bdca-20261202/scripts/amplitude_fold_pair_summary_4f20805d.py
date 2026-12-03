"""Summarize the signed K25 two-field quadrature receipts; no shell evaluation."""
import argparse
import csv
import hashlib
import json
from pathlib import Path


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def relative(a,b):
    return abs(a-b)/max(abs(a),abs(b),1e-30)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--parameters',type=Path,required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    cfg=json.loads(a.parameters.read_bytes())
    reports={}
    sources={}
    for name,item in cfg['summary_sources'].items():
        path=a.base/item['path']
        if digest(path)!=item['sha256']:
            raise ValueError('Changed input receipt '+item['path'])
        reports[name]=json.loads(path.read_bytes())
        sources[name]=dict(item)
    first=reports['initial']
    for r in reports.values():
        if (not r['complete'] or r['signed_roots']!=first['signed_roots'] or
                r['source_delta_manifest_sha256']!=first['source_delta_manifest_sha256'] or
                r['native_sources']!=first['native_sources'] or r['material_inputs']!=first['material_inputs'] or
                r['quadrature_reader_sha256']!=first['quadrature_reader_sha256'] or r['h_mm']!=first['h_mm']):
            raise ValueError('Different physical pair or quadrature operator')
    radial=reports['radial']['independent'][-1]
    angle=reports['angular']['independent'][-1] if 'angular' in reports else None
    ref=first['independent'][-1]
    if (radial['grid'],ref['grid'])!=([384,512],[192,512]) or (angle and angle['grid']!=[192,256]):
        raise ValueError('Different axis comparison')
    angular_change=({k:relative(angle['direct_difference'][k],ref['direct_difference'][k])
                    for k in ('total_J','membrane_J','bending_J')} if angle else None)
    rows=[]
    sequence=[('native',[64,128],first['native_difference'],first['native'],None)]
    sequence += [('radial',q['grid'],q['direct_difference'],q['values'],q['relative_difference_change']['total_J'])
                 for q in reports['radial']['independent']]
    if angle:
        sequence += [('angular',[192,256],angle['direct_difference'],angle['values'],angular_change['total_J'])]
    for role,grid,delta,values,change in sequence:
        row=dict(comparison=role,nr=grid[0],nt=grid[1],h_mm=first['h_mm'],
                 saddle_total_J=values[0]['total_J'],minimum_total_J=values[1]['total_J'],
                 delta_total_J=delta['total_J'],delta_membrane_J=delta['membrane_J'],delta_bending_J=delta['bending_J'],
                 relative_direct_barrier_change=change,max_projected_gradient=max(v['projected_inf'] for v in values),
                 max_radial_force_over_side_margin=max(abs(v['radial_N'])/first['force_margin_N'] for v in values),
                 saddle_mid_abs=values[0]['mid_abs'],minimum_mid_abs=values[1]['mid_abs'],
                 saddle_surface_abs=values[0]['surface_abs'],minimum_surface_abs=values[1]['surface_abs'])
        rows.append(row)
    absolute_changes=[{key:relative(new[key],old[key]) for key in
                      ('total_J','membrane_J','bending_J','mid_abs','surface_abs')}
                      for new,old in zip(radial['values'],ref['values'])]
    output=dict(schema='q151-K25-pair-quadrature-summary-v1',reader_sha256=digest(Path(__file__)),
                parameters_sha256=digest(a.parameters),sources=sources,rows=rows,
                radial_grid_pair=[[192,512],[384,512]],angular_grid_pair=[[192,256],[192,512]] if angle else None,
                direct_radial_change=radial['relative_difference_change'],direct_angular_change=angular_change,
                radial_field_absolute_measure_changes=absolute_changes,
                direct_barrier_radial_2pct=radial['direct_barrier_2pct_gate'],
                direct_barrier_angular_2pct=angular_change['total_J']<=.02 if angle else None,
                final_force_and_stationarity_gate=radial['both_force_and_stationarity_gates'],
                adjacent_displacement_space_converged=False,critical_thickness_converged=False,
                scope='Quadrature of exactly two saved K25 fields. A positive converged fixed-field difference is not a convergence certificate for the critical thickness or for the displacement trial space.')
    a.out.mkdir(parents=True,exist_ok=True)
    stem='free_shell_fold_K25_lower_pair_quadrature_4f20805d'
    with (a.out/(stem+'.csv')).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    (a.out/(stem+'.json')).write_text(json.dumps(output,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:output[k] for k in ('direct_barrier_radial_2pct','direct_barrier_angular_2pct','final_force_and_stationarity_gate','critical_thickness_converged')}))


if __name__=='__main__':main()
