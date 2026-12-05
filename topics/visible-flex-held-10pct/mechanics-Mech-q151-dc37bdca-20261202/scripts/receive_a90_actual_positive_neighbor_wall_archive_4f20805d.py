"""Read a local wall-side measurement and its field and curvature checkpoints from the original archive."""
import argparse
import ast
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archived


BASE, require, digest = archived.BASE, archived.require, archived.digest


def registered(pair):
    return json.loads(archived.original(BASE/pair[0], pair[1]))


def observation_reader(p):
    # Execute only the original pure scalar classifications. No imported mechanical solver is initialized.
    env = dict(np=np, require=require)
    for key, names in (('classification_source', ['sign_pair','classify']), ('comparison_source', ['comparison'])):
        name, expected = p[key]
        tree = ast.parse(archived.original(BASE/name, expected), filename=name)
        definitions = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in names]
        require([node.name for node in definitions]==names, 'Different scalar classification source')
        exec(compile(ast.Module(body=definitions,type_ignores=[]), name, 'exec'), env)
    return env['comparison']


def block_index(z, folder, phase, binding, blocks):
    path=folder/'blocks'/phase/'index.json'
    data=z.read(path.as_posix())
    head=json.loads(data)
    require(head['phase']==phase and head['completed']==head['total']==blocks==binding['completed_blocks'] and
            head['contract_sha256']==binding['contract_sha256'] and digest(data)==binding['index_sha256'],
            'Different state or incomplete original source coverage')
    for parts in head['members'].values():
        end=0
        for part in parts:
            name=part['file']
            require(name==part['sha256']+'.npz' and len(name)==68 and Path(name).name==name and
                    part['start']==end and part['stop']>end and z.getinfo((path.parent/name).as_posix()).file_size>0,
                    'Missing or disordered original source shard')
            end=part['stop']
    return head,path


def state(z,row,order,observation,setup,prior):
    C=observation['C_mm']
    member=Path(row['state'])
    require(member.parts[0]=='points' and member.parts[-3]=='G'+str(order) and
            member.parent.name=='states' and member.name==row['state_sha256']+'.npz',
            'Unexpected fixed-section archive path')
    m=archived.read_state(z,row,order,C,setup)
    require(m['profile_contract']==setup['contract'] and m['status']==row['status']=='solved' and
            m['K']==65 and m['M']==9 and m['source_sha256']==setup['source'] and
            m['fixed_section_D_sha256']==setup['D'] and m['one_mm_radial_lift_sha256']==setup['L'],
            'Changed material source, control frame or state')
    parent=m['parent']
    require((parent['state_sha256'],parent['x_sha256'],parent['C_mm'],parent['incoming_h_mm'])==prior and
            parent['predicted_C_mm']==C, 'Broken path from the measured predecessor')
    n=328 if order==3 else 556
    head,index=block_index(z,member.parent,'full_section',m['source_block_coverage']['full_section'],n)
    ident=(row['state_sha256'],row['x_sha256'],C,m['h_mm'])
    return dict(m=m,member=row['state'],sha=row['state_sha256']),ident,parent,dict(
        state=row['state'],state_sha256=ident[0],x_sha256=ident[1],source_blocks=n,
        source_index_sha256=m['source_block_coverage']['full_section']['index_sha256'],
        original_F15_plus_24_source=True)


def measure(z,step,setup,parent,compare):
    states={}; track={};parents={}
    for order in (3,5):
        lab='G'+str(order)
        states[order],parent,parents[lab],track[lab]=state(z,step['by_rule'][lab],order,step,setup,parent)
    computed=compare(states)
    require(all(step[k]==v for k,v in computed.items()),'Original two-rule forces or resolution disagree with the states')
    fields=('C_mm','h_mm','measured_reaction_sign','measured_slope_sign','measured_force_interval_N',
            'measured_slope_interval_N_per_mm','G3_G5_relaxed_force_difference_N','physical_response')
    report={k:computed[k] for k in fields}
    for lab,record in computed['by_rule'].items():
        track[lab].update({k:record[k] for k in ('force_N','relaxed_force_N','k_N_per_mm','direct_schur_N_per_mm',
            'section_g_inf','fixed_gradient_l2','fixed_section_positive','minimum_fixed_eigenvalue',
            'linear_force_uncertainty_N','source_observables')})
    report['by_rule']=track
    return states,parent,parents,report


