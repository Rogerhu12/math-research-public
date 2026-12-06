"""Read the two independently continued M13 traces and compare their measured roots."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a90_original_M13_connected_pair_and_source_cursors_4f20805d as source

original,require=source.original,source.require


def collect_role(a,p,role,physical,work,pair,old_job,archive_registration):
    binding=p['roles'][role]
    metadata=binding['archive']
    plan=source.read_registered(binding['request'])
    job=source.read_registered(binding['job'])
    original.original(source.BASE/binding['entry'][0],binding['entry'][1])
    require(plan['role']==role and plan['parent_archive']==p['original_archive_registration'] and
            job['name']==metadata['case'] and job['script']==Path(binding['entry'][0]).name and
            job['args'][job['args'].index('--request-sha')+1]==binding['request'][1],
            'Different M13 role, continuation or parent archive')
    proof=source.read_registered(plan['actual_readback'])
    require(proof['interior'][-1]['G5_state']==plan['middle'] and proof['interior'][-1]['force_sign']==-1,
            'Different measured negative interior for the continuation')
    folder=a.out/role
    folder.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        archive=Path(tmp)/'continued.zip'
        original.archive_download(metadata,archive)
        with ZipFile(archive) as z:
            names=set(z.namelist())
            require(len(names)==len(z.namelist()),'Duplicate M13 continuation archive member')
            if 'execution.json' not in names or 'identity.json' not in names:
                info={k:json.loads(z.read(k)) for k in ('execution.json','identity.json','incomplete.json') if k in names}
                result=dict(status='original_execution_or_physical_identity_absent',trace=None,archive=metadata,
                            original_available=info)
                original.save(folder/'role_source.json',result)
                return result
            execution=json.loads(z.read('execution.json'))
            require(execution['request_sha256']==binding['request'][1] and execution['physical_contract']==proof['contract'] and
                    execution['original_request']==archive_registration['producer_request'] and execution['role']==role and
                    execution['original_readback']==plan['actual_readback'],'Different archived M13 continuation')
            cfg=dict(archive_registration)
            for key in ('run_id','job_id','archive_id','archive_bytes','archive_sha256','source_commit'):
                cfg[key]=metadata[key]
            result=source.collect(z,cfg,old_job,physical,work,pair)
    require(result['contract']==proof['contract'] if 'contract' in result else result['identity']['contract']==proof['contract'],
            'Different original M13 physical contract')
    for name in ('source_cursors','latest_states'):
        for member,entry in result.pop(name,{}).items():
            node=Path(member).parts[1]
            result.setdefault('by_node',{}).setdefault(node,{}).setdefault(name,{})[member]=entry
    receipts={}
    for node,values in sorted(result.pop('by_node',{}).items()):
        path=folder/(node+'.json')
        original.save(path,values)
        raw=path.read_bytes()
        receipts[node]=dict(member=str(path.relative_to(a.out)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    require(set(result.get('branches',{}))<={role},'A second role occurs in this single-role archive')
    result.update(role=role,archive=metadata,execution=execution,node_sources=receipts)
    original.save(folder/'role_source.json',result)
    return result


def paired_results(rows,reference,common):
    out={}
    for tag in ('G3','G5'):
        roots={r:rows[r]['by_rule'][tag] for r in ('minimum','saddle')}
        require(roots['saddle']['C_mm']<roots['minimum']['C_mm'] and
                roots['saddle']['k_N_per_mm']<0<roots['minimum']['k_N_per_mm'] and
                all(v['fixed_section_positive'] for v in roots.values()),'Different ordering or fixed-section inertia')
        difference={k:roots['saddle']['source_observables'][k]-roots['minimum']['source_observables'][k]
                    for k in ('energy_J','membrane_J','bending_J')}
        den=reference['reference']['whole_family_J']
        before=reference['by_rule'][tag]['delta_U_J']
        change=abs(difference['energy_J']-before)
        ratio=change/abs(difference['energy_J']) if difference['energy_J'] else None
        by_endpoint={}
        for role,old in (('minimum','well'),('saddle','saddle')):
            cur=roots[role]
            fields=dict(cur['source_observables'],C_mm=cur['C_mm'],k_N_per_mm=cur['k_N_per_mm'])
            vals={}
            for quantity,value in fields.items():
                baseline=reference['by_rule'][tag][old][quantity]
                diff=abs(value-baseline)
                rel=diff/abs(value) if value else None
                vals[quantity]=dict(M11=baseline,M13=value,absolute=diff,relative_to_M13=rel,
                                    passes_2pct=rel<=.02 if rel is not None else diff==0)
            by_endpoint[role]=vals
        out[tag]=dict(saddle=roots['saddle'],well=roots['minimum'],M13_saddle_minus_well=difference,
            M11_barrier_J=before,absolute_barrier_change_J=change,relative_barrier_change_to_M13=ratio,
            barrier_passes_2pct=ratio<=.02 if ratio is not None else change==0,
            whole_family_bending_J=den,R=difference['energy_J']/den,
            dR_dlnh=-2*difference['membrane_J']/den,
            signed_membrane_over_bending_difference=(difference['membrane_J']/difference['bending_J']
                                                       if difference['bending_J'] else None),
            endpoint_responses=by_endpoint)
    return dict(common_negative_M13_middle=common,by_rule=out)


def run(a,p):
    for path,expected in p['operators'].items():original.original(source.BASE/path,expected)
    archive=source.read_registered(p['original_archive_registration'])
    old_job=source.read_registered(archive['producer_job'])
    original.original(source.BASE/archive['producer_entry'][0],archive['producer_entry'][1])
    physical=source.read_registered(archive['producer_request'])
    work=source.read_registered(physical['work_receipt'])
    req=source.read_registered(physical['work_request'])
    pair=source.read_registered(req['pair'])['a90_M11']
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    roles={}
    states={}
    errors={}
    for role in ('minimum','saddle'):
        try:
            info=collect_role(a,p,role,physical,work,pair,old_job,archive)
            roles[role]=info
            trace=info.get('branches',{}).get(role,{})
            if trace.get('root') is not None:
                states[role]=trace['root']
        except Exception as exc:
            errors[role]=dict(type=type(exc).__name__,message=str(exc))
    joined=None
    if len(states)==2:
        common=roles['minimum']['branches']['minimum']['common_middle']
        require(common==roles['saddle']['branches']['saddle']['common_middle'] and
                roles['minimum']['contract']==roles['saddle']['contract'] and
                roles['minimum']['h_mm']==roles['saddle']['h_mm']==pair['h_mm'] and
                all(v['interior'][-1]['G5_state']==common and v['interior'][-1]['force_sign']==-1 for v in roles.values()),
                'Different M13 interior, physical space or thickness')
        joined=paired_results(states,pair,common)
    role_sources={}
    for role,record in roles.items():
        path=a.out/role/'role_source.json'
        raw=path.read_bytes()
        branch=record.get('branches',{}).get(role,{})
        role_sources[role]=dict(member=str(path.relative_to(a.out)),sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw),
                               status=record['status'],accepted_root=branch.get('root') is not None,
                               accepted_sections=sum(x.get('accepted') is True for x in branch.get('steps',[])))
    original.save(a.out/'a90_M13_actual_role_sources_and_paired_energies.json',dict(h_mm=pair['h_mm'],angle_deg=90,
                  physical=5304,fixed_C_S=5296,role_sources=role_sources,errors=errors,accepted_pair=joined,critical_h_mm=None))
    require(not errors,'One or more archived role records could not be verified')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration',required=True);parser.add_argument('--sha256',required=True)
    parser.add_argument('--out',type=Path,required=True);parser.add_argument('--grid-dir',type=Path,required=True)
    a=parser.parse_args()
    run(a,source.read_registered([a.registration,a.sha256]))
