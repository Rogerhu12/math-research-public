"""Rebuild the fixed-finger synchronous 310-degree branch and native return-80 source receipt."""
import argparse
from hashlib import sha256
import json
import math
from pathlib import Path

FACE = ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain',
        'surface_most_compressive_strain','surface_most_tensile_strain')
ENERGY = ('membrane_J','bending_J','shell_J')
HELD = ENERGY + ('total_potential_J','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm',
                 'C_over_C0','amplitude_ratio','finger_N_0','finger_N_1')
def require(ok, message):
    if not ok: raise ValueError(message)

def checked(path, expected):
    blob=path.read_bytes()
    require(sha256(blob).hexdigest()==expected,'Wrong bytes in '+str(path))
    return json.loads(blob)

def relative_checks(table,names):
    errors={}
    for name in names:
        row=table[name];a,b=row['coarse'],row['fine']
        rel=abs(a-b)/abs(b) if b else None
        require((rel is None and row['relative_to_fine'] is None) or
                (rel is not None and math.isclose(rel,row['relative_to_fine'],rel_tol=1.e-12,abs_tol=1.e-14)),
                'Different fine denominator for '+name)
        errors[name]=dict(coarse=a,fine=b,absolute=abs(a-b),relative_to_fine=rel,
                          pass_two_percent=rel is not None and rel<=.02)
    return errors

