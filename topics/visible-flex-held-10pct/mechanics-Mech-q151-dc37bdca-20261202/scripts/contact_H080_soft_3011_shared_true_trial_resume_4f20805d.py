"""Test twelve direct material-phase directions at the measured H.8 compliant/free pressure-patch equilibrium."""
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

# Select the measured 16x128 material coordinates before NumPy dispatch is initialized.
DISPATCH={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
          'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
    e=os.environ.copy();e.update(DISPATCH)
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],e)

import numpy as np
from hashlib import sha256
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_H080_pressure36_measured_4096_4f20805d import measured
from contact_K24_retained_geometry_phase_columns_4f20805d import install_material_columns
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


ORIGINAL_PRODUCER='e0f20b43485f067b3ee89a3e375c0f9c2d9b6a0938d30adcfbd2638876e263a1'


def restore(a):
    check(a.resume is not None and digest(a.resume)==a.resume_sha256,'Missing actual phase-budget registration')
    reg=json.loads(a.resume.read_bytes())
    for name,identity in reg['implementations'].items():
        check(digest(BASE/'scripts'/name)==identity,'Different continuation implementation '+name)
    rr,pack=branch_archive(reg,a.grid_dir/'partial')
    with pack as archive:
        previous=json.loads(member(archive,rr,'phase_comparison.json'))
        check(rr['script_sha256']==reg['producer_sha256'] and rr['script_sha256'] in (ORIGINAL_PRODUCER,'0561f6e1130bf09c38285dac27cd1821c3cf67776b0dbe7e71f737c5a5baff8f',digest(__file__)) and
              previous['producer_sha256']==ORIGINAL_PRODUCER and previous['plan_sha256']==a.plan_sha256 and
              reg['original_plan_sha256']==a.plan_sha256 and previous['origin']['index']==54,
              'Different registered pressure and material-phase history or solver')
        for name,identity in reg['members'].items():
            check(rr['outputs'][name]['sha256']==identity,'Different registered state member '+name)
        for key in rr['outputs']:
            pp=Path(key)
            if pp.is_absolute() or '..' in pp.parts or pp.suffix not in ('.npz','.json'):continue
            if key in ('phase_comparison.json','initial.json') or pp.parts[0] in ('reference','screen','field'):
                blob=member(archive,rr,key);file=a.out/pp;file.parent.mkdir(parents=True,exist_ok=True);file.write_bytes(blob)
    ptr=json.loads((a.out/'field/progress.json').read_bytes())
    file=a.out/'field'/ptr['file']
    check(digest(file)==ptr['state_sha256']==reg['endpoint_sha256'] and ptr['rule']=='g5t4096' and
          ptr['observed']['operator_identity']==reg['operator'] and
          (ptr['x_sha256'],ptr['d_sha256'])==(reg['x_sha256'],reg['d_sha256']),
          'Different actual 3011-coordinate budget endpoint')
    with np.load(file,allow_pickle=False) as st:
        x=st['x'];d=st['d'];meta=json.loads(st['metadata'].item())
        check(x.shape==(3015,) and d.shape==(2,) and raw(x)==ptr['x_sha256'] and raw(d)==ptr['d_sha256'] and
              meta['model_contract']==ptr['model_contract'] and meta['origin']==ptr['origin'] and
              meta['observed']==ptr['observed'],'Different shell, two spring positions or active operator')
    grad=a.out/'field'/('saved_g5_'+ptr['x_sha256']+'.npz')
    check(digest(grad)==reg['members'][str(grad.relative_to(a.out))],'Different true-source derivative')
    with np.load(grad,allow_pickle=False) as st:
        gs=st['gradient'];m=json.loads(st['metadata'].item())
        check(gs.shape==(3015,) and raw(gs)==m['g'] and m['x']==ptr['x_sha256'] and m['owner']==reg['operator'] and
              abs(m['Nmm']-1000*ptr['observed']['shell_J'])<2e-8,'Shell derivative does not belong to the stored state')
    work=a.out/'screen/g5t4096.npz'
    with np.load(work,allow_pickle=False) as st:
        m=json.loads(st['metadata'].item())
        check(m['done']==m['identity']['number_source_tiles']==4436 and raw(st['totals'])==m['payload']['totals'],
              'Incomplete previously measured material-phase work')
    save(a.out/'received_search_start.json',dict(registration_sha256=a.resume_sha256,run=reg['run'],
         endpoint=ptr['state_sha256'],x=ptr['x_sha256'],d=ptr['d_sha256'],true_shell_gradient=raw(gs),
         operator=reg['operator'],restored_source_tiles=4436,producer_sha256=digest(__file__),previous_producer=rr['script_sha256']))


