"""Receive true fixed-finger historical source equilibria and any releases from the signed loaded parent."""
import argparse
from pathlib import Path
from hashlib import sha256
import json
import math

from contact_fixed_sync_source_reception_4f20805d import FACE,ENERGY,checked,relative_checks,require


def receive(root,reg):
    source=reg['source']
    path=root/source['receipt_path']
    run=checked(path,source['receipt_sha256'])
    require(run['solver_step']=='success' and (run['run_id'],run['case'],run['source_sha'],run['script_sha256'])==
            (source['run'],source['case'],source['source_sha'],source['worker_sha256']),'Different completed source job')
    args=run['job']['args']
    planfile=args[args.index('--plan')+1].removeprefix('{task}/')
    planhash=args[args.index('--plan-sha256')+1]
    plan=checked(root/planfile,planhash)
    art=reg['artifact']
    require(art['workflow_run']['head_sha']==run['source_sha'] and str(art['workflow_run']['id'])==run['run_id']
            and art['name']=='q151-extension-'+run['run_id']+'-1-'+run['case'],'Wrong published source artifact')
    def member(n):
        return checked(path.parent/'output'/n,run['outputs'][n]['sha256'])
    name=reg['summary']
    s=member(name)
    dim=reg['held_dimension']
    require(s['stage']=='complete' and s['producer_sha256']==run['script_sha256'] and s['plan_sha256']==planhash and
            s['frame']['complete_allowed']==s['frame']['shell_allowed']==dim and set(s['branches'])==set(reg['branches']),
            'Physical frame, histories or source declaration differ')
    def eigenvalues(data,n,expected):
        require(len(data)==n and data==sorted(data) and all(map(math.isfinite,data)) and data[0]==expected,
                'Incomplete spectrum, eigenspace dimension or lowest mode')
    def array_spec(prefix,key,spec,shape):
        rec=run['outputs'][prefix+spec['path']]
        require(spec['shape']==shape and rec['sha256']==spec['npz_sha256'] and
                rec['npy_raw_payload_sha256']['values.npy']==spec['raw_sha256'],'Different signed '+key)
    for k,shape in [('A',[627-dim,627]),('W',[627,dim]),('H0',[627,627])]:
        spec=s['reference_arrays'][k];array_spec('',k,spec,shape)
        require(spec['raw_sha256']==s['frame'][k+'_sha256'],'Inconsistent original '+k)
    branches={}
    for key,registration in reg['branches'].items():
        ref=s['branches'][key];branch=member(ref['summary_file']);f=branch['final'];b='branches/'+key+'/';last=branch['last_field']
        metadata=run['outputs'][b+last['file']];e=metadata['npy_raw_payload_sha256']
        require(ref['stage']==branch['stage']=='complete' and (branch['origin']['index'],branch['origin']['direction'],branch['origin']['theta_deg'])==
                tuple(registration) and e['x.npy']==last['x_sha256']==f['x_sha256'] and e['d.npy']==last['d_sha256']==f['d_sha256']
                and metadata['sha256']==last['state_sha256'] and f['finger_travel_mm']==[0,0] and last['rule']=='g5t512'
                and ref['summary_sha256']==run['outputs'][ref['summary_file']]['sha256'] and
                ref['detailed_sha256']==branch['detailed_sha256']==run['outputs'][b+'branch_details.json']['sha256'],
                'Different selected historical branch or terminal identity')
        for k,shape in [('shell_gradient',[627]),('contact_gradient',[627]),('contact_travel_gradient',[2]),('projected_total',[dim])]:
            array_spec(b,k,branch['terminal_arrays']['files'][k],shape)
        sp=member(b+'spectrum.json');head=branch['spectrum_head'];spec=sp['spectrum'];owner=sp['owner']
        require(all(spec[k]==v for k,v in head.items()) and head['dimension']==dim and
                owner['rule']=='g5t512' and owner['contract_id']==branch['contract_id'] and owner['producer_sha256']==run['script_sha256']
                and owner['x_sha256']==f['x_sha256'] and owner['d_sha256']==f['d_sha256']
                and run['outputs'][b+'spectrum.json']['sha256']==branch['spectrum_sha256'],'Wrong loaded spectrum owner')
        eigenvalues(spec['sorted_eigenvalues'],dim,head['active_side_lowest'])
        require(math.isclose(f['drive_torque_Nm'],f['upper_drive_torque_Nm']+f['lower_drive_torque_Nm'],abs_tol=2.e-12),
                'Original torque components differ')
        items=ENERGY+('total_potential_J','drive_torque_Nm','C_over_C0','amplitude_ratio','finger_N_0','finger_N_1')+FACE
        if dim==620:items+=('upper_drive_torque_Nm','lower_drive_torque_Nm')
        axes={k:dict(projected_inf=v['projected_inf'],stationary=v['stationary'],quantities=relative_checks(v['physics'],items))
              for k,v in branch['independent_source'].items()}
        require(set(axes)=={'g3t512','g5t256'},'Missing a source axis')
        face={k:relative_checks(v['items'],ENERGY+FACE) for k,v in branch['face_sampling'].items()}
        branches[key]=dict(origin=branch['origin'],summary_sha256=ref['summary_sha256'],terminal=last,final=f,
            stationary=bool(f['projected_inf']<=2.e-5 and f['constraint_residual']<1.e-7 and f['proper_pose']),
            spectrum=head,spectrum_owner=owner,spectrum_sha256=branch['spectrum_sha256'],eigenvalues_checked=dim,
            independent_source=axes,surface=branch['surface'],face_axes=face,fingers=branch['hand'])
    releases={}
    require(set(s.get('releases',{}))==set(reg['releases']),'Different release inventory')
    for key,expected_dimension in reg['releases'].items():
        r=s['releases'][key];p=member(r['progress_file']);src=r['source'];loaded=branches['return_zero']
        require(r['complete'] and p['complete'] and p['origin']==src and src['parent_index']==144 and
                src['loaded_x']==loaded['final']['x_sha256'] and src['loaded_fingers']==loaded['final']['d_sha256'] and
                src['parent_endpoint']=='branches/return_zero/'+loaded['terminal']['file'] and
                all(p['observed'][k]==v for k,v in r['observed'].items()) and p['shape']==r['shape'] and p['source_axes']==r['source_axes'] and
                run['outputs'][r['progress_file']]['sha256']==r['progress_sha256'],'Release starts at a different shell or hand state')
        selected=p['attempts'][p['chosen']];sp=selected['spectrum'];n=r['full_spectrum_dimension']
        eigenvalues(sp['complete_eigenvalues'],n,r['minimum_eigenvalue'])
        out=Path(r['progress_file']).parent
        a=run['outputs'][str(out/selected['state'])];mode=run['outputs'][str(out/selected['lowest_mode'])]
        require(n==expected_dimension==sp['dimension'] and sp['classification']==r['spectrum']==p['spectrum_classification']
                and r['final_array']==selected['state']==a['sha256']+'.npz'
                and selected['x_sha256']==a['npy_raw_payload_sha256']['x.npy']==r['observed']['x_sha256']
                and selected['extra_sha256']==a['npy_raw_payload_sha256']['extra.npy']==r['observed']['extra_sha256']
                and selected['lowest_mode']==mode['sha256']+'.npz','Different release endpoint or full allowed spectrum')
        orb=r['exact_pose_orbit_check']
        if orb:
            ev=sp['complete_eigenvalues'];overlap=orb['squared_lowest_mode_overlap']
            bound=ev[1]-(ev[1]-ev[0])*(1.-overlap)
            require(sp['two_sphere_axis_orbit']==orb and 0<=overlap<=1 and orb['second_ordered_eigenvalue']==ev[1]
                    and math.isclose(bound,orb['lower_bound_for_computed_matrix_perpendicular_to_this_orbit'],abs_tol=1.e-14),
                    'The reported transverse finite-matrix bound differs')
        axes={k:dict(projected_inf=v['projected_inf'],stationary=v['stationary'],
                     quantities=relative_checks(v['observables']['items'],ENERGY+FACE+('total_potential_J',)))
              for k,v in r['source_axes'].items()}
        releases[key]=dict(source=src,endpoint_sha256=a['sha256'],chosen_mode_npz_sha256=mode['sha256'],progress_sha256=r['progress_sha256'],
            observed=r['observed'],shape=r['shape'],contact=p['contact'],spectrum=r['spectrum'],eigenvalues_checked=n,
            independent_hand_force_reporting='Release source probes report total residuals, energies and strain envelopes at the fixed field. Their receipt omits separate finger reaction values; the displayed reaction is the dedicated physical contact read at that field.',
            smallest=r['minimum_eigenvalue'],tolerance=sp['tolerance'],exact_pose_orbit=orb,source_axes=axes,
            face_grid=r['face_grid'],faces=r['faces'],face_axes={k:relative_checks(p[k+'_faces']['items'],ENERGY+FACE) for k in ('radial','angular')})
    return dict(schema='q151-received-fixed-source-histories-and-release-v1',source=source,
        artifact=dict(id=art['id'],bytes=art['size_in_bytes'],sha256=art['digest'].split(':')[1]),parameters=dict(path=planfile,sha256=planhash),
        official_summary_sha256=run['outputs'][name]['sha256'],frame=s['frame'],branches=branches,releases=releases,
        scope='Actual source-integrated K12/M8 equilibria, field-specific spectra and the listed releases. Only the independent numerical axes reported here have been measured.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('root',type=Path);p.add_argument('registration',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
    a.out.write_text(json.dumps(receive(a.root,json.loads(a.registration.read_bytes())),indent=2,allow_nan=False)+'\n')
