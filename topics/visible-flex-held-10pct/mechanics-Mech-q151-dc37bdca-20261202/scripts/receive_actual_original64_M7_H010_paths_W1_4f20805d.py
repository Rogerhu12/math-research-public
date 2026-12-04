"""Receive the original64 angular fold budget, H010 fixed paths, and the W1 reference audit."""
import argparse
import hashlib
import json
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def checked(path, expected):
    require(sha(path)==expected, 'Different signed file '+str(path))
    return json.loads(path.read_bytes())


def emitted(directory, name, data):
    directory.mkdir(parents=True, exist_ok=True)
    (directory/name).write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')


def receive(a,p):
    for state in p['sources']:
        key=state['kind']
        run,att,case,art,zip_sha=state['producer'].split('/')
        folder=a.base/'results/runs'/run/f'extension-{att}-{case}'
        manifest=checked(folder/'run.json',state['manifest_sha256'])
        require(str(manifest['run_id'])==run and str(manifest['attempt'])==att and manifest['case']==case
                and manifest['source_sha']==state['source_commit'] and manifest['solver_step']==state['solver_step'],
                'Different original official run')
        outputs=manifest['outputs']
        def get(name):
            return checked(folder/'output'/name,outputs[name]['sha256'])
        def check_npz(field):
            original=outputs[field['member']]
            require(original['sha256']==field['npz_sha256'] and original['npy_raw_payload_sha256']['x.npy']==field['x_sha256'],
                    'Wrong archive or raw physical field identity')
        source=dict(producer=state['producer'],job=state['job'],source_commit=manifest['source_sha'],
                    manifest_sha256=state['manifest_sha256'],entry=manifest['job']['script'],
                    script_sha256=manifest['script_sha256'],solver_step=manifest['solver_step'],
                    checked_small_documents_against_official_manifest=True,archived_NPZ_reopened=False)
        if key=='angular_center':
            rule=get('rule_pair.json');trans=get('actual_M5_to_M7_transfer.json');meta=get('continuation_identity.json')
            raw=get('G3/progress.json')
            g3=rule['centers']['G3'];obs=g3['observation'];h0=trans['natural_identity']
            index=get('reference_matrices/'+h0+'/index.json');metric=index['matrices']['direct']
            require(set(rule['centers'])=={'G3'} and rule['contract']==meta['contract']==trans['contract']
                    and g3['status']==raw['status']=='outer_iteration_budget' and raw['x_sha256']==g3['x_sha256']
                    and raw['checkpoint_sha256']==g3['checkpoint_sha256'] and
                    outputs[g3['checkpoint_file']]['sha256']==g3['checkpoint_sha256'] and
                    outputs[g3['checkpoint_file']]['npy_raw_payload_sha256']['x.npy']==g3['x_sha256']
                    and metric['dimension']==2940 and metric['matrix_sha256']==trans['natural_metric_sha256'],
                    'Different actual M7 checkpoint or reference')
            cursor=0
            for block in metric['upper_parts']:
                require(block['first']==cursor and outputs['reference_matrices/'+h0+'/'+block['file']]['sha256']==block['sha256'],
                        'Missing metric shard')
                cursor=block['last']
            require(cursor==2940 and obs['all_fixed_coefficients']==2932 and obs['outer']==12 and
                    abs(obs['force_N'])>1e-7 and not rule['both_center_equations_solved'],'Unexpected physical stage')
            data=dict(source=source,grid=[64,128],angle_deg=90,K=65,M=7,role='near-full local branch fold candidate',
                G3_status=g3['status'],physical_field={k:g3[k] for k in ('checkpoint_file','checkpoint_sha256','x_sha256')},
                G3_candidate={k:obs[k] for k in ('outer','h_mm','C_mm','force_N','k_N_per_mm','projected_inf',
                    'fixed_section_lambda_min','fixed_section_lambda_max','negative','near_zero','all_fixed_coefficients')},
                tolerances=raw['solver_tolerances'],G5_started=False,critical_thickness_accepted=False,
                source_sides_verified=False,natural_metric=dict(identity=h0,sha256=metric['matrix_sha256'],
                    dimension=metric['dimension'],upper_shards=len(metric['upper_parts']),
                    reference_h_mm=index['audit']['reference_h_mm'],native_HVP_relative=trans['native_metric_three_current_HVP_relative']),
                source_rule_pair_sha256=outputs['rule_pair.json']['sha256'])
        elif key=='H010':
            summary=get('path_summary.json');ss=summary['states']
            names={f'H150_h010-a{angle}-i{i:02d}' for angle in (45,60,90) for i in range(3,13)}
            require(summary['complete'] and set(ss)==names and len(ss)==summary['requested']==30,'Incomplete true H010 paths')
            for k,v in ss.items():
                check_npz(v['field'])
                require(outputs[v['result']]['sha256']==v['result_sha256'],'Different per-control result')
            parents={}
            for angle in (45,60,90):
                k0,k1=[f'H150_h010-a{angle}-i{i:02d}' for i in (11,12)]
                v0,v1=[get(ss[k]['result']) for k in (k0,k1)]
                require(v1['actual_previous_parent']['field']['x_sha256']==v0['field']['x_sha256'] and
                        all(v['h_mm']==.1 and v['degree']==angle and v['source_stationarity_both'] and
                            v['chain_source_qualified'] for v in (v0,v1)), 'Different signed H010 parents')
                parents[str(angle)]=[dict(x_sha256=v['field']['x_sha256'],C_mm=v['G5']['C_mm'],
                                          G5_total_J=v['G5']['total_J']) for v in (v0,v1)]
            data=dict(source=source,size='H150',h_mm=.1,original_material_grid=[48,128],M=5,
                displacement_space='L2',phase_family_step_deg=15,degrees=[45,60,90],indices=list(range(3,13)),
                assessed=len(ss),stationary_parent_chains=sum(v['chain_source_qualified'] for v in ss.values()),
                G3_G5_energy_force_amplitude_2pct=sum(v['rule_2pct'] for v in ss.values()),
                G3_G5_membrane_and_cross_face_2pct=sum(v['mid_and_both_2pct'] for v in ss.values()),
                G3_G5_each_face_2pct=sum(all(v['each_surface_2pct'].values()) for v in ss.values()),
                actual_last_two_per_angle=parents,summary_sha256=outputs['path_summary.json']['sha256'],
                adjacent_displacement_space_verified=False,section_stability_verified=False)
        else:
            require(key=='W1','Unknown source')
            fail=get('W1_physical_failure.json');env=get('native_material_environment.json');actual=get('identity.json')
            name='reference_matrices/'+actual['contract']+'/index.json'
            index=get(name);metric=index['matrices']['direct'];audit=index['audit']
            require(env['matched'] and fail['status']=='failed' and fail['reason']=='Full physical natural metric remains unresolved'
                    and any(t['function']=='install_metric' for t in fail['frames']) and audit['blocks']==654
                    and metric['dimension']==2937 and metric['matrix_sha256']==audit['physical_matrix_sha256']
                    and 'local_result.json' not in outputs,'Different W1 failure or matrix')
            for block in metric['upper_parts']:
                n='reference_matrices/'+actual['contract']+'/'+block['file']
                require(outputs[n]['sha256']==block['sha256'],'Missing W1 natural-matrix shard')
            data=dict(source=source,registered_native_matches=True,selected_environment=env['selected'],failure=fail,
                published_job_log_sha256=state['job_log_sha256'],published_job_log_bytes=state['job_log_bytes'],
                reference=dict(identity=actual['contract'],dimension=metric['dimension'],sha256=metric['matrix_sha256'],
                    G3_blocks=audit['blocks'],maximum_block_HVP_relative=audit['maximum_HVP_relative'],
                    source_skew_upper_bound=audit['skew_upper_bound'],shards=len(metric['upper_parts']),
                    index_sha256=outputs[name]['sha256']),complete_whitening_verified=False,
                measured_new_equilibria=0,physical_stability_measured=False)
        emitted(a.out,state['output'],data)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    receive(a,checked(a.base/a.plan,a.plan_sha))