def rebuild(root,registration,job):
    rec=registration['source_read_producer'];path=root/rec['receipt_path'];r=checked(path,rec['receipt_sha256'])
    args=r['job']['args'];original_path=args[args.index('--plan')+1].removeprefix('{task}/')
    require(original_path==registration['source_producer_plan'] and
            args[args.index('--plan-sha256')+1]==registration['source_producer_plan_sha256'],'Wrong source parameter path')
    p=checked(root/original_path,registration['source_producer_plan_sha256'])
    require(r['script_sha256']==rec['worker_sha256'] and r['solver_step']==rec['producer_solver_step']=='success' and
            (r['run_id'],r['source_sha'],r['case'])==(rec['run'],rec['source_sha'],rec['case']), 'Wrong source job')
    def member(name):
        return checked(path.parent/'output'/name,r['outputs'][name]['sha256'])
    def signed_array(prefix,spec,shape):
        name=prefix+spec['path'];reg=r['outputs'][name]
        require(reg['sha256']==spec['npz_sha256'] and spec['shape']==shape and
                reg['npy_raw_payload_sha256']['values.npy']==spec['raw_sha256'],'Wrong registered array '+name)
    s=member('fixed_sync_history_summary.json')
    require(r['outputs']['fixed_sync_history_summary.json']['sha256']==rec['summary_sha256'] and
            s['stage']=='complete' and s['original']==p['original']==registration['original'] and
            s['plan_sha256']==registration['source_producer_plan_sha256'] and s['producer_sha256']==rec['worker_sha256']
            and (s['frame']['shell_allowed'],s['frame']['free_fingers'],s['frame']['complete_allowed'])==(620,0,620),
            'Wrong parent completion or physical chart')
    for name,shape in [('W',[627,620]),('A',[7,627]),('H0',[627,627])]:
        a=s['reference_arrays'][name];signed_array('',a,shape)
        require(a['raw_sha256']==s['frame'][name+'_sha256'],'Wrong original chart '+name)
    actual={}
    for name,i in [('out310',62),('return310',82)]:
        branch=s['branches'][name];prefix='branches/'+name+'/'
        b=member(prefix+'branch_summary.json');prog=member(prefix+'progress.json');whole=member(prefix+'spectrum.json')
        f=b['final'];last=b['last_field'];sp,owner=whole['spectrum'],whole['owner'];t=b['terminal_arrays']
        require(branch['summary_sha256']==r['outputs'][prefix+'branch_summary.json']['sha256'] and
                b['detailed_sha256']==branch['detailed_sha256']==r['outputs'][prefix+'branch_details.json']['sha256'] and
                r['outputs'][prefix+'spectrum.json']['sha256']==b['spectrum_sha256'] and
                b['stage']=='complete' and b['origin']==p['states'][name] and b['origin']['index']==i and
                b['origin']['theta_deg']==310 and prog['observed']==f and prog['origin']==b['origin'] and
                prog['file']==last['file'] and prog['state_sha256']==last['state_sha256'] and
                b['producer_sha256']==owner['producer_sha256']==s['producer_sha256'] and owner['contract_id']==b['contract_id'] and
                prog['rule']==owner['rule']==f['source_rule']=='g5t512' and owner['operator']==f['operator_identity'],
                'Wrong branch chronology or current spectrum owner '+name)
        sr=r['outputs'][prefix+last['file']]
        require(sr['sha256']==last['state_sha256'] and all(sr['npy_raw_payload_sha256'][k+'.npy']==
                last[k+'_sha256']==f[k+'_sha256']==owner[k+'_sha256']==prog[k+'_sha256']==t[k+'_sha256'] for k in ('x','d')),
                'Different physical terminal or signed derivatives '+name)
        for key,shape in [('shell_gradient',[627]),('contact_gradient',[627]),('contact_travel_gradient',[2]),('projected_total',[620])]:
            signed_array(prefix,t['files'][key],shape)
        head=b['spectrum_head'];ev=sp['sorted_eigenvalues']
        require(all(head[k]==sp[k] for k in head) and len(ev)==head['dimension']==620 and all(map(math.isfinite,ev))
                and ev==sorted(ev) and ev[0]==head['active_side_lowest'] and f['finger_travel_mm']==[0,0]
                and math.isclose(f['drive_torque_Nm'],f['upper_drive_torque_Nm']+f['lower_drive_torque_Nm'],abs_tol=2.e-12),
                'Incomplete fixed-finger spectrum or inconsistent synchronous torque')
        axes={key:dict(projected_inf=a['projected_inf'],stationary=a['stationary'],
                  comparisons=relative_checks(a['physics'],HELD+FACE)) for key,a in b['independent_source'].items()}
        require(set(axes)=={'g3t512','g5t256'},'Independent source axes differ')
        faces={key:relative_checks(a['items'],ENERGY+FACE) for key,a in b['face_sampling'].items()}
        actual[name]=dict(origin=b['origin'],endpoint=last,endpoint_member=prefix+last['file'],final=f,source_axes=axes,
            signed_terminal_derivatives=t,surface=b['surface'],surface_sampling=faces,physical_fingers=b['hand'],
            spectrum=head,eigenvalue_count=len(ev),last_eigenvalue=ev[-1],spectrum_sha256=b['spectrum_sha256'],
            branch_summary_sha256=branch['summary_sha256'],detailed_sha256=b['detailed_sha256'],
            spectrum_owner=owner,source_stationary=bool(f['proper_pose'] and f['constraint_residual']<1.e-7 and f['projected_inf']<=2.e-5))
    cand=s['histories']['surface_candidate'];o=cand['signed_source_fields'];field=cand['same_original_field_on_G5']
    for key,shape in [('x',[627]),('d',[2]),('shell_gradient',[627])]:signed_array(o['directory']+'/',o['files'][key],shape)
    require(cand['origin']==registration['states']['surface_candidate']==p['states']['surface_candidate']
            and field['x_sha256']==cand['origin']['x_sha256'] and field['projected_inf']==registration['measured_original_full_projected_inf']['surface_candidate']
            and o['files']['shell_gradient']['raw_sha256']==registration['material_gradient_sha256']['surface_candidate'],'Different sampled return 80 field')
    pair=s['same_control_corrected_pair']
    require((pair['out_index'],pair['return_index'],pair['theta_deg'])==(62,82,310),'Different physical same-control pair')
    return dict(schema='q151-actual-fixed-synchronous-source-pair-reception-v1',source=dict(**rec,job=job),original=p['original'],
                frame=s['frame'],corrected_branches=actual,same_control_pair=pair,
                original_surface_candidate=dict(origin=cand['origin'],values=field,signed_source=o,source_stationary=cand['source_stationary']),
                scope='Two source equilibria at the same prescribed angle and the separate original return-80 source read. The nonstationary midpoint is a path sample. Each source branch retains its own displacement-space and full-cycle convergence questions.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('root',type=Path);p.add_argument('registration',type=Path)
    p.add_argument('job',type=int);p.add_argument('output',type=Path);a=p.parse_args()
    result=rebuild(a.root,json.loads(a.registration.read_bytes()),a.job)
    a.output.write_text(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+'\n')
