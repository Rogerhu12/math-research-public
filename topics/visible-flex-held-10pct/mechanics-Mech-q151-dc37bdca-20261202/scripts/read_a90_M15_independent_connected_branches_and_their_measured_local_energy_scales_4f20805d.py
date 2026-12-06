"""Read either or both independently continued M15 branches and compare the two actual roots when available."""
import argparse
import hashlib
import inspect
from pathlib import Path

import fold_a90_M15_deformed_section_and_connected_root_trace_4f20805d as engine
import read_a90_M15_actual_roots_and_adjacent_barrier_from_saved_sections_4f20805d as original

former,archive,require=original.former,original.archive,original.require


def checked_branch(a,role,spec):
    physical=former.read_registered(spec['resumed_request'])
    job=former.read_registered(spec['resumed_job'])
    registration=former.read_registered(physical['physical_registration'])
    prior=former.read_registered(physical['measured_report'])
    require(role==physical['role'] and physical['case']=='M15' and
            physical['common_negative']==prior['interior'][-1]['G5_state'] and
            prior['interior'][-1]['force_sign']==-1 and physical['contract']==prior['identity']['contract']
            and Path(spec['resumed_worker'][0]).name==job['script'] and spec['resumed_request'][1] in job['args']
            and (former.BASE/spec['resumed_worker'][0]).is_file()
            and archive.original(former.BASE/spec['resumed_worker'][0],spec['resumed_worker'][1]) is not None and
            spec['archive']['archive_name'].endswith('-1-'+job['name']), 'Different physical source branch or predecessor')
    if 'previously_received' in spec:
        finished=former.read_registered(spec['previously_received'])
        expected={k:v for k,v in spec.items() if k!='previously_received'}
        require(finished['physical_registration']==expected and finished['role']==role and
                finished['source']['archive_sha256']==spec['archive']['archive_sha256'] and
                finished['restoration']['starting_source']==physical['progress'],
                'Different previously received independent branch')
        return finished,physical,registration
    args=argparse.Namespace(out=a.out/role,grid_dir=a.grid_dir/role)
    args.out.mkdir(parents=True,exist_ok=True);args.grid_dir.mkdir(parents=True,exist_ok=True)
    params=dict(registration)
    for key in ('run_id','job_id','archive_id','archive_bytes','archive_sha256','archive_name','source_commit'):
        params[key]=spec['archive'][key]
    collected={}
    def current_archive(z,names):
        leaf='actual_original_material_continuation.json'
        if leaf not in names:
            stops={}
            for n in ('failure_small.json','incomplete.json','failure.json'):
                if n in names:stops[n]=former.json.loads(z.read(n))
            return dict(role=role,archive=spec['archive'],accepted_pair=None,branches={},original_stops=stops,
                        stage='original source restoration not recorded')
        raw=z.read(leaf)
        marker=former.json.loads(raw)
        require(marker['source']==registration and marker['physical_contract']==physical['contract'] and
                marker['starting_source']==physical['progress'] and marker['original_report']==physical['measured_report']
                and marker['restored_material_members']>0,'Different restored material source or role')
        collected['restoration']=dict(member=leaf,sha256=hashlib.sha256(raw).hexdigest(),starting_source=marker['starting_source'])
        return None
    def capture(actual_role,step,item,accepted,number):
        require(actual_role==role,'M15 section belongs to the other physical branch')
        measurement=step['measurement']
        sources={}
        resolution=step.get('local_position_and_energy_resolution')
        for tag,source in measurement['by_rule'].items():
            actual=item['by_rule'][tag]
            require(actual['state_sha256']==source['state_sha256'] and actual['x_sha256']==source['x_sha256']
                    and actual['fixed_lambda_min']==source['minimum_fixed_eigenvalue'],
                    'Different measured fixed-section state')
            sources[tag]=dict(actual,fixed_gradient_l2=source['fixed_gradient_l2'])
            if resolution is not None:
                bound=resolution['local_energy_correction_scales'][tag]
                force=max(abs(value) for value in item['force_interval_N'])
                slope=min(abs(value) for value in item['slope_interval_N_per_mm'])
                require(bound['fixed_face_residual_J']==source['fixed_gradient_l2']**2/(2*source['minimum_fixed_eigenvalue']*1000)
                        and bound['radial_residual_J']==force**2/(2*slope*1000)
                        and resolution['linearized_distance_mm']==force/slope,'Different original local energy estimate')
        dest=args.out/('section_%02d.json'%number)
        record=dict(common_negative=physical['common_negative'],role=role,accepted=accepted,
                    parent=step['parent_state'],C_mm=item['C_mm'],G5_state=item['G5_state'],by_rule=sources,
                    force_interval_N=item['force_interval_N'],slope_interval_N_per_mm=item['slope_interval_N_per_mm'],
                    local_position_and_energy_resolution=resolution)
        archive.save(dest,record)
        collected.setdefault('sections',[]).append(dict(member=dest.name,sha256=hashlib.sha256(dest.read_bytes()).hexdigest()))
    source=inspect.getsource(original.run)
    def swap(before,after):
        nonlocal source
        require(source.count(before)==1,'Different original M15 reader interface')
        source=source.replace(before,after)
    swap('            ident=former.json.loads', '            missing=current_archive(z,names)\n            if missing is not None:return missing\n            ident=former.json.loads')
    anchor='                code=header+core+'
    def add_capture(core):
        key="            small['steps'].append(dict(parent=prev,state=item['G5_state'],C_mm=item['C_mm'],accepted=valid,"
        require(core.count(key)==1,'Different retained M15 section records')
        return core.replace(key,"            capture(role,step,item,valid,len(small['steps'])+1)\n"+key)
    insert="                core=add_capture(core)\n"
    swap(anchor,insert+anchor)
    swap('scope=dict(former.collect.__globals__,finish=finish)','scope=dict(former.collect.__globals__,finish=finish,capture=capture)')
    scope=dict(original.run.__globals__,current_archive=current_archive,capture=capture,add_capture=add_capture)
    exec(compile(source,__file__+'::original_M15','exec'),scope)
    result=scope['run'](args,params)
    require(set(result.get('branches',{})).issubset({role}),'Different selected M15 branch')
    result.update(collected,role=role,physical_registration=spec)
    archive.save(args.out/'actual_independent_branch.json',result)
    return result,physical,registration


