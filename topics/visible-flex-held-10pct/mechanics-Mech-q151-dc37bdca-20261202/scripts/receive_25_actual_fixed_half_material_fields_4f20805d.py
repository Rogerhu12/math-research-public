"""Recompute the fixed-amplitude material-work decisions from the two signed original result tables."""
import argparse
import hashlib
import json
from pathlib import Path


def read(path, expected):
    raw=path.read_bytes()
    if len(raw)!=expected['bytes'] or hashlib.sha256(raw).hexdigest()!=expected['sha256']:
        raise ValueError('Different registered input '+str(path))
    return json.loads(raw)


def receive(root,spec):
    points=[];sources={}
    for geometry,src in spec.items():
        folder=root/src['directory']
        m=read(folder/'run.json',src['manifest'])
        if (m['source_sha'],m['solver_step'],str(m['run_id']),m['case'])!=(src['source_commit'],'success','47408445327',src['case']):
            raise ValueError('Different numerical producer')
        identity=read(folder/'output/screen_source.json',m['outputs']['screen_source.json'])
        report=read(folder/'output/screen_results.json',m['outputs']['screen_results.json'])
        heights=[.1,.2,.4,.8] if geometry=='H150' else [.6]
        if report['contract']!=identity['contract'] or report['size']!=geometry or report['original_gate']!=2e-5:
            raise ValueError('Different screen contract or gate')
        for order,blocks in [('G3',328),('G5',556)]:
            receipt=report[order+'_blocks']
            if (receipt['rule']['nt']!=128 or receipt['same_field_source_blocks']!=blocks or
                receipt['archive_sha256']!=m['outputs']['prefix/'+order+'.npz']['sha256'] or receipt['physical_six_jet_maximum']>=1e-7):
                raise ValueError('Incomplete physical gradient or material identification')
        for h in heights:
            for angle in [0,30,45,60,90]:
                name=f'{geometry}_h{round(100*h):03d}-a{angle}-i12'
                origin=identity['fields'][name];r=report['points'][name]
                if (origin['h_mm']!=h or origin['row']['degree']!=angle or origin['point']!=r['point_sha256'] or
                    origin['x']!=r['field_sha256'] or report['normalization'][str(h)]['complete_allowed']!=3001):
                    raise ValueError('Different half-amplitude case or physical field')
                lo=r['G3'];hi=r['G5']
                pairs=list(zip(lo['new_24_fixed_virtual_work'],hi['new_24_fixed_virtual_work'],strict=True))
                index=[j for j,(a,b) in enumerate(pairs) if a*b>0 and min(abs(a),abs(b))-abs(a-b)>report['original_gate']]
                if len(pairs)!=24 or index!=r['same_direction_two_rule_excess_indices'] or bool(index)!=r['rejects_legacy_equilibrium_in_joint_section']:
                    raise ValueError('Registered same-direction work does not reproduce')
                points.append(dict(geometry=geometry,h_mm=h,angle_deg=angle,target_C_mm=origin['row']['target_mm'],
                    original_point_sha256=origin['point'],actual_field_sha256=origin['x'],original_point_producer=origin['producer'],
                    old_G3_G5_fixed_inf=[lo['legacy_projected_inf'],hi['legacy_projected_inf']],
                    added_G3_G5_fixed_inf=[lo['added_projected_inf'],hi['added_projected_inf']],
                    inf_source_difference=r['source_rule_difference_inf'],same_sign_exceedance_count=len(index),
                    original_fixed_section_passed=lo['legacy_stationary'] and hi['legacy_stationary'],
                    excludes_stationarity_with_added_material_directions=bool(index)))
        sources[geometry]=dict(**src,result_records={n:m['outputs'][n] for n in ('screen_source.json','screen_results.json')},
          G3_G5_blocks=[328,556],retained_fixed_directions=2977,added_fixed_directions=24,
          physical_reference_actions=report['reference_actions'])
    return dict(source=sources,fields=points,total_fields=len(points),
                two_source_rejections=sum(p['excludes_stationarity_with_added_material_directions'] for p in points),
                scope='Same real field, fixed C and S, in the 24 measured additional material directions. Corrected energies, strains, positive-amplitude histories and stability require separate measurements.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ['root','registration','out']:parser.add_argument('--'+key,type=Path,required=True)
    a=parser.parse_args()
    a.out.write_text(json.dumps(receive(a.root,json.loads(a.registration.read_bytes())),indent=2,allow_nan=False)+'\n')
