"""Read both measured turns and actual force and surface candidates of the two synchronous 0.2 mm grips on one phase-enriched source grid."""
import argparse
from copy import copy
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[name]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_source_path_inputs_4f20805d import member
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
from contact_actual_family_virtual_work_4f20805d import phase_reference
from contact_H020_sync_second_phase_parents_4f20805d import actual_native
from contact_material_family_source_field_4f20805d import stationary_field


def restore(a):
    if not a.resume:return
    check(digest(a.resume)==a.resume_sha256,'Different registered phase continuation')
    rec=json.loads(a.resume.read_bytes());rr,pack=branch_archive(rec,a.grid_dir/'partial')
    with pack as z:
        s=json.loads(member(z,rr,'phase_source_summary.json'))
        check(s['plan_sha256']==a.plan_sha256 and s['producer_sha256']==rr['script_sha256']==digest(__file__),
              'Different saved shell and finger source job')
        for name in rr['outputs']:
            f=Path(name)
            if f.is_absolute() or '..' in f.parts:continue
            if name in ('phase_source_summary.json','frames.json','source_material_tiles.npz') or (
                    len(f.parts)>1 and f.parts[0] in ('reference_arrays','fields') and f.suffix in ('.npz','.json')):
                dest=a.out/f;dest.parent.mkdir(exist_ok=True,parents=True);dest.write_bytes(member(z,rr,name))


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different actual source selection')
    plan=json.loads(a.plan.read_bytes())
    for name,want in plan['implementations'].items():check(digest(BASE/'scripts'/name)==want,'Different implementation '+name)
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True);restore(a)
    prefix=a.grid_dir/'sources';parents,seen,donor=actual_native(plan,prefix)
    first=next(iter(parents.values()));h=plan['thickness_mm']
    check(all((v['geometry'],v['model'])==(first['geometry'],first['model']) for v in parents.values()),'Changed geometry or operator')
    defaults=json.loads(DEFAULT.read_bytes());mp=BASE/defaults['frozen_model_manifest']
    check(digest(mp)==defaults['frozen_model_manifest_sha256'],'Different original frozen physics')
    manifest=json.loads(mp.read_bytes());check(manifest['source_fields_sha256']==first['geometry'],'Changed source geometry')
    for name,want in first['geometry'].items():check(digest(a.cache/name)==want,'Different material field '+name)
    cutoff=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=cutoff:raise TimeoutError('Measured source tile advances and last accepted physical states remain available')
    result_file=a.out/'phase_source_summary.json'
    result=dict(plan_sha256=a.plan_sha256,producer_sha256=digest(__file__),source_selection_sha256=plan['selection_sha256'],
                thickness_mm=h,stage='actual native force, collapse and surface-peak candidates registered',fields={})
    if result_file.exists():
        stored=json.loads(result_file.read_bytes());check(stored['plan_sha256']==a.plan_sha256 and stored['producer_sha256']==digest(__file__),
                                                         'Different local physical source task');result=stored
    def publish():save(result_file,result)
    publish()
    with tempfile.TemporaryDirectory(prefix='held-real-phase-source-') as td:
        before=[Path(k).stem for k in first['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment,Isometry
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_common_phase_carrier_fields_4f20805d import TiledGeometry,shared_shell
        from contact_F15_append_direct_midphases_4f20805d import build,normalized_source_probes
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_multiple_source_tiles_4f20805d import evaluate_many
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        check(loaded_sources(frozen,first['model'],(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Loaded mechanics differs from the archived native fixture')
        geom=Q151Geometry.from_cache(a.cache);tiled=TiledGeometry(geom)
        old=FreeShell(a.cache,16,128,12,8,h,grid_dir=a.grid_dir);old._geom=tiled;old._reference=donor['H0']
        fine=shared_shell(old);basis=build(old,fine,tiled,lambda _:guard())
        check((basis['old_size'],basis['fine_size'])==(627,639) and len(basis['appended_order'])==12,'Wrong physical chart')
        result['phase_source']=dict(retained=basis['old_chart_order'],added=basis['appended_order'],
                    native_coefficients={k:raw(fine.enrichment_coeff[k]) for k in basis['appended_order']})
        same_grid=dict(coordinates={k:raw(getattr(old.grid,k)) for k in ('q','u','side','w','y0')},phase=result['phase_source'],
                       source_geometry=first['geometry'],native_donor=raw(donor['H0']),plan=a.plan_sha256)
        frame_file=a.out/'frames.json';ends={v['parameters']['end'] for v in parents.values()}
        frame0={};frame1={}
        def load_arrays(refs):
            out={}
            for k,r in refs.items():
                path=a.out/r['path'];check(digest(path)==r['npz_sha256'],'Changed frame member '+k)
                with np.load(path,allow_pickle=False) as z:arr=z['values'].copy()
                check(raw(arr)==r['raw_sha256'] and list(arr.shape)==r['shape'],'Changed frame values '+k);out[k]=arr
            return out
        for end in sorted(ends):
            top,bot=(old.frame(((old.grid.d<=.1*D)&(old.grid.side==sg))[:,None]) for sg in (1,-1))
            check(max(np.linalg.norm(top-donor['A'],axis=1)/np.linalg.norm(donor['A'],axis=1))<2e-10,'Wrong retained upper control')
            A=donor['A'] if end=='free' else np.vstack((top,bot[-1]));frame0[end]=(A,None)
        if frame_file.exists():
            saved=json.loads(frame_file.read_bytes());check(saved['owner']==same_grid,'Different phase source frame')
            bank=load_arrays(saved['files']);fine._reference=bank['H0']
            check(np.array_equal(fine._reference[:627,:627],donor['H0']),'Wrong embedded natural source')
            for end in ends:
                a0,w0,a1,w1=(bank[k+'_'+end] for k in ('old_A','old_W','A','W'));n=627-len(a0)
                fa,fb=(fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==sg))[:,None]) for sg in (1,-1))
                actual=fa if end=='free' else np.vstack((fa,fb[-1]))
                check(max(np.linalg.norm(a0-frame0[end][0],axis=1)/np.linalg.norm(a0,axis=1))<2e-10 and
                      max(np.linalg.norm(a1-actual,axis=1)/np.linalg.norm(a1,axis=1))<2e-10 and
                      np.array_equal(w1[:627,:n],w0) and not np.any(w1[627:,:n]) and
                      np.max(abs((a1/np.linalg.norm(a1,axis=1)[:,None])@w1))<1e-7,'Different restored material control')
                frame0[end]=(a0,w0);frame1[end]=dict(A=a1,W=w1)
            result['normalized_source_check']=saved['source_check']
        else:
            rp=normalized_source_probes(old,fine,tiled);check(rp['passed'],'Appended material direction failed direct independent source check')
            result['normalized_source_check']=dict(passed=rp['passed'],threshold=rp['threshold'],columns=rp['columns'])
            for end,(A,_) in frame0.items():frame0[end]=(A,donor['W'] if end=='free' else old.whitener(A))
            frame1,cert=phase_reference(old,fine,donor['H0'],frame0)
            bank={'H0':fine.reference_stiffness()}
            for end,(A0,W0) in frame0.items():
                bank.update({'old_A_'+end:A0,'old_W_'+end:W0,'A_'+end:frame1[end]['A'],'W_'+end:frame1[end]['W']})
            save(frame_file,dict(owner=same_grid,files=preserve_arrays(a.out,bank),native=cert,source_check=result['normalized_source_check']))
        cp=Contact(fine,48,1536,10.);original_contact=Contact(old,48,1536,10.)
        exs={};im={};params={}
        for fixture,fp in parents.items():
            p=argparse.Namespace(**fp['parameters']);end=p.end;A0,W0=frame0[end]
            def whiten(rows):
                if len(rows)==len(A0):want,value=A0,W0
                else:want,value=donor['A'],donor['W']
                check(max(np.linalg.norm(rows-want,axis=1)/np.linalg.norm(want,axis=1))<2e-10,'Changed physical pose')
                return value
            old.whitener=whiten
            try:base=Experiment(old,original_contact,p)
            finally:del old.whitener
            base.constraint_rows=A0;base.W=W0;ex=copy(base);ex.shell=fine;ex.W=frame1[end]['W'];ex.constraint_rows=frame1[end]['A']
            ex.Wrel=ex.W if end=='free' else None;ex.iso=Isometry(fine)
            exs[fixture]=ex;im[fixture]=base;params[fixture]=p
        def rule(o,n,cap,f):
            stream=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',n,None,cap,o,a.grid_dir,a.kernel_cache_mib*f,a.tile_rings,guard)
            return ShellRule(stream,'g%dt%d'%(o,n))
        high=rule(5,512,32,1.);tile=a.out/'source_material_tiles.npz'
        try:
            z0={k:np.r_[r['x'],np.zeros(12)] for k,r in seen.items()}
            src,times=evaluate_many(high.stream,z0,same_grid,checkpoint=tile,restore=tile if tile.is_file() else None)
            result['common_source']=dict(new_geometry_tiles=times['new_geometry_tiles'],restored=times['restored_tiles'],
                                         fields=len(src),rule='g5t512')
            prepared={}
            for k,r in seen.items():
                guard();fi=r['fixture'];p=params[fi];ex=exs[fi];co=im[fi];o=r['origin'];theta=np.deg2rad(o['theta_deg'])
                path=a.out/'fields'/k;path.mkdir(parents=True,exist_ok=True)
                n=co.W.shape[1];d=r['d'];E,g,parts=src[k]
                contract=dict(geometry=first['geometry'],model=first['model'],h_mm=h,fixture=fi,gap=p.gap,end=p.end,
                      index=o['index'],theta_deg=o['theta_deg'],direction=o['direction'],source_x=raw(r['x']),source_d=raw(d),
                      source='g5t512',turn=o['turn'],original=r.get('source_archive',parents[fi]['registration']),contact=[48,1536,128.,1.],
                      native_W=raw(co.W),W=raw(ex.W),A=raw(ex.constraint_rows),phase_source=result['phase_source'],producer=digest(__file__))
                identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
                control=LoadedControl(fine,ex,cp,ex.W,p,theta,identity)
                if not control.soft:control.refine_contact_switch=True
                old_control=LoadedControl(old,co,original_contact,co.W,p,theta,identity)
                old_rule=ShellRule(None,'g5t512');old_rule.bind_signed(r['x'],E,g[:627],parts)
                old_read=old_control.read(old_rule,r['x'],d)
                high.bind_signed(z0[k],E,g,parts);state=control.read(high,z0[k],d)
                same=np.r_[state[1][:n],state[1][-2:]] if control.soft else state[1][:n]
                native=r['original'];fingers=[v['outward_center_force_N'] for v in native['fingers']]
                check(np.allclose(state[2]['finger_N'],fingers,rtol=3e-7,atol=2e-7) and
                      abs(state[2]['drive_torque_Nm']-native['drive_torque_Nm'])<3e-8 and
                      state[2]['proper_pose'] and state[2]['constraint_residual']<1e-7 and
                      abs(state[2]['total_potential_J']-old_read[2]['total_potential_J'])<2e-10 and
                      np.allclose(same,old_read[1],rtol=1e-7,atol=2e-8),'Physical source or retained finger controls changed '+k)
                vals=dict(native_original=o,source_same_original_chart=old_read[2],source_enriched=state[2],original_full_allowed=len(old_read[1]),
                          expanded_full_allowed=len(state[1]),original_source_stationary=old_control.allowed(old_read[2]),expanded_source_stationary=control.allowed(state[2]),
                          physical_phase_sources=basis['appended_order'],
                          added_coordinates_basis='Twelve constraint-preserving natural-metric combinations; these components do not correspond individually to the listed phases',
                          added_orthogonalized_phase_inf=float(max(abs(state[1][n:n+12]))),
                          added_orthogonalized_coordinates=state[1][n:n+12].tolist())
                inc=path/'initial.json';save(inc,vals)
                result['fields'][k]=dict(origin_sha256=o['control_sha256'],x=o['x_sha256'],d=o['d_sha256'],
                           added_phase_inf=vals['added_orthogonalized_phase_inf'],original_source_inf=old_read[2]['projected_inf'],
                           complete_expanded_source_inf=state[2]['projected_inf'],initial_sha256=digest(inc))
                prepared[k]=(control,state,contract)
            result['two_turn_same_control']={}
            for fi,case in plan['fixtures'].items():
                i=case['maximum_interturn_difference_index'];first_name=fi+'-'+str(i);second_name=fi+'-second-'+str(i)
                f1=prepared[first_name][1];f2=prepared[second_name][1]
                result['two_turn_same_control'][fi]=dict(index=i,theta_deg=seen[first_name]['origin']['theta_deg'],
                    first_x=raw(seen[first_name]['x']),second_x=raw(seen[second_name]['x']),
                    first_d=raw(seen[first_name]['d']),second_d=raw(seen[second_name]['d']),
                    measured_world_position_RMS_mm=seen[second_name]['origin']['same_index_world_material_RMS_mm'],
                    two_g5_projected_inf=[f1[2]['projected_inf'],f2[2]['projected_inf']],
                    added_phase_work_inf=[result['fields'][name]['added_phase_inf'] for name in (first_name,second_name)],
                    second_minus_first_energy_J=f2[2]['total_potential_J']-f1[2]['total_potential_J'],
                    second_minus_first_torque_Nm=f2[2]['drive_torque_Nm']-f1[2]['drive_torque_Nm'])
            result['stage']='all source and phase directions measured';publish()
            def log(data):
                with (a.out/'material_matrix_events.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(data)+'\n')
            high.stream=ShoulderMomentTangent(high.stream,log)
            for fi in plan['fixtures']:
                i=plan['fixtures'][fi]['primary_index'];k=fi+'-'+str(i);ctrl,state,contract=prepared[k];r=seen[k]
                done=stationary_field(a.out/'fields'/k,ctrl,high,state,(z0[k],r['d']),r['origin'],contract,guard,rule)
                result['fields'][k].update(terminal_sha256=digest(a.out/'fields'/k/'terminal.json'),terminal_stage=done['stage'],
                       final=done['final'],spectrum=done.get('spectrum_head'));publish()
            result['stage']='registered force peaks processed';publish()
            return 0 if all(result['fields'][fi+'-'+str(plan['fixtures'][fi]['primary_index'])]['terminal_stage']=='complete'
                            for fi in plan['fixtures']) else 2
        finally:high.stream.close()


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--minutes',type=float,default=270.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=7500.);a=parser.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):parser.error('Both actual resume id and checksum are required')
    try:sys.exit(run(a))
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True);save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-2400:]));raise