def main(a):
    plan=former.read_registered([str(a.request),a.request_sha])
    require(bool(plan['branches']) and set(plan['branches']).issubset({'minimum','saddle'}),'Missing material branch')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    roots={};histories={};contracts={};commons={};priors={};refs={}
    for role,spec in plan['branches'].items():
        result,physical,reg=checked_branch(a,role,spec)
        if 'previously_received' in spec:
            refs[role]=dict(original_registered_document=spec['previously_received'])
        else:
            leaf=a.out/role/'actual_independent_branch.json'
            refs[role]=dict(member=leaf.relative_to(a.out).as_posix(),sha256=hashlib.sha256(leaf.read_bytes()).hexdigest())
        hist=result.get('branches',{}).get(role)
        if not hist or not hist['root']:continue
        root=hist['root']
        require(hist['common_middle']==physical['common_negative'] and root['G5_state']==root['by_rule']['G5']['state_sha256'],
                'Different M15 common branch or root source')
        roots[role]=root;histories[role]=hist
        contracts[role]=physical['contract'];commons[role]=hist['common_middle']
        original_request=former.read_registered(reg['producer_request'])
        work=former.read_registered(original_request['M15_work_request'])
        priors[role]=work['measured_M13_pair']
    output=dict(physical_archives={k:v['archive'] for k,v in plan['branches'].items()},branches=refs,
                accepted_roles=sorted(roots),accepted_pair=None,new_source_integrations=0,new_equilibria=0)
    if set(roots)=={'minimum','saddle'}:
        require(contracts['minimum']==contracts['saddle'] and commons['minimum']==commons['saddle'] and
                priors['minimum']==priors['saddle'] and roots['minimum']['C_mm']>roots['saddle']['C_mm'],
                'Different connected M15 family or reversed root order')
        prior=former.read_registered(priors['minimum'])
        actual=engine.barrier_and_residuals({k:dict(summary=v) for k,v in roots.items()},
                    {k:dict(accepted_root=dict(accuracy=v['root']['accuracy'])) for k,v in histories.items()},prior)
        for values in actual.values():
            energy=values['M15_saddle_minus_well_J']
            for ref in ('same_angle','whole_family'):
                divisor=prior['whole_family_reference'][ref+'_J']
                values.update({ref+'_reference_J':divisor,ref+'_ratio':energy['energy_J']/divisor,
                               ref+'_local_dR_dlnh':-2*energy['membrane_J']/divisor})
        pair=dict(common_M15_middle=commons['minimum'],by_rule=actual)
        checked=dict(branches=histories)
        original.finish(checked,dict(accepted_pair=pair,shared_middle=dict(G5_state=commons['minimum'])),roots,prior)
        output['accepted_pair']=checked['accepted_pair']
    archive.save(a.out/'actual_M15_roles_and_net_barrier.json',output)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('request','out','grid-dir'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    main(parser.parse_args())
