"""Compare the measured 0.8-mm returning 310-degree phase equilibrium with a strictly larger Cartesian angular space."""
import argparse
import json
import os
from hashlib import sha256
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[variable]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_source_path_inputs_4f20805d import member
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
from contact_H080_measured_M20_phase_parent_4f20805d import read_parent
from contact_H080_phase_fixed_M20_to_M24_frame_4f20805d import expanded_shell,natural_frame
from contact_H080_phase_fixed_M24_equilibrium_4f20805d import stationary_field


def restore(a):
    if not a.resume:return
    check(digest(a.resume)==a.resume_sha256,'Different partial archive registration')
    reg=json.loads(a.resume.read_bytes());r,pack=branch_archive(reg,a.grid_dir/'partial')
    with pack as z:
        receipt=json.loads(member(z,r,'comparison.json'))
        check(receipt['plan_sha256']==a.plan_sha256 and receipt['producer_sha256']==digest(__file__)==r['script_sha256'],
              'Different adjacent displacement calculation')
        for key in r['outputs']:
            p=Path(key)
            if p.is_absolute() or '..' in p.parts:continue
            if (key in ('comparison.json','initial.json') or
                (p.parts[0] in ('natural_frame','initial_work','field','reference_arrays') and p.suffix in ('.json','.npz'))):
                file=a.out/p;file.parent.mkdir(exist_ok=True,parents=True);file.write_bytes(member(z,r,key))


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different measured M20 to M24 registration');p0=json.loads(a.plan.read_bytes())
    for name,want in p0['implementations'].items():
        check(digest(BASE/'scripts'/name)==want,'Different numerical method '+name)
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True);restore(a)
    q=p0['anchor'];m=read_parent(q,a.grid_dir/'parents');f=m['terminal']['final']
    registry=json.loads(DEFAULT.read_bytes());fp=BASE/registry['frozen_model_manifest']
    check(digest(fp)==registry['frozen_model_manifest_sha256'],'Different original source registration')
    man=json.loads(fp.read_bytes());check(man['source_fields_sha256']==m['root']['geometry'],'Different natural geometry')
    for k,h in man['source_fields_sha256'].items():check(digest(a.cache/k)==h,'Different source material '+k)
    limit=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=limit:raise TimeoutError('The completed natural columns and true source states remain available')
    docfile=a.out/'comparison.json';doc=json.loads(docfile.read_bytes()) if docfile.exists() else dict(
        plan_sha256=a.plan_sha256,producer_sha256=digest(__file__),actual_parent=q,stage='measured phase equilibrium')
    check(doc['plan_sha256']==a.plan_sha256 and doc['producer_sha256']==digest(__file__) and doc['actual_parent']==q,
          'Wrong physical space continuation')
    def flush():save(docfile,doc)
    flush()
    with tempfile.TemporaryDirectory(prefix='q151-310-phase-M24-') as tmp:
        frozen,_=freeze(Path(tmp),man);model=m['root']['model'];before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        from contact_common_phase_carrier_fields_4f20805d import TiledGeometry,shared_shell
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_H080_sync_M20_phase_chart_4f20805d import build
        from contact_F15_nested_ritz_4f20805d import audit_field,embed
        from contact_F15_append_direct_midphases_4f20805d import normalized_source_probes
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        from contact_held_grid_from_terminal_4f20805d import difference
        from contact_held_finger_vector_4f20805d import optional_vectors
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different loaded shell implementation')
        p=argparse.Namespace(**m['physical'])
        check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.contact_radial,p.contact_angular,p.penalty,p.radius,p.gtol)==
              (.8,16,128,12,8,'fixed','sync',48,1536,128.,10.,2e-5),'Wrong historical fixture')
        p.contact_radial,p.contact_angular,p.penalty=96,3072,256.
        geom=Q151Geometry.from_cache(a.cache);tiled=TiledGeometry(geom)
        original=FreeShell(a.cache,16,128,24,20,.8,grid_dir=a.grid_dir);original._geom=tiled
        old=shared_shell(original);chart=build(original,old,tiled,lambda _:guard());old._reference=m['H']
        check(chart['appended_order']==m['source_contract']['material_phase_names'],'Different twelve real material columns')
        signed=m['phase_frame']['owner']
        grid={k:raw(getattr(old.grid,k)) for k in signed['grid']}
        co={k:raw(old.enrichment_coeff[k]) for k in chart['appended_order']}
        check(grid.keys()==signed['grid'].keys() and all(grid[k]==signed['grid'][k] for k in grid if k!='y0') and
              co.keys()==signed['coefficients'].keys(),'Different native material coordinates or phase identities')
        measured_native=(grid==signed['grid'] and co==signed['coefficients'])
        top,bottom=(old.frame(((old.grid.d<=.1*D)&(old.grid.side==side))[:,None]) for side in (1,-1))
        measured=np.vstack((top,bottom[-1]));A0=np.column_stack((m['A0'],measured[:,-12:]))
        norm=np.linalg.norm(A0,axis=1)
        check(max(np.linalg.norm(measured[:,:2967]-m['A0'],axis=1)/norm)<2e-10 and
              np.max(abs((A0/norm[:,None])@m['W']))<1e-7,'Different old seven controls or true parent tangent')
        numerical_change=not measured_native or raw(A0)!=m['source_contract']['A']
        # Recover the twelve old row coefficients independently from the saved signed phase columns.
        block=m['W'][-12:,-12:]
        check(np.linalg.matrix_rank(block)==12,'The stored phase tangent cannot determine all twelve row coefficients')
        inferred=np.linalg.solve(block.T,-(m['A0']@m['W'][:2967,-12:]).T).T
        row_replay=float(np.max(np.linalg.norm(inferred-measured[:,-12:],axis=1)/norm))
        check(row_replay<2e-10,'Physical polar controls disagree with the signed phase tangent')
        audit=dict(source_grid=signed['grid'],current_grid=grid,source_coefficients=signed['coefficients'],current_coefficients=co,
            source_A=m['source_contract']['A'],current_A=raw(A0),signed_W=raw(m['W']),signed_H0=raw(m['H']),modified_native=numerical_change,
            inferred_phase_row_relative=row_replay,current_polar_rows=preserve_arrays(a.out,{'retained_7row_A':A0})['retained_7row_A'])
        if numerical_change:
            probe=normalized_source_probes(original,old,tiled);check(probe['passed'],'Changed source-normalized phase coordinates')
            audit['normalized_source_probes']=probe
            action=old.hessian_action(np.zeros(old.size));errors=[]
            for j in range(old.size-12,old.size):
                guard();v=np.zeros(old.size);v[j]=1.;t=action(v);err=np.linalg.norm(t-m['H']@v)/np.linalg.norm(t)
                check(err<2e-8,'Different phase reference action at the actual parent');errors.append(float(err))
            audit['natural_phase_action_relative']=errors
        doc['parent_coordinate_replay']=audit;flush()
        fine,kept,added=expanded_shell(old);z=embed(m['x'],fine.size,kept);d=m['d']
        doc['field_transfer']=audit_field(old,fine,m['x'],kept);flush()
        owner=dict(parent=q['endpoint_sha256'],parent_A=raw(A0),parent_W=raw(m['W']),parent_H0=raw(m['H']),
                   chart_native=grid,chart_coefficients=co,kept_sha256=raw(kept),new_indices=raw(added),plan=a.plan_sha256)
        A,W,nat=natural_frame(old,fine,m['H'],A0,m['W'],kept,added,owner,a.out/'natural_frame',guard)
        def allowed(rows):
            reference=A if len(rows)==7 else A[:6]
            check(rows.shape==reference.shape and max(np.linalg.norm(reference-rows,axis=1)/np.linalg.norm(reference,axis=1))<2e-10,
                  'Incorrect physical pose or bottom yaw')
            return W if len(rows)==7 else None
        fine.whitener=allowed
        try:ex=Experiment(fine,None,p)
        finally:del fine.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=None
        cp=Contact(fine,96,3072,10.);theta=np.deg2rad(310.)
        contract=dict(parent_endpoint=q['endpoint_sha256'],source_contract=m['source_contract'],M=24,K=24,A=raw(A),W=raw(W),H0=nat['H0'],
            kept=raw(kept),added=raw(added),material_phase_names=chart['appended_order'],theta=theta,contact=[96,3072,256.],source='g5t512',
            physical_coordinates=3555,allowed=3548,producer=digest(__file__),plan=a.plan_sha256)
        op=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest();ctrl=LoadedControl(fine,ex,cp,W,p,theta,op);ctrl.refine_contact_switch=True
        def event(w):
            with (a.out/'material_events.jsonl').open('a',encoding='utf8') as out:out.write(json.dumps(w)+'\n')
        def rule(o,n,cap,share):
            st=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',n,None,cap,o,a.grid_dir,share*a.kernel_cache_mib,a.tile_rings,guard)
            return ShellRule(st,'g%dt%d'%(o,n))
        high=rule(5,512,32,1.)
        try:
            initial=a.out/'initial.json';ini_folder=a.out/'initial_work';ini_folder.mkdir(exist_ok=True)
            if initial.is_file():
                ii=json.loads(initial.read_bytes());ref=ii['shell_gradient'];file=ini_folder/ref['path']
                check(ii['owner']==contract and digest(file)==ref['npz_sha256'],'Different saved embedded gradient')
                with np.load(file,allow_pickle=False) as a0:gs=a0['values'].copy()
                check(gs.shape==(3555,) and raw(gs)==ref['raw_sha256'],'Different stored same-field force')
                high.bind_signed(z,ii['shell_Nmm'],gs,ii['material'])
            first=ctrl.read(high,z,d);u,gs,parts=high(z)
            _,gc,gd,mo,stats=cp.value(z,theta,d,p.penalty);oldwork=m['fields']
            same=first[2];row_scale=np.linalg.norm(A0,axis=1);lam=np.linalg.lstsq((A0/row_scale[:,None]).T,gs[kept]+gc[kept],rcond=None)[0]/row_scale
            lower=lam[-1]*ctrl.lower_reference*same['lower_yaw_correlation']/1000.
            check(np.allclose(gs[kept],oldwork['shell_gradient'],rtol=2e-7,atol=2e-8) and
                  np.allclose(gc[kept],oldwork['contact_gradient'],rtol=2e-7,atol=2e-8) and
                  np.allclose(gd,oldwork['contact_travel_gradient'],rtol=2e-7,atol=2e-8) and
                  np.allclose(first[1][:2972],oldwork['projected_total'],rtol=2e-7,atol=2e-8) and
                  same['proper_pose'] and same['constraint_residual']<1e-7 and
                  all(abs(same[k]-f[k])<2e-8 for k in ('membrane_J','bending_J','shell_J','total_potential_J','amplitude_ratio')) and
                  abs(mo/1000.-f['drive_torque_Nm'])<2e-8 and abs(lower-f['lower_drive_torque_Nm'])<2e-8 and
                  abs(mo/1000.-lower-f['upper_drive_torque_Nm'])<2e-8,'Different physical G5 shell/hand, pose or split actuator torque')
            if not initial.exists():
                ref=preserve_arrays(ini_folder,{'gs':gs})['gs']
                save(initial,dict(owner=contract,shell_gradient=ref,shell_Nmm=u,material=parts,observed=same,
                     retained_inf=float(np.max(abs(first[1][:2972]))),added_inf=float(np.max(abs(first[1][2972:]))),
                     retained_original_upper_lower_Nm=[mo/1000.-lower,lower],forces=optional_vectors(cp,z,theta,d,p.penalty,stats,guard)))
            doc.update(stage='all 576 additional Cartesian works measured',initial_sha256=digest(initial),
                  retained_inf=float(np.max(abs(first[1][:2972]))),added_inf=float(np.max(abs(first[1][2972:]))),
                  initial_projected_inf=same['projected_inf'],new_allowed=3548);flush()
            high.stream=ShoulderMomentTangent(high.stream,event)
            t=stationary_field(a.out/'field',ctrl,high,first,(z,d),q,contract,guard,rule,m['terminal']['face'])
            doc.update(stage=t['stage'],endpoint='field/'+t['endpoint'],endpoint_sha256=t['endpoint_sha256'],terminal_sha256=digest(a.out/'field'/'terminal.json'),
                       old=f,final=t['final'],old_spectrum=m['terminal']['spectrum_head'],spectrum=t.get('spectrum_head'),
                       source_axes={k:dict(stationary=v['stationary'],projected_inf=v['actual']['projected_inf']) for k,v in t.get('source_axes',{}).items()})
            if 'face' in t:
                doc.update(same_96x512_envelope=difference(m['terminal']['face']['envelope'],t['face']['envelope']),
                    current_face_sampling={k:t['face'][k] for k in ('radial','angular')},current_peak_coordinates=t['face']['coordinates'])
            if 'initial_to_final' in t:
                from contact_F15_ritz_source_correct_4f20805d import compare_values
                doc['physical_adjacent']=compare_values(f,t['final'])
                doc['split_torques_adjacent']=difference({k:f[k] for k in ('upper_drive_torque_Nm','lower_drive_torque_Nm')},
                     {k:t['final'][k] for k in ('upper_drive_torque_Nm','lower_drive_torque_Nm')})
            flush();return 0 if t['stage']=='complete' else 2
        finally:high.stream.close()


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','plan','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--kernel-cache-mib',type=float,default=7500.);ap.add_argument('--tile-rings',type=int,default=4)
    ap.add_argument('--minutes',type=float,default=270.);a=ap.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):ap.error('Both checkpoint registration and SHA are required')
    try:sys.exit(run(a))
    except Exception as error:
        a.out.mkdir(exist_ok=True,parents=True);save(a.out/'failure_small.json',dict(type=type(error).__name__,message=str(error),trace=traceback.format_exc()[-2600:]));raise
