"""Read the archived 60-degree continuation on its original affine section."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_a60_measured_minimum_from_original_affine_sections_4f20805d as original

source, require = original.history, original.require


def read(archive, p, wall, well):
    identity = json.loads(archive.read('identity.json'))
    require(identity['request_sha256']==p['producer_request'][1], 'Different saddle request')
    output = dict(archive_id=p['archive_id'],archive_bytes=p['archive_bytes'],archive_sha256=p['archive_sha256'],
        source_commit=p['source_commit'],run_id=p['run_id'],job_id=p['job_id'],h_mm=p['h_mm'],degree=60,
        endpoint=None,paired_barrier=None,critical_thickness_mm=None,adjacent_displacement_space_assessed=False)
    if 'connected_root.json' not in archive.namelist():
        return dict(output,status='no_connected_root_document',source_cursors=original.cursors(archive))
    raw = archive.read('connected_root.json')
    root = json.loads(raw)
    middle, flank = (wall['sections'][key] for key in ('same_amplitude','adaptive_flank'))
    m,f = (row['field_and_force']['G5'] for row in (middle,flank))
    require(root['role']=='saddle' and root['contract']==identity['contract'] and
            p['h_mm']==wall['h_mm']==well['h_mm']==root['actual_wall_mm'] and
            wall['angle_deg']==well['degree']==60 and
            root['physical_coefficients']==well['physical_coordinates']==3745 and
            root['allowed_fixed_section']==well['fixed_C_S_dimension']==3736 and
            root['preserved_chord_coordinate']==well['preserved_chord_coordinate']==wall['coordinates']['preserved_chord_coordinate'] and
            root['original_middle']==m['state_sha256']==well['common_middle_state']==flank['parent'] and
            m['x_sha256']==well['common_middle_x'] and middle['force_sign']==flank['force_sign']==-1 and
            flank['C_mm'] < middle['C_mm'] < well['C_mm'] and
            root['original_parent_tangents']['adaptive_flank']['state_sha256']==f['state_sha256'],
            'Different affine section, original middle, connected lower flank or well')
    output.update(status=root['status'],source_root_bytes=len(raw),source_root_sha256=source.digest(raw),
        common_middle_state=m['state_sha256'],common_middle_x=m['x_sha256'],initial_negative_flank=f['state_sha256'],
        original_affine_chord=well['preserved_chord_coordinate'],physical_dimension=3745,fixed_section_dimension=3736,
        original_source_contract=identity['contract'],measured_force_bracket_mm=root['positive_negative_C_mm'],
        independent_extra_chord_resolved=False,steps=[])
    states={f['state_sha256']:(f['x_sha256'],flank['C_mm'])}
    for i,step in enumerate(root['steps'],1):
        item=dict(index=i,status=step['status'],accepted=bool(step.get('continuation_accepted')))
        if 'measurement' in step:
            ob,link = step['measurement'],step['local_continuation']
            parent,second = link['literal_G3_parent'],link['literal_G5_parent']
            target = ob['C_mm']
            first,last = (ob['by_rule'][k] for k in ('G3','G5'))
            require(link['parent_checkpoint']==parent['state_sha256'] and
                    states[parent['state_sha256']]==(link['parent_x'],link['parent_C_mm'])==(parent['x_sha256'],parent['C_mm']) and
                    (second['state_sha256'],second['x_sha256'],second['C_mm'])==(first['state_sha256'],first['x_sha256'],target),
                    'Changed source-to-source or neighboring-section predecessor')
            stages = {}
            for order,row,prior in ((3,first,parent),(5,last,second)):
                stages['G'+str(order)]=original.verify_state(archive,row,order,prior,target,p,
                    well['preserved_chord_coordinate'],identity['contract'])
            item.update(C_mm=target,parent=parent['state_sha256'],sources=stages,reaction_N=ob['measured_force_interval_N'],
                correction_to_predictor=link['correction_to_predictor_ratio'],oriented_increment=link['oriented_actual_increment'])
            if item['accepted']:
                require(item['oriented_increment']>0 and item['correction_to_predictor']<=1.,'Different continuation')
                states[last['state_sha256']]=(last['x_sha256'],target)
        output['steps'].append(item)
    qr=root['qualified_root']
    if qr is None:
        output['source_cursors']=original.cursors(archive)
        return output
    ob=qr['measurement']
    last=ob['by_rule']['G5']
    require(root['status']=='solved_on_measured_finite_material_branch' and qr['candidate_class']=='saddle' and
            qr['fixed_section_positive'] and qr['radial_inertia_sign']==-1 and ob['measured_slope_interval_N_per_mm'][1]<0 and
            qr['actual_G5_checkpoint']==last['state_sha256'] and
            states[last['state_sha256']]==(last['x_sha256'],ob['C_mm']) and ob['C_mm']<middle['C_mm'] and
            all(row['fixed_section_positive'] and row['k_N_per_mm']<0 for row in ob['by_rule'].values()) and
            all(row['k_N_per_mm']>0 and row['lambda_min_fixed_C_S']>0 for row in well['by_rule'].values()),
            'The measured endpoints have different parents or unresolved radial inertia')
    output['endpoint']=dict(C_mm=ob['C_mm'],state=last['state_sha256'],by_rule=ob['by_rule'],
        force_interval_N=ob['measured_force_interval_N'],slope_interval_N_per_mm=ob['measured_slope_interval_N_per_mm'],
        resolution=qr['resolution'])
    reference = json.loads(original.registered(p['family_bending_reference']))
    (theta,)=[row for row in reference if row['alpha_deg']==60]
    peak=max(reference,key=lambda row:row['Ub_Nmm'])
    scale=.001*(p['h_mm']/p['reference_h_mm'])**3
    denominators=dict(alpha60=scale*theta['Ub_Nmm'],whole_family=scale*peak['Ub_Nmm'])
    curves={}
    for tag in ('G3','G5'):
        vr,wr=ob['by_rule'][tag],well['by_rule'][tag]
        v=vr['source_observables']
        du=v['energy_J']-wr['U_J'];dm=v['membrane_J']-wr['Um_J'];db=v['bending_J']-wr['Ub_J']
        curves[tag]=dict(saddle_J=v['energy_J'],well_J=wr['U_J'],delta_U_J=du,
            saddle_membrane_J=v['membrane_J'],well_membrane_J=wr['Um_J'],delta_membrane_J=dm,
            saddle_bending_J=v['bending_J'],well_bending_J=wr['Ub_J'],delta_bending_J=db,
            saddle_k_N_per_mm=vr['k_N_per_mm'],well_k_N_per_mm=wr['k_N_per_mm'],
            saddle_resolution_J=qr['resolution']['local_energy_correction_scales'][tag],
            well_resolution_J=well['local_energy_correction_scales_J'][tag],
            ratios={key:dict(R=du/value,dR_dlogh=-2*dm/value) for key,value in denominators.items()})
    output['paired_barrier']=dict(by_rule=curves,denominators_J=denominators,peak_angle_deg=peak['alpha_deg'],
        saddle_C_mm=ob['C_mm'],well_C_mm=well['C_mm'],scope='Connected 60-degree affine M9+24 section at its measured positive wall.')
    return output


def main():
    parser=argparse.ArgumentParser()
    for name in ('grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    a=parser.parse_args()
    p=json.loads(original.registered([a.registration,a.sha256]))
    req=json.loads(original.registered(p['producer_request']))
    require(req['role']=='saddle' and req['receipt']==p['original_wall_receipt'] and
            req['registration']==p['original_wall_registration'] and req['parent_plan']==p['original_wall_plan'] and
            p['degree']==60 and p['reference_h_mm']==.6,'Changed original source registration')
    for spec in (p['producer_entry'],p['archive_reader'],p['original_wall_registration'],p['original_wall_plan'],p['minimum_reader']):
        original.registered(spec)
    well=json.loads(original.registered(p['measured_well']))
    wall=json.loads(original.registered(p['original_wall_receipt']))
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    a.out.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        zipped=Path(folder)/'actual.zip'
        source.archive_download(p,zipped)
        with ZipFile(zipped) as archive:
            require(len(archive.namelist())==len(set(archive.namelist())),'Duplicate archive members')
            summary=read(archive,p,wall,well)
    source.save(a.out/'actual_60_degree_saddle_and_affine_pair.json',summary)
    print(json.dumps({k:summary.get(k) for k in ('status','archive_sha256','source_root_sha256','endpoint','paired_barrier')},
                     separators=(',',':'),allow_nan=False),flush=True)


if __name__=='__main__':
    main()