def phase_border(q,folder,geometry):
    run,pack=branch_archive(q,folder)
    with pack as archive:
        check((str(q['run']),q['artifact_id'])==('47320763566',15850530439) and
              run['outputs']['phase_frame.json']['sha256']==q['frame_sha256']
              and run['source_fields_sha256']==geometry and run['script_sha256']==q['producer_sha256'],
              'Incorrect source of the K24/M20 direct-phase reference columns')
        f=json.loads(member(archive,run,'phase_frame.json'));owner=f['owner']
        check(owner['producer']==run['script_sha256'] and owner['material_geometry']==geometry and
              owner['plan']==run['job']['args'][run['job']['args'].index('--plan-sha256')+1],
              'Different direct phase representation or body coordinates')
        spec=f['arrays']['phase_reference_border'];col=raw_arrays(archive,run,spec['path'])['values']
        check(run['outputs'][spec['path']]['sha256']==spec['npz_sha256']==q['source_border_npz_sha256']
              and col.shape==(2979,12) and raw(col)==spec['raw_sha256']==q['source_border_raw_sha256'],
              'Different 12-column natural stiffness border')
    return owner,col


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different actual pressure phase plan')
    plan=json.loads(a.plan.read_bytes());q=plan['anchor']
    for name,sha in plan['implementations'].items():
        check(digest(BASE/'scripts'/name)==sha,'Different implementation '+name)
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True);restore(a)
    saved=measured(q,a.grid_dir/'original');old=saved['parent'];s=saved['summary'];f=s['final']
    check(q['index']==54 and q['direction']=='increasing' and q['theta_deg']==270. and
          s['matched_face_grid']==[48,512] and f['source_rule']=='g5t4096' and
          set(s['independent'])=={'g3t4096','g5t8192'},'Different actual G5 rule, peak sample or hand history')
    reg=json.loads(DEFAULT.read_bytes());fp=BASE/reg['frozen_model_manifest']
    check(digest(fp)==reg['frozen_model_manifest_sha256'],'Different material manifest')
    man=json.loads(fp.read_bytes());model=old['root']['model'];geometry=old['root']['geometry']
    check(man['source_fields_sha256']==geometry,'Different material geometry')
    for k,h in geometry.items():check(digest(a.cache/k)==h,'Different material file '+k)
    donor,border=phase_border(plan['reference_columns'],a.grid_dir/'donor',geometry)
    deadline=time.monotonic()+a.minutes*60
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('The most recent source tiles and actual accepted field are retained')
    path=a.out/'phase_comparison.json'
    doc=json.loads(path.read_bytes()) if path.exists() else dict(plan_sha256=a.plan_sha256,producer_sha256=ORIGINAL_PRODUCER,origin=q,
             reference_donor=plan['reference_columns'],stage='retained measured source and independent material reference',previous=f,
             previous_independent={k:v['observed'] for k,v in saved['independent'].items()})
    check(doc['plan_sha256']==a.plan_sha256 and doc['producer_sha256']==ORIGINAL_PRODUCER and doc['origin']==q,'Different physical continuation')
    flush=lambda:save(path,doc)
    flush()
    with tempfile.TemporaryDirectory(prefix='q151-H080-measured-pressure-phase-') as td:
        prior_modules=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),man);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_pressure_retained_phase_frame_4f20805d import extend
        from contact_common_phase_carrier_fields_4f20805d import TiledGeometry,shared_shell
        from contact_H020_fixed90_last_G5_secants_4f20805d import native
        from contact_footprint_shell_embedding_4f20805d import augmented_contact,augmented_shell
        from contact_material_footprint_ritz_4f20805d import Footprints
        from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream,measure_missing
        from contact_inactive_native_band_4f20805d import install
        from contact_measured_outer_band_evidence_4f20805d import registered_separation
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import stationary_field
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_held_grid_from_terminal_4f20805d import difference
        from contact_held_peak_material_locations_4f20805d import read_locations
        from contact_held_material_equator_4f20805d import ring_measure
        from contact_held_exterior_local_indentation_4f20805d import read_indentation
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),prior_modules)['actual_files_match_signed'],'Wrong shell model')
        p=argparse.Namespace(**old['phys']);p.contact_radial,p.contact_angular,p.penalty=96,3072,128.
        check((p.h,p.end,p.gap,p.finger_stiffness,p.gtol,p.radius)==(.8,'free','compliant',1.,2e-5,10.),'Wrong two springs')
        geom=Q151Geometry.from_cache(a.cache);tiled=TiledGeometry(geom)
        labels,arrays=native(plan['geometry_capture'],a.grid_dir/'source_geometry',a.grid_dir,dict(owner=donor))
        base=FreeShell(a.cache,16,128,24,20,.8,grid_dir=a.grid_dir);base._geom=tiled;bulk=shared_shell(base)
        install_material_columns(base,bulk,tiled,labels,arrays)
        del arrays
        check({k:raw(getattr(base.grid,k)) for k in donor['grid']}==donor['grid'] and
              {k:raw(bulk.enrichment_coeff[k]) for k in labels[15:]}==donor['coefficients'],
              'The five signed native arrays or twelve signed native phase normalization coefficients changed')
        original=old['original_plan'];ppts=Footprints.from_pressure(base,original['pressure_peaks'],original['radius_factors'])
        fp=old['contract']['local_basis']
        check(len(fp)==len(ppts.patches)==2 and ppts.size==36,'Different number of compact pressure modes')
        for cur,prior in zip(ppts.patches,fp):
            check(cur.keys()==prior.keys() and cur['source_peak']==prior['source_peak'] and cur['label']==prior['label'] and
                  all(np.isclose(cur[k],prior[k],rtol=2e-12,atol=2e-12) for k in cur.keys()-{'source_peak','label'}),'Different physical pressure support')
        foot=Footprints(fp);shell=augmented_shell(bulk,foot)
        parentH=old['bulk_frame']['H0'];H=np.empty((2979,2979));H[:2967,:2967]=parentH;H[:,2967:]=border;H[2967:,:2967]=border[:2967].T
        same_natural=raw(parentH)==donor['H0'];extra_checks=[]
        if not same_natural:
            unit=bulk.hessian_action(np.zeros(bulk.size))
            for j in range(12):
                guard();vec=np.zeros(bulk.size);vec[2967+j]=1.;actual=unit(vec)
                err=float(np.linalg.norm(actual-border[:,j])/np.linalg.norm(actual));extra_checks.append(err)
                check(err<2e-8,'Incompatible physical reference border')
        reference=a.out/'reference';reference.mkdir(exist_ok=True);rf=reference/'frame.json'
        owner=dict(parent=q['endpoint_sha256'],original_A=raw(saved['old_A']),original_W=raw(saved['old_W']),reference_plan=plan['reference_columns'],
                   direct_native_coefficients=donor['coefficients'],patches=fp,source_sha256=a.plan_sha256)
        measurement=None;previous=None;old_border=None;old_modes=None
        if rf.exists():
            previous=json.loads(rf.read_bytes());check(previous['owner']==owner,'Different saved reference field')
            def recover_array(key):
                spec=previous['arrays'][key];file=reference/spec['path'];check(digest(file)==spec['npz_sha256'],'Different saved reference file')
                with np.load(file,allow_pickle=False) as data:arr=data['values'].copy()
                check(raw(arr)==spec['raw_sha256'] and list(arr.shape)==spec['shape'],'Different source reference array')
                return arr
            old_border=(recover_array('cross'),recover_array('local_self'))
            old_modes=(recover_array('phase_modes'),previous['phase_preconditioner'])
        frame=extend(bulk,shell,foot,H,saved['old_A'],saved['old_W'],saved_border=old_border,saved_modes=old_modes,guard=guard)
        A,W=frame['A'],frame['W'];kept,new=frame['kept'],frame['added']
        if previous is None:
            arr=preserve_arrays(reference,dict(cross=frame['cross'],local_self=frame['small'],phase_modes=frame['phase_modes']))
            save(rf,dict(owner=owner,phase_preconditioner=frame['phase_preconditioner'],checks=frame['checks'],arrays=arr))
        else:
            for k in ('joint_A_sha256','joint_W_sha256','joint_H0_sha256'):
                check(previous['checks'][k]==frame['checks'][k],'Previously accepted reference changed '+k)
        doc['frame']=dict(sha256=digest(rf),criteria=frame['checks'],donor_old_H0_equal=same_natural,conditional_extra_twelve_HVP=extra_checks);flush()
        def allowed(rows):
            check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,'Different physical upper pose')
            return W
        shell.whitener=allowed
        try:ex=Experiment(shell,None,p)
        finally:del shell.whitener
        ex.constraint_rows=A;ex.W=ex.Wrel=W;theta=np.deg2rad(270.)
        # Reproduce the original 288 by 256 natural-mass evaluation on each near-waist band.
        # The appended direct columns continue to use their own tiled source evaluator.
        previous_geometry=base._geom
        try:
            base._geom=geom
            before_contact=Contact(bulk,96,3072,10.)
        finally:base._geom=previous_geometry
        bands=original['outer_band_documentation']
        def get(k):
            file=BASE/bands[k]['path'];check(digest(file)==bands[k]['sha256'],'Older exact moving-pad registration changed');return json.loads(file.read_bytes())
        sep=registered_separation(get('replay'),get('summary'),get('plan'));wanted=sep['original'];actual=[raw(b.weights) for b in before_contact.bands]
        check(len(actual)==len(wanted)==25 and actual[1:]==wanted[1:],'Different moving-pad nodes')
        outer=None
        if actual!=wanted:
            lim=sep['limit'];outer=install(before_contact,lim['current_native_weight_sha256'],lim['signed_native_weight_sha256'],actual,wanted,raw,
                        lambda problem:save(a.out/'outside_replay_failure.json',problem))
        cp=augmented_contact(before_contact,shell,foot)
        if outer is not None:
            band=cp.bands[0];check(not np.any(outer.outer[band.extra[0].keys//len(band.u)]),'Pressure field reaches excluded outer annulus')
            active=type(band).candidates.__get__(band,type(band))
            def verified(x,centers,radius,h):
                outer(x[:bulk.size],centers,radius,h);return active(x,centers,radius,h)
            band.candidates=verified
        contract=dict(history_index=54,h=.8,coordinates=[3003,3015],allowed=[2999,3011],retained_indices=raw(kept),
                      shell_allowed_sha256=raw(W),pose_rows_sha256=raw(A),source='g5t4096',fresh_pressure_refinement=False,
                      origin=q['endpoint_sha256'],original_operator=f['operator_identity'],reference=digest(rf),plan_sha256=a.plan_sha256)
        ctrl=LoadedControl(shell,ex,cp,W,p,theta,sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest())
        def events(e):
            with (a.out/'kernel.jsonl').open('a',encoding='utf8') as log:log.write(json.dumps(e,separators=(',',':'))+'\n')
        caches={}
        def rule(order,nt,cap,part):
            from contact_held_timed_four_array_cache_4f20805d import attach
            st=PhasePressureStream(bulk,foot,events,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                                    a.grid_dir,0.,a.tile_rings,guard)
            label='g%dt%d'%(order,nt)
            if part>0:
                caches[label]=attach(st,a.grid_dir,a.kernel_cache_mib*part,
                                      dict(parent=q['endpoint_sha256'],material=donor['coefficients'],rule=label),guard)
            return ShellRule(st,label)
        sx=saved['x'];d=saved['d'];z=np.zeros(shell.size);z[kept]=sx
        screen=a.out/'screen';screen.mkdir(exist_ok=True)
        def fill(nt_rule,coeff,ob,tag):
            newg,measure=measure_missing(nt_rule.stream,sx,coeff,ob['shell_J'],
                           dict(checkpoint=q['endpoint_sha256'],component=tag,field=raw(sx),rule=nt_rule.name,frame=digest(rf)),
                           screen/(tag+'.npz'),guard)
            g=np.zeros_like(z);g[kept]=coeff;g[new]=newg
            nt_rule.bind_signed(z,1000.*ob['shell_J'],g,{k:ob[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
            return measure
        def fill_axis(nt_rule,point,travel):
            check(raw(point)==raw(z) and raw(travel)==raw(d),'Different zero embedding')
            rec=saved['independent'][nt_rule.name]
            return fill(nt_rule,rec['source_gradient'],rec['observed'],nt_rule.name)
        high=rule(5,4096,32,1.0)
        try:
            measurement=fill(high,saved['fields']['shell_gradient'],f,'g5t4096')
            start=ctrl.read(high,z,d);_,cg,gd,_,st=cp.value(z,theta,d,p.penalty)
            oldg=saved['fields']['projected_total'];allowed0=np.r_[start[1][:2997],start[1][-2:]]
            check(high.traversals==0 and np.allclose(allowed0,oldg,rtol=2e-7,atol=2e-8) and
                  np.allclose(cg[kept],saved['fields']['contact_gradient'],rtol=2e-7,atol=2e-8) and
                  np.allclose(gd,saved['fields']['contact_travel_gradient'],rtol=2e-7,atol=2e-8)
                  and abs(start[2]['total_potential_J']-f['total_potential_J'])<2e-10 and
                  abs(start[2]['amplitude_ratio']-f['amplitude_ratio'])<2e-10 and
                  abs(start[2]['drive_torque_Nm']-f['drive_torque_Nm'])<2e-8,'The retained physical field or real finger contributions changed')
            if not (a.out/'initial.json').is_file():
                save(a.out/'initial.json',dict(origin=q,contract=contract,field=start[2],directional_work=measurement,
                     old_allowed_residual=float(np.max(abs(allowed0))),added_allowed_residual=float(np.max(abs(start[1][2997:3009]))),
                     twelve_projected_Nmm=start[1][2997:3009].tolist(),old_finger_stiffness_N_per_mm=p.finger_stiffness))
            previous_face=dict(grid=s['matched_face_grid'],envelope={k:v['fine'] for k,v in s['face_adjacent'].items()},
                               coordinates=s['peak_coordinates'],**s['face_sampling'])
            last=stationary_field(a.out/'field',ctrl,high,start,(z,d),dict(index=54,x=raw(sx),d=raw(d),donor=q['endpoint_sha256']),
                                  contract,guard,rule,previous_face,[(3,4096,16),(5,8192,32)],fill_axis)
            doc.update(stage=last['stage'],initial=start[2],terminal_sha256=digest(a.out/'field/terminal.json'),final=last['final'],
                       adjacent=compare_values(f,last['final']),endpoint=last['endpoint'],endpoint_sha256=last['endpoint_sha256'])
            if 'face' in last:
                doc.update(matched_face_grid=last['face']['grid'],adjacent_face=difference(previous_face['envelope'],last['face']['envelope']),
                           source_axes=last['source_axes'],spectrum_head=last.get('spectrum_head'),effective_classification=last.get('effective_classification'))
            if outer is not None:doc['outer_band_actual']=outer.record()
            flush()
            if last['stage']!='complete':return 2
            with np.load(a.out/'field'/last['endpoint'],allow_pickle=False) as end:tx,td=end['x'].copy(),end['d'].copy()
            _,_,_,_,stats=cp.value(tx,theta,td,p.penalty)
            doc['locations']=read_locations(shell,tx,last['face']['coordinates'],stats['fingers'],raw(tx))
            doc['equator']=ring_measure(shell,tx,theta)
            try:
                value=read_indentation(cp,tx,theta,td,p.penalty,stats);file=a.out/'phase_indentation.json';save(file,value);doc['indentation_sha256']=digest(file)
            except Exception as exc:doc['indentation_read_error']={'type':type(exc).__name__,'message':str(exc)[:350]}
            flush();return 0
        finally:
            high.stream.close()
            if caches:save(a.out/'fixed_source_cache.json',caches)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out','cache','grid-dir'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--resume',type=Path);p.add_argument('--resume-sha256')
    p.add_argument('--tile-rings',type=int,default=2);p.add_argument('--kernel-cache-mib',type=float,default=6500.);p.add_argument('--minutes',type=float,default=270.)
    a=p.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):p.error('Incomplete actual partial archive registration')
    try:sys.exit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True);save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc)[:500],trace=traceback.format_exc()[-2200:]));raise
