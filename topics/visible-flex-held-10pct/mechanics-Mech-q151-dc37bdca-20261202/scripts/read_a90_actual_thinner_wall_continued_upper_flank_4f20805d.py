"""Read the continued upper flank of the negative 90-degree fixed-wall reaction minimum."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_a90_actual_positive_neighbor_wall_archive_4f20805d as read

require=read.require


def collect(z,plan,physical,prior):
    names=z.namelist()
    require(len(names)==len(set(names)),'Duplicate producer member')
    inventory={}
    def document(name):
        data=z.read(name)
        inventory[name]=dict(bytes=len(data),sha256=read.digest(data))
        return json.loads(data)
    identity=document('identity.json')
    raw=document('measured_wall_side.json')
    old=raw['source']
    live=document('upper_wing_live_source.json')
    replay=document('original_negative_minimum_and_upper_wing_resume.json')
    h=prior['controls']['h_mm']
    middle=prior['local_sections'][-1]
    start=middle['by_rule']['G5']
    lower=prior['flanks']['lower_C']
    expected=prior['latest_physical_states']['points/section-021/G5/states/blocks/full_section/index.json']
    require(prior['controls']['ratio']==raw['relative_wall']==.99 and physical['target_h_mm']==raw['target_h_mm']==h
            and raw['local_fold_h_mm']==prior['original_center']['h_mm'] and raw['parent']==prior['original_center']['state_sha256']
            and raw['minimum']==prior['measured_minimum'] and raw['minimum']['measured_reaction_sign']==-1 and
            (raw['side'],raw['finite_space_registration'])==('thinner',prior['original_reference_sha256']) and
            raw['contract']==old['study']==live['study']==identity['contract'] and
            identity['request_sha256']==plan['original_request'][1] and
            replay['archive_sha256']==prior['producer']['archive_sha256'] and replay['absent_G5_at_original_cursor']==463,
            'Different negative minimum, original checkpoint or positive wall')
    require(set(old)==set(live) and all(v==live[k] for k,v in old.items() if k not in ('fixed_section','radial_lift')) and
            old['physical_h_mm']==h and old['angle_deg']==90 and old['K']==65 and old['M']==9 and
            [old['fixed_section'],old['radial_lift']]==prior['original_D_and_L_sha256'],'Changed physical source or control')
    frame=replay['frame']
    require(frame['reference_sha256']==prior['original_reference_sha256'] and frame['common_row_projector_error']<=1e-9
            and frame['upper_state']['common_row_projector_error']<=1e-9 and
            frame['upper_state']['reference_sha256']==frame['reference_sha256'],'Changed eight-row physical chart')
    audit=frame['partial_source']
    require(audit['original_contract']==expected['contract_sha256'] and audit['retained_cartesian_blocks']==expected['completed']==93
            and expected['total']==556 and audit['original_D_L']==[old['fixed_section'],old['radial_lift']] and
            audit['current_D_L']==[live['fixed_section'],live['radial_lift']] and
            audit['recomputed_validation_probe_blocks']==(0 if audit['current_D_L'][0]==audit['original_D_L'][0] else 93),
            'Different original Cartesian prefix or validation directions')
    keys=('h_mm','C_mm','measured_force_interval_N','measured_slope_interval_N_per_mm')
    require(raw['positive_flanks']['lower_C']=={k:lower[k] for k in keys} and lower['measured_reaction_sign']==1
            and lower['measured_slope_sign']==-1 and
            raw['local_minimum_steps'][-1]['by_rule']['G5']['state_sha256']==start['state_sha256'],
            'Different previously accepted lower flank or negative center')
    lower_history=[s['measurement'] for s in raw['flank_steps']['lower_C'] if s.get('continuation_accepted')]
    require(lower_history and all(lower_history[-1]['by_rule'][k]['state_sha256']==lower['by_rule'][k]['state_sha256']
                                  for k in ('G3','G5')),'Lower flank was replaced')
    setup=dict(contract=identity['contract'],h_mm=h,degree=90,old_native_columns=3720,added_columns=24,
               fixed_section_dimension=3736,source=old['source'])
    compare=read.observation_reader(plan)
    result=dict(controls=prior['controls'],original_center=prior['original_center'],negative_minimum=prior['measured_minimum'],
                lower_positive_flank=lower,upper_positive_flank=None,actual_upper_steps=[],upper_block_cursors={},
                source_archive={k:plan[k] for k in ('run_id','job_id','archive_id','archive_bytes','archive_sha256','source_commit')},
                earlier_archive=prior['producer'],earlier_accepted_readback=plan['earlier'],source_documents=inventory,
                frame_replay=frame['common_row_projector_error'],physical_93_block_recovery=audit,
                original_status=raw.get('status'),source_contract=raw['contract'],displacement_space_qualified=False)
    parent=(start['state_sha256'],start['x_sha256'],middle['C_mm'],h)
    for step in raw['flank_steps']['upper_C']:
        if not step.get('continuation_accepted'):continue
        measurement=step['measurement']
        require(measurement['h_mm']==h and measurement['C_mm']>parent[2],'Upper flank control moved to a different side')
        states={}
        bundle={}
        parents={}
        previous=parent
        for order,nblocks in ((3,328),(5,556)):
            tag='G'+str(order)
            row=measurement['by_rule'][tag]
            meta=read.archived.read_state(z,row,order,measurement['C_mm'],setup)
            D,L=meta['fixed_section_D_sha256'],meta['one_mm_radial_lift_sha256']
            frame_source=[x for x in (old,live) if x['fixed_section']==D and x['radial_lift']==L]
            require(frame_source,'Unregistered fixed section or radial lift for upper field')
            expected_contract=meta['source_block_coverage']['full_section']['contract_sha256']
            def block_signature(source):
                contract=dict(source=source,material=meta['axes'],h_mm=h,x_sha256=row['x_sha256'],
                              directions=[D,L],phase='full_section',blocks=nblocks)
                return read.digest(json.dumps(contract,sort_keys=True).encode())
            require(any(block_signature(src)==expected_contract for src in frame_source),'Different source block ordering or operator')
            states[order],parent,parents[tag],bundle[tag]=read.state(z,row,order,measurement,dict(setup,D=D,L=L),parent)
            bundle[tag]['D_L_sha256']=[D,L]
        measured=compare(states)
        link=step['local_continuation']
        require(all(measurement[k]==v for k,v in measured.items()) and
                (link['parent_checkpoint'],link['parent_x'],link['parent_C_mm'])==previous[:3] and
                all(link['literal_'+k+'_parent']==parents[k] for k in ('G3','G5')) and
                link['oriented_actual_increment']>0 and link['correction_to_predictor_ratio']<=1.,'Disconnected upper flank')
        result['actual_upper_steps'].append(dict(C_mm=measured['C_mm'],parent=previous[0],states=bundle,
            force_interval_N=measured['measured_force_interval_N'],stiffness_interval_N_per_mm=measured['measured_slope_interval_N_per_mm'],
            oriented_increment=link['oriented_actual_increment'],correction_ratio=link['correction_to_predictor_ratio']))
        if measured['measured_reaction_sign']==measured['measured_slope_sign']==1:
            require({k:measured[k] for k in keys}==raw['positive_flanks']['upper_C'],'Upper flank summary differs')
            result['upper_positive_flank']=measured
    for name in names:
        if name.startswith('points/section-') and name.endswith(('/progress.json','/states/blocks/full_section/index.json')):
            data=z.read(name);doc=json.loads(data)
            result['upper_block_cursors'][name]=dict(bytes=len(data),sha256=read.digest(data),
                **{k:doc[k] for k in ('status','order','C_mm','h_mm','x_sha256','checkpoint_sha256','completed','total','contract_sha256') if k in doc})
    if 'incomplete.json' in names:result['incomplete']=document('incomplete.json')
    require(('upper_C' in raw.get('positive_flanks',{}))==(result['upper_positive_flank'] is not None),
            'Upper flank summary lacks a measured connected section')
    result['both_wings_positive_on_this_finite_wall']=result['upper_positive_flank'] is not None
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('grid-dir','out'):parser.add_argument('--'+name,type=Path,required=True)
    for name in ('registration','sha256'):parser.add_argument('--'+name,required=True)
    a=parser.parse_args()
    p=read.registered([a.registration,a.sha256])
    require(all(read.digest((read.BASE/k).read_bytes())==v for k,v in p['operators'].items()),'Changed numerical source')
    reg=read.registered(p['producer_registration']);job=read.registered(p['producer_job'])
    require(reg['physical_request']==p['original_request'] and reg['measured_read']==p['earlier'] and
            job['name']==p['case'] and job['args'][job['args'].index('--request-sha')+1]==p['original_request'][1] and
            job['script']==p['producer_script'],'Changed fixed-wall execution')
    h=read.registered(p['original_request']);prior=read.registered(p['earlier'])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        source=Path(folder)/'original.zip'
        read.archived.archive_download(p,source)
        with ZipFile(source) as archive:result=collect(archive,p,h,prior)
    read.archived.save(a.out/'actual_thinner_wall_continued_upper_flank.json',result)
    print(json.dumps(dict(original_status=result['original_status'],measured_upper_steps=len(result['actual_upper_steps']),
                          both_positive_flanks=result['both_wings_positive_on_this_finite_wall'])),flush=True)


if __name__=='__main__':
    main()