def measured_curvature(z,step,states,report):
    for order,stage in states.items():
        lab='G'+str(order)
        row=step['local_curvature'][lab]['k_C']
        m=stage['m']
        require(row['x_sha256']==m['x_sha256'] and row['step_C_mm']==.001*m['natural_C_mm'],
                'Different fixed-wall curvature field or step')
        binding=row['source_blocks']['fixed_wall_k_C']
        head,path=block_index(z,Path(stage['member']).parent,'fixed_wall_k_C',binding,328 if order==3 else 556)
        parts=head['members']['curvature']
        require(len(parts)==1 and parts[0]['stop']==2,'Different two centered radial curvature probes')
        raw=z.read((path.parent/parts[0]['file']).as_posix())
        require(digest(raw)==parts[0]['sha256'],'Changed curvature probe payload')
        with np.load(BytesIO(raw),allow_pickle=False) as v:
            samples=v['values']
            require(samples.shape==(2,) and np.isfinite(samples).all(),'Invalid curvature readings')
            coarse,half=map(float,samples)
        rich=(4.*half-coarse)/3.
        require((coarse,half,rich)==(row['coarse'],row['half'],row['richardson']),
                'The recorded curvature differs from the two original HVP probes')
        report['by_rule'][lab]['dk_dC_N_per_mm2']=dict(coarse=coarse,half=half,richardson=rich,
            step_C_mm=row['step_C_mm'],source_index_sha256=binding['index_sha256'])


