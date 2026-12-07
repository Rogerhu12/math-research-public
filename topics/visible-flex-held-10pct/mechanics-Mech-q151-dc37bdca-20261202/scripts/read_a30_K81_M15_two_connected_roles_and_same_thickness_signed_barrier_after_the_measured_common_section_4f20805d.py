"""Read two independently archived M15 branches at the 30-degree M13 pair thickness."""
import argparse
import hashlib
import inspect
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a30_K81_M15_common_negative_section_and_original_material_cursors_4f20805d as common

require, signed = common.require, common.prior.read_registered
ROLES = ('minimum','saddle')
TAGS = tuple(common.ORDERS)
ENERGY = common.OBS[:3]
KEYS = ('C_mm','k_N_per_mm') + common.OBS


def write(path, data):
    raw = (json.dumps(data,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_bytes(raw)
    return dict(file=path.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())


def compare(left,right):
    gap = right-left
    ratio = abs(gap/right) if right else None
    return dict(first=left,second=right,second_minus_first=gap,absolute=abs(gap),
                relative_to_second=ratio,passes_2pct=ratio<=.02 if ratio is not None else None)


def quantities(row):
    return dict(C_mm=row['C_mm'],k_N_per_mm=row['k_N_per_mm'],**row['source_observables'])


def compare_rows(left,right):
    return {k:compare(left[k],right[k]) for k in KEYS}


def progress(b,contract,role):
    # Keep the original five source phases, block payload, schedule/field and state checks.
    code = inspect.getsource(common.source_cursors)
    anchor = "parts[1] not in\n                ('same_middle_M15','shifted_middle_M15_1','shifted_middle_M15_2')"
    require(code.count(anchor)==1,'Different original M15 material cursor collector')
    scope = dict(common.source_cursors.__globals__,node=re.compile(role+r'-M15-\d{2}'))
    exec(compile(code.replace(anchor,'node.fullmatch(parts[1]) is None'),common.__file__+'::role_cursors','exec'),scope)
    return scope['source_cursors'](b,contract)


def checked_section(b,step,contract,node,frame,indices):
    measurement = step['measurement']
    C = measurement['C_mm']
    parent = step['parent_state']
    rows = {}
    for tag,count in common.ORDERS.items():
        s = measurement['by_rule'][tag]
        path = Path(s['state'])
        require(path.parts[:4]==('points',node,tag,'states'),'Different role or fixed section')
        m = common.source.read_state(b.z,s,int(tag[1]),C,common.STAGE)
        ix = indices[str(path.parent/'blocks/full_section/index.json')]
        coverage = m['source_block_coverage']['full_section']
        obs = m['latest_observation']
        require((m['profile_contract'],m['K'],m['M'],m['status'],m['reference_seed_h_mm'])==
                (contract,81,15,'solved',.05) and m['parent']==step[tag+'_solver_parent']
                and m['parent']['state_sha256']==parent and ix['sha256']==coverage['index_sha256']
                and ix['contract']==coverage['contract_sha256'] and ix['completed']==ix['total']==coverage['completed_blocks']==count
                and m['fixed_section_D_sha256']==frame['D_sha256'] and m['one_mm_radial_lift_sha256']==frame['one_mm_radial_lift_sha256']
                and obs['force_N']==s['force_N'] and obs['k_N_per_mm']==s['k_N_per_mm']
                and all(obs[k]==s['source_observables'][k] for k in common.OBS),
                'Different fixed section, source predecessor or measured field')
        rows[tag] = dict(state=s['state'],state_sha256=s['state_sha256'],x_sha256=s['x_sha256'],index=ix['sha256'],
                         blocks=count,C_mm=C,force_N=s['force_N'],relaxed_force_N=s['relaxed_force_N'],k_N_per_mm=s['k_N_per_mm'],
                         fixed_section_positive=s['fixed_section_positive'],section_g_inf=s['section_g_inf'],
                         fixed_lambda_min=s['minimum_fixed_eigenvalue'],source_observables={k:obs[k] for k in common.OBS})
        parent = s['state_sha256']
    require(parent==step['G5_state'],'Different G5 endpoint')
    return dict(parent=step['parent_state'],C_mm=C,G5_state=parent,by_rule=rows,sign=measurement['measured_reaction_sign'],
                force_interval_N=measurement['measured_force_interval_N'],slope_interval_N_per_mm=measurement['measured_slope_interval_N_per_mm'])


def trace(b,role,request,base,report,indices,out):
    ready=base['ready_for_two_roles']
    middle=ready['M15_negative']
    native=base['native_frame']
    frame=report['actual_frame']
    require((report['degree'],report['K'],report['M'],report['h_mm'],report['physical'],report['fixed_C_S'],report['role'])==
            (30,81,15,.00365,7572,7564,role) and report['M15_negative']==middle and
            all(report[k]==request[k] for k in ('common_request','common_archive','common_report','M13_guide','guide_point','guide_G5_state'))
            and frame['matrix_sha256']==native['matrix_sha256'] and
            frame['matrix']['member']==native['matrix']['member'] and frame['matrix']['sha256']==native['matrix']['sha256'] and
            frame['D_sha256']==native['D_sha256'] and frame['L_sha256']==native['L_sha256'] and
            frame['coordinate_index_sha256']==native['coordinate_index']['sha256'] and
            frame['coordinate_npz_sha256']==native['coordinates']['sha256'],'Different common chart or M13 guide')
    history=report['branch']
    require(history['common_M15_middle']==middle,'Different connected branch origin')
    connected={middle:ready['C_mm']}
    candidates={}
    out['status']=report.get('status') or 'role report in progress'
    out['fixed_sections']=[]
    for i,step in enumerate(history['steps'],1):
        item=dict(index=i,status=step['status'])
        if step['status']=='measured':
            require(step['parent_state'] in connected,'Disconnected measured section')
            point=checked_section(b,step,report['contract'],role+'-M15-'+str(i).zfill(2),native,indices)
            ok=step.get('continuation_accepted')
            if ok:
                require(step['parent_C_mm']==connected[point['parent']] and step['actual_C_mm']==point['C_mm']
                        and step['oriented_increment']>0 and step['correction_ratio']<=1.,'Different signed continuation')
                connected[point['G5_state']]=point['C_mm']
                candidates[point['G5_state']]=(point,step)
            item.update(C_mm=point['C_mm'],G5_state=point['G5_state'],parent=point['parent'],continuation_accepted=ok,
                        force_interval_N=point['force_interval_N'],slope_interval_N_per_mm=point['slope_interval_N_per_mm'])
            out['last_measured_section']=point
        out['fixed_sections'].append(item)
    candidate=history.get('accepted_root')
    if candidate is None:return
    state=candidate['source_state']
    point,step=candidates[state]
    sign=1 if role=='minimum' else -1
    require(candidate['measurement']==step['measurement'] and candidate['accuracy']==step['local_position_and_energy_resolution']
            and candidate['from_same_M15_middle']==middle and candidate['fixed_section']==7564 and candidate['radial_sign']==sign
            and candidate['state']==point['by_rule']['G5']['state'] and all(
                row['fixed_section_positive'] and sign*row['k_N_per_mm']>0 for row in point['by_rule'].values()),
            'Different measured root, signed tangent or source')
    if report.get('status')!='measured_connected_root':
        out['reported_candidate']=dict(state=state,C_mm=point['C_mm'],producer_status=report.get('status'))
        return
    out['accepted_root']=dict(point,accuracy=candidate['accuracy'],sign_bracket_mm=history['observed_opposite_sign_interval_mm'])


def save_progress(outdir,states,indices):
    # Keep small persisted source identities readable when a branch produces many intermediate sections.
    summary=dict(states=states,source_cursors=indices)
    if len(json.dumps(summary,separators=(',',':')).encode())<=16000:return summary
    nodes=sorted({Path(n).parts[1] for n in set(states)|set(indices)})
    parts={}
    for node in nodes:
        row=dict(states={n:v for n,v in states.items() if Path(n).parts[1]==node},
                 source_cursors={n:v for n,v in indices.items() if Path(n).parts[1]==node})
        parts[node]=write(outdir/(node+'_material_progress.json'),row)
    return parts


def one_role(a,p,role,base,old,folder):
    spec=p['roles'][role]
    req=signed(spec['request'])
    job=signed(spec['job'])
    ready=base['ready_for_two_roles']
    previous=old['accepted_'+role]
    require(req['role']==role and req['M13_contract']==old['contract'] and
            req['M15_negative']==ready['M15_negative'] and req['measured_common_receipt']==p['common'] and
            req['common_report']==ready['common_report'] and req['common_archive']==base['archive']
            and req['guide_point']=='accepted_'+role and req['guide_G5_state']==previous['G5_state'] and
            job['script']==Path(p['producer'][0]).name and job['args'][job['args'].index('--request')+1]==spec['request'][0]
            and job['args'][job['args'].index('--request-sha')+1]==spec['request'][1],'Different role registration')
    arc=spec['archive']
    contract=common.signature([spec['request'][1],p['producer'][1],role,ready['M15_negative']])
    result=dict(role=role,archive=arc,request=spec['request'],contract=contract,common_M15_G5=ready['M15_negative'],
                guide_M13_G5=req['guide_G5_state'],accepted_root=None,status='archive not bound',stops={})
    if arc is None:return result
    require(arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'],'Different archived role')
    path=folder/'physical.zip'
    common.source.archive_download(arc,path)
    with ZipFile(path) as z:
        b=common.Members(z)
        for name in sorted(b.names):
            local=Path(name)
            if local.name in ('incomplete.json','failure.json','physical_stop.json'):
                rec=b.document(name)
                result['stops'][name]=dict(member=b.receipt(name),record={k:rec[k] for k in
                    ('status','reason','error','message','type') if k in rec})
        states,indices=progress(b,contract,role)
        report_name='a30_K81_M15_measured_connected_'+role+'.json'
        if 'identity.json' in b.names:
            require(b.document('identity.json')==dict(contract=contract,request_sha256=spec['request'][1]),
                    'Different saved branch contract')
        else:
            require(not states and not indices and report_name not in b.names,'Missing saved branch identity')
        result['material_progress']=save_progress(a.out,states,indices)
        result['last_progress_by_rule']={tag:rows[-1] for tag in TAGS
            if (rows:=[v for n,v in sorted(states.items()) if Path(n).parts[2]==tag])}
        result['status']='role report absent'
        if report_name in b.names:
            r=b.document(report_name)
            require(r['contract']==contract,'Different role report contract')
            result['report']=b.receipt(report_name)
            trace(b,role,req,base,r,indices,result)
    return result


def same_wall(roots,old):
    require(roots['minimum']['C_mm']>roots['saddle']['C_mm'],'Different connected root ordering')
    refs=signed(old['original_M11'])
    out={}
    for tag in TAGS:
        endpoints={role:quantities(root['by_rule'][tag]) for role,root in roots.items()}
        delta={k:endpoints['saddle'][k]-endpoints['minimum'][k] for k in ENERGY}
        prior=old['accepted_pair']['by_rule'][tag]['M13_saddle_minus_minimum_J']
        require(all(old['accepted_saddle']['by_rule'][tag]['source_observables'][k]-
                    old['accepted_minimum']['by_rule'][tag]['source_observables'][k]==prior[k] for k in ENERGY),
                'Different measured same-wall M13 energy')
        changes={k:compare(prior[k],delta[k]) for k in ENERGY}
        scales={role:r['accuracy']['local_energy_correction_scales'][tag] for role,r in roots.items()}
        norm=refs['by_rule'][tag]['normalized']
        out[tag]=dict(saddle_minus_minimum_J=delta,signed_changes_M13_to_M15=changes,
            barrier_within_2pct=delta['energy_J']>0 and changes['energy_J']['passes_2pct'] is True,
            decomposition_residual_J=delta['energy_J']-(delta['membrane_J']+delta['bending_J']),
            local_energy_correction_J=scales,combined_local_scale_J=sum(v['fixed_face_residual_J']+v['radial_residual_J'] for v in scales.values()),
            same_angle_R=delta['energy_J']/norm['same_angle_reference_J'],whole_family_R=delta['energy_J']/norm['whole_family_reference_J'],
            local_dR_angle_dlnh=-2*delta['membrane_J']/norm['same_angle_reference_J'],
            local_dR_family_dlnh=-2*delta['membrane_J']/norm['whole_family_reference_J'])
    return dict(h_mm=.00365,sign='saddle minus minimum at the same integration rule',by_rule=out,
                signed_differences_G3_to_G5={k:compare(out['G3']['saddle_minus_minimum_J'][k],
                                                       out['G5']['saddle_minus_minimum_J'][k]) for k in ENERGY})


def receive(a):
    p=signed([str(a.request),a.request_sha])
    for key in ('producer','common_reader'):
        common.source.original(common.prior.BASE/p[key][0],p[key][1])
    base=signed(p['common']);old=signed(p['original_pair'])
    ready=base['ready_for_two_roles']
    require(ready and old['accepted_pair'] and (old['degree'],old['h_mm'],old['K'],old['M'])==(30,.00365,81,13)
            and (base['degree'],base['h_mm'],base['K'],base['M'],base['physical'],base['fixed_C_S'])==(30,.00365,81,15,7572,7564)
            and ready['force_interval_N'][1]<0 and base['original_negative']==old['common_negative'],
            'Different signed M13 pair, thickness or measured M15 common negative state')
    result=dict(h_mm=.00365,degree=30,K=81,M=15,physical=7572,fixed_C_S=7564,
                common=p['common'],M15_negative=ready['M15_negative'],original_M13_pair=p['original_pair'],
                roles={},accepted_minimum=None,accepted_saddle=None,accepted_pair=None,
                new_equilibria=0,new_material_integrations=0)
    errors={}
    for role in ROLES:
        try:
            with TemporaryDirectory(dir=a.grid_dir) as temp:
                row=one_role(a,p,role,base,old,Path(temp))
            root=row['accepted_root']
            adjacent=axes=None
            if root is not None:
                adjacent={tag:compare_rows(quantities(old['accepted_'+role]['by_rule'][tag]),
                    quantities(root['by_rule'][tag])) for tag in TAGS}
                axes=compare_rows(quantities(root['by_rule']['G3']),quantities(root['by_rule']['G5']))
            ref=write(a.out/(role+'_M15_source_and_trace.json'),row)
            result['accepted_'+role]=root
            result['roles'][role]=dict(status=row['status'],archive=row['archive'],source=ref,
                M13_to_M15=adjacent,G3_to_G5=axes)
        except Exception as exc:
            errors[role]=dict(type=type(exc).__name__,error=str(exc))
            result['roles'][role]=dict(status='source verification failed',error=errors[role])
    if all(result['accepted_'+r] is not None for r in ROLES):
        result['accepted_pair']=same_wall({r:result['accepted_'+r] for r in ROLES},old)
    write(a.out/'actual_a30_M15_connected_roles_and_same_thickness_signed_barrier.json',result)
    if errors:raise ValueError('Could not verify original role archive: '+', '.join(errors))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('out','grid-dir','request'):cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    args=cli.parse_args()
    args.out.mkdir(parents=True,exist_ok=True);args.grid_dir.mkdir(parents=True,exist_ok=True)
    receive(args)
