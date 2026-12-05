"""Read two original 30-degree continuations and compare their measured stationary energies."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_a30_measured_connected_branch_from_original_source_4f20805d as one

source=one.source


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration',required=True);parser.add_argument('--sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True);parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    p=json.loads(one.registered([a.registration,a.sha256]))
    one.registered(p['reader'])
    ref=p['bending_reference']
    by_angle=json.loads(source.original(source.BASE/ref['path'],ref['sha256']))
    bent,= [r for r in by_angle if r['alpha_deg']==30]
    require=source.require
    a.grid_dir.mkdir(exist_ok=True,parents=True);a.out.mkdir(exist_ok=True,parents=True)
    pair=dict(roots={},paired_barrier=None,space_convergence_assessed=False,critical_thickness=None)
    docs={}
    for role in ('saddle','minimum'):
        reg=json.loads(one.registered(p['cases'][role]))
        req=json.loads(one.registered(reg['producer_request']))
        for spec in [reg['producer_entry'],*reg['archive_operators']]:
            one.registered(spec)
        job=json.loads(one.registered(reg['producer_job']))
        require(role==req['role']==reg['role'] and job['name']==reg['case'] and
                job['script']==Path(reg['producer_entry'][0]).name and reg['producer_request'][1] in job['args'],
                'Different original continuation role')
        wall=json.loads(one.registered(req['bracket_receipt']))
        with TemporaryDirectory(dir=a.grid_dir) as folder:
            zipped=Path(folder)/'original.zip'
            source.archive_download(reg,zipped)
            with ZipFile(zipped) as archive:
                result=one.collect(archive,reg,req,wall)
        # The first complete archive is gone before the second is downloaded.
        name='actual_30deg_connected_'+role+'.json'
        dest=a.out/name;source.save(dest,result)
        pair['roots'][role]=dict(member=name,sha256=source.digest(dest.read_bytes()),status=result['source_status'],
            archive_id=reg['archive_id'],archive_sha256=reg['archive_sha256'],field_qualified=result['qualified_root'] is not None)
        docs[role]=result
        source.save(a.out/'two_original_30_degree_branches.json',pair)
    sad,w=(docs[k] for k in ('saddle','minimum'))
    common=('h_mm','degree','common_middle_C_mm','common_middle_x','common_middle_state',
            'original_wall_receipt','physical_dimension','fixed_section_dimension')
    require(all(sad[k]==w[k] for k in common),'The two branches have different physical parents')
    pair['common_parent']={k:sad[k] for k in common}
    sq,wq=sad['qualified_root'],w['qualified_root']
    if sq is not None and wq is not None:
        require(sq['C_mm']<sad['common_middle_C_mm']<wq['C_mm'],'Inconsistent sides of the measured parent')
        denominator=.001*bent['Ub_Nmm']*(sad['h_mm']/ref['wall_mm'])**3
        require(denominator>0,'Invalid angle-specific bending reference')
        by={}
        for tag in ('G3','G5'):
            ss,ww=sq['by_rule'][tag],wq['by_rule'][tag]
            require(ss['fixed_section_positive'] and ww['fixed_section_positive'] and
                    ss['k_N_per_mm']<0<ww['k_N_per_mm'],'Different source curvatures')
            pos,neg=ss['source_observables'],ww['source_observables']
            du=pos['energy_J']-neg['energy_J'];dm=pos['membrane_J']-neg['membrane_J'];db=pos['bending_J']-neg['bending_J']
            by[tag]=dict(saddle_J=pos['energy_J'],minimum_J=neg['energy_J'],delta_U_J=du,delta_membrane_J=dm,
                delta_bending_J=db,saddle_membrane_J=pos['membrane_J'],minimum_membrane_J=neg['membrane_J'],
                saddle_bending_J=pos['bending_J'],minimum_bending_J=neg['bending_J'],delta_U_over_reference=du/denominator,
                d_ratio_d_log_h_at_stationary_fields=-2*dm/denominator,saddle_k_N_per_mm=ss['k_N_per_mm'],
                minimum_k_N_per_mm=ww['k_N_per_mm'],saddle_r_N=ss['relaxed_force_N'],minimum_r_N=ww['relaxed_force_N'],
                saddle_g_inf=ss['section_g_inf'],minimum_g_inf=ww['section_g_inf'],
                local_saddle_energy_scales_J=sq['resolution']['local_energy_correction_scales'][tag],
                local_minimum_energy_scales_J=wq['resolution']['local_energy_correction_scales'][tag])
        pair['paired_barrier']=dict(saddle_C_mm=sq['C_mm'],minimum_C_mm=wq['C_mm'],
            saddle_C_resolution_mm=sq['resolution']['linearized_distance_mm'],
            minimum_C_resolution_mm=wq['resolution']['linearized_distance_mm'],
            reference=ref,bending_reference_J=denominator,by_rule=by)
    source.save(a.out/'two_original_30_degree_branches.json',pair)
    print(json.dumps(pair,separators=(',',':'),allow_nan=False),flush=True)


if __name__=='__main__':
    main()