def read(z,p,original,center,compare):
    names=set(z.namelist())
    require(len(names)==len(z.namelist()),'Duplicate archive member')
    inventory={}
    def document(name):
        data=z.read(name)
        inventory[name]=dict(bytes=len(data),sha256=digest(data))
        return json.loads(data)
    identity=document('identity.json')
    replay=document('own_center_coordinate_replay.json')
    require(identity['request_sha256']==p['producer_request'][1] and all(replay['identities'].values()) and
            replay['archived_row_rank']==replay['recovered_row_rank']==8 and replay['same_full_cartesian_H'],
            'Different source request or center tangent')
    c=center['centers']['G5']
    first=(c['npz_sha256'],c['x_sha256'],c['C_mm'],c['h_mm'])
    raw=document('measured_wall_side.json')
    h,ratio=original['target_h_mm'],original['relative_wall']
    require(c['h_mm']==raw['local_fold_h_mm']==center['local_fold_h_mm'] and
            raw['parent']==replay['actual_parent']==original['parent_state_sha256']==first[0] and
            raw['target_h_mm']==h==ratio*c['h_mm'] and raw['relative_wall']==ratio and raw['side']==original['side'] and
            raw['measured_fold_source']==original['measured_fold'] and raw['contract']==identity['contract'] and
            raw['source']['angle_deg']==90 and raw['source']['K']==65 and raw['source']['M']==9 and
            raw['source']['physical_h_mm']==h and raw['source']['study']==identity['contract'] and
            raw['source']['fixed_section']==replay['current_D'] and raw['source']['radial_lift']==replay['current_L'],
            'Different actual wall, center, material, controls or study')
    setup=dict(contract=identity['contract'],h_mm=h,degree=90,old_native_columns=3720,added_columns=24,
        fixed_section_dimension=3736,source=raw['source']['source'],D=replay['current_D'],L=replay['current_L'])
    parent=first
    observations=[]
    middle=None
    for step in raw['local_minimum_steps']:
        if 'by_rule' not in step:
            observations.append(dict(status=step.get('status'),order=step.get('order')))
            continue
        previous=parent
        states,parent,parents,measured=measure(z,step,setup,parent,compare)
        pointer=step['parent']
        require((pointer['checkpoint'],pointer['x_sha256'],pointer['C_mm'],pointer['h_mm'])==previous and
                all(pointer[lab]==val for lab,val in parents.items()),'Changed measured C-continuation parent')
        measured['status']=step.get('status')
        measured['parent_state_sha256']=previous[0]
        if 'local_curvature' in step:
            measured_curvature(z,step,states,measured)
        if 'linear_position_and_quadratic_force_offsets' in step:
            offsets={}
            for lab,row in measured['by_rule'].items():
                k=row['k_N_per_mm']; dk=row['dk_dC_N_per_mm2']['richardson']
                offsets[lab]=[-k/dk,-.5*k*k/dk]
            require(offsets==step['linear_position_and_quadratic_force_offsets'],'Different radial-position correction')
            measured['linear_position_and_quadratic_force_offsets']=offsets
        observations.append(measured)
        if measured['status']=='local_minimum_measured':
            middle=(parent,measured)
    result=dict(producer={k:p[k] for k in ('run_id','job_id','archive_id','archive_bytes','archive_sha256','source_commit')},
        controls=dict(degree=90,physical_columns=3744,fixed_C_and_S_directions=3736,h_mm=h,ratio=ratio),
        original_center=dict(x_sha256=first[1],state_sha256=first[0],C_mm=first[2],h_mm=first[3]),
        status=raw.get('status','partial_original_source'),original_documents=inventory,
        original_eight_row_projector_error=replay['old_to_current_projector_error'],local_sections=observations,
        measured_minimum=None,flanks={},displacement_space_qualified=False,global_minimum_certified=False)
    if 'minimum' in raw:
        require(middle is not None,'Reported minimum lacks two measured sources')
        endpoint,measured=middle
        summary={k:measured[k] for k in ('C_mm','h_mm','measured_force_interval_N','measured_reaction_sign',
                    'linear_position_and_quadratic_force_offsets')}
        require(summary==raw['minimum'] and all(min(d['dk_dC_N_per_mm2'][k] for k in ('coarse','half','richardson'))>0
                for d in measured['by_rule'].values()),'Reported fixed-wall minimum lacks measured positive local curvature')
        result['measured_minimum']=summary
        for side,sign in (('lower_C',-1),('upper_C',1)):
            parent=endpoint
            for step in raw['flank_steps'][side]:
                if not step.get('continuation_accepted'):
                    continue
                require(summary['measured_reaction_sign']==-1,'A flank was attributed to an unmeasured negative minimum')
                _,child,parents,flank=measure(z,step['measurement'],setup,parent,compare)
                edge=step['local_continuation']
                require(edge['parent_checkpoint']==parent[0] and edge['parent_x']==parent[1] and
                        edge['parent_C_mm']==parent[2] and edge['literal_G3_parent']==parents['G3'] and
                        edge['literal_G5_parent']==parents['G5'] and edge['oriented_actual_increment']>0 and
                        edge['correction_to_predictor_ratio']<=1.,'Broken fixed-wall flank continuation')
                parent=child
                if flank['measured_reaction_sign']==1 and flank['measured_slope_sign']==sign:
                    keys=('h_mm','C_mm','measured_force_interval_N','measured_slope_interval_N_per_mm')
                    require({k:flank[k] for k in keys}==raw['positive_flanks'][side], 'Changed original flank')
                    result['flanks'][side]=flank
        sign=summary['measured_reaction_sign']
        labels={0:'reaction_sign_unresolved',1:'positive_measured_local_minimum',-1:'negative_measured_local_minimum'}
        require(result['status']==labels[sign] or (sign==-1 and len(result['flanks'])==2 and
                result['status']=='connected_negative_minimum_and_two_measured_positive_flanks'), 'Conflicting side outcome')
    if 'incomplete.json' in names:
        result['incomplete']=document('incomplete.json')
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    a=parser.parse_args()
    p=registered([a.registration,a.sha256])
    require(all(digest((BASE/n).read_bytes())==v for n,v in p['operators'].items()),'Different registered reader or original source')
    registration=registered(p['producer_request'])
    job=registered(p['producer_job'])
    require(job['name']==p['case'] and job['args'][job['args'].index('--request-sha')+1]==p['producer_request'][1]
            and job['script']==p['producer_script'],'Different original execution request')
    original=registered(registration['original_plan'])
    center=registered(original['measured_fold'])
    compare=observation_reader(p)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as local:
        f=Path(local)/'original.zip'
        archived.archive_download(p,f)
        with ZipFile(f) as archive:
            result=read(archive,p,original,center,compare)
    archived.save(a.out/'actual_90_degree_positive_neighbor_wall_readback.json',result)
    print(json.dumps(dict(status=result['status'],original=result['producer'],minimum=result['measured_minimum'],
            original_sections=len(result['local_sections']),flanks=list(result['flanks'])),allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
