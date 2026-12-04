"""Continue the actual H060 fixed/free K24/M28 + twelve material directions from its registered first outgoing state."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

# The source owner was produced with AVX2 NumPy/OpenBLAS. Re-exec before importing
# NumPy so the library dispatch tables are initialized in this process only.
ORIGINAL_NAME = 'contact_H060_phase_event_history_4f20805d.py'
ORIGINAL_SHA = '9f61936feb7c55839d124db9020c195c348f35a62a44fd8da0a19b3fe7a704ce'
CAPTURE_NAME = 'contact_measured_phase_frame_equivalence_4f20805d.py'
CAPTURE_SHA = '367f5ea733de64713fda0c430702905297d5ebf7b4c5d6d9eaf8aff4e42889c5'
CPU_DISPATCH = {
    'OPENBLAS_CORETYPE': 'Zen',
    'OPENBLAS_NUM_THREADS': '1',
    'OMP_NUM_THREADS': '1',
    'MKL_NUM_THREADS': '1',
    'BLIS_NUM_THREADS': '1',
    'NPY_DISABLE_CPU_FEATURES': 'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR',
}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in CPU_DISPATCH.items()):
    environment=os.environ.copy()
    environment.update(CPU_DISPATCH)
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],environment)

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE, DEFAULT, check, digest, raw,save
from contact_fixed_penalty_terminal_4f20805d import measured
from contact_H060_fixed_chronological_phase_parent_4f20805d import read_path
from contact_H060_fixed_chronological_phase_chart_4f20805d import build,extended_frame
from contact_H060_phase_path_first_node_4f20805d import first_node,original_zero
from contact_source_path_history_4f20805d import encoded,put
from contact_source_path_material_fields_4f20805d import RecordedMaterialRule,recover


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different continuation plan')
    check(digest(BASE/'scripts'/ORIGINAL_NAME)==ORIGINAL_SHA and digest(BASE/'scripts'/CAPTURE_NAME)==CAPTURE_SHA,
          'Different original history or native capture program')
    plan=json.loads(a.plan.read_bytes())
    check(plan['implementations'][ORIGINAL_NAME]==ORIGINAL_SHA,'Different original continuation registration')
    for name,h in plan['implementations'].items():check(digest(BASE/'scripts'/name)==h,'Different source method '+name)
    def signed(q):
        path=BASE/q['path'];check(digest(path)==q['sha256'],'Different registered source '+q['path']);return json.loads(path.read_bytes())
    oldplan=signed(plan['first_phase_plan']);pathplan=signed(dict(path=oldplan['parameters_source'],sha256=oldplan['parameters_source_sha256']))
    source=plan['first_node'];oldscript=plan['implementations']['contact_H060_fixed_from_A_phase_prefix_4f20805d.py']
    check(oldplan['anchor']==pathplan['anchor'] and pathplan['native_registration']==oldplan['anchor']['original_source'] and
          pathplan['sequence_start']=='verified_natural_zero' and pathplan['indices']==list(range(145)) and
          1<=a.through_index<=288 and a.tile_rings>=1 and a.kernel_cache_mib>=0 and a.minutes>0,'Different registered history')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    deadline=time.monotonic()+a.minutes*60
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('Latest actual source node and accepted iterates are retained')
    parent=measured(oldplan['anchor'],a.grid_dir/'measured-sources')
    frame=parent['frame'];A0,W0,H0=(frame[k] for k in ('A','W','H0'))
    fields,old_operator=read_path(oldplan['history'],parent,a.grid_dir/'original')
    zero=original_zero(oldplan['history'],a.grid_dir/'original')
    first=first_node(source,a.grid_dir,oldplan,plan['first_phase_plan']['sha256'],oldscript)
    previous_sha=first['operator_contract']
    check(first['terminal']['origin']['state']==fields['chronological_001']['state'] and
          previous_sha['original_state']==fields['chronological_001']['state'] and
          previous_sha['original_operator']==fields['chronological_001']['old_operator_identity'] and
          previous_sha['history']=='chronological_001' and previous_sha['index']==1 and
          previous_sha['parent_contract']==parent['contract'] and previous_sha['parent_endpoint']==oldplan['anchor']['endpoint_sha256'],
          'First target branch does not descend from the registered natural chronology')
    from contact_source_path_measured_space_4f20805d import native_archive
    native,nx,nd,native_id=native_archive(pathplan['native_registration'],a.grid_dir/'native-cycle')
    cfg=json.loads(DEFAULT.read_bytes());mf=BASE/cfg['frozen_model_manifest']
    check(digest(mf)==cfg['frozen_model_manifest_sha256'],'Different reference geometry')
    manifest=json.loads(mf.read_bytes());model=parent['physics']['model'];geometry=parent['physics']['geometry']
    check(geometry==manifest['source_fields_sha256'] and old_operator['model_sources']==native['model_source_sha256'] and
          all(model.get(k)==h for k,h in old_operator['model_sources'].items()),'Different measured geometry or source coefficient roles')
    for name,h in geometry.items():check(digest(a.cache/name)==h,'Different natural-shell input '+name)
    args=json.loads((BASE/pathplan['algorithm_parameters']).read_bytes())
    check(digest(BASE/pathplan['algorithm_parameters'])==pathplan['algorithm_sha256'] and args['stationarity']==2.e-5 and
          args['adjacent_relative_to_fine']==.02,'Different integration or physical gates')
    if a.resume:
        req=json.loads(a.resume.read_bytes());check(digest(a.resume)==a.resume_sha256,'Different resumed pointer registration')
        rr=json.loads((BASE/req['receipt_path']).read_bytes())
        check(digest(BASE/req['receipt_path'])==req['receipt_sha256'] and rr['source_sha']==req['source_sha'] and rr['case']==req['case']
              and rr['run_id']==str(req['run']) and rr['script_sha256'] in (ORIGINAL_SHA,digest(__file__)) and
              rr['job']['args'][rr['job']['args'].index('--plan-sha256')+1]==a.plan_sha256 and
              rr['outputs']['source_path_progress.json']['sha256']==req['pointer_sha256'],'Different signed partial history')
        recover(a.out,a.grid_dir,req['artifact_id'],req['zip_sha256'],req['pointer_sha256'])
    with tempfile.TemporaryDirectory(prefix='q151-actual-extended-phase-history-') as td:
        before=[Path(k).stem for k in old_operator['model_sources'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen))
        for name,h in model.items():check(digest(frozen/name)==h,'Different actual source file '+name)
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_common_phase_carrier_fields_4f20805d import TiledGeometry,shared_shell
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule,source_comparison
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        from contact_source_material_tangent_reuse_4f20805d import MaterialTangentCache
        from contact_H060_phase_path_transitions_4f20805d import AcceptedHistory,frozen_node,follow
        from contact_H060_phase_path_gradient_4f20805d import correct
        from contact_H060_phase_path_readback_4f20805d import sample,recover_reads
        from contact_stable_chronological_source_select_4f20805d import physical_label
        from contact_held_source_event_continuation_4f20805d import advance,UNASSESSED
        from contact_source_fixed_tile_cache_4f20805d import attach
        check(loaded_sources(frozen,old_operator['model_sources'],(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different active shell source')
        p=argparse.Namespace(**parent['physics']['parameters'])
        check((p.h,p.K,p.M,p.gap,p.end,p.radius,p.gtol)==(.6,12,8,'fixed','free',10.,2.e-5),'Different H060 hand')
        p.contact_radial,p.contact_angular,p.penalty=96,3072,256.
        geom=Q151Geometry.from_cache(a.cache);tiled=TiledGeometry(geom)
        old=FreeShell(a.cache,16,128,24,28,.6,grid_dir=a.grid_dir);old._geom=tiled;old._reference=H0
        sh=shared_shell(old);chart=build(old,sh,tiled,lambda _:guard())
        owner=dict(original_endpoint=oldplan['anchor']['endpoint_sha256'],A=raw(A0),W=raw(W0),H0=raw(H0),
                  grid={k:raw(getattr(old.grid,k)) for k in ('q','u','side','w','y0')},
                  coefficients={k:raw(sh.enrichment_coeff[k]) for k in chart['appended_order']},material_geometry=geometry,
                  plan=plan['first_phase_plan']['sha256'],producer=oldscript)
        check(first['frame']['owner']==owner and (first['folder']/'phase_frame.json').is_file(),'Missing signed expanded source frame')
        A,W,fsha=extended_frame(old,sh,H0,A0,W0,first['folder'],owner,guard)
        check(raw(A)==previous_sha['A'] and raw(W)==previous_sha['W'] and raw(sh._reference)==previous_sha['H0'] and
              fsha==previous_sha['frame_sha256'] and chart['appended_order']==previous_sha['material_phase_names'] and
              W.shape==(4131,4125) and A.shape==(6,4131),'Different true-phase material tangent')
        # This line is reached after all original grid, triangular, A, W, H0, and frame
        # hashes matched the signed #108 owner. Store those native fields for future runs.
        from contact_measured_phase_frame_equivalence_4f20805d import capture
        from threadpoolctl import threadpool_info
        import scipy
        frame_capture={'phase':{'native_coefficients':owner['coefficients']},'source_phase_owner':owner,
                       'first_node':source,'signed_original_frame_sha256':fsha,'native_equilibrium_recomputed':False,
                       'program_sha256':digest(__file__),'source_program_sha256':ORIGINAL_SHA,
                       'capture_program_sha256':CAPTURE_SHA,'dispatch':CPU_DISPATCH,'numpy':np.__version__,
                       'scipy':scipy.__version__,'threadpools':[{k:v.get(k) for k in ('architecture','version','num_threads')}
                                                            for v in threadpool_info()]}
        captured=capture(sh,frame_capture,a.out,guard)
        save(a.out/'source_native_cpu_replay.json',dict(native_capture_manifest_sha256=captured,**frame_capture))
        def signed_W(rows):
            check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2.e-10,'Different physical mean pose')
            return W
        sh.whitener=signed_W
        try:ex=Experiment(sh,None,p)
        finally:del sh.whitener
        ex.constraint_rows=A;ex.W=ex.Wrel=W;ex.source_face_grid=(96,512)
        cp=Contact(sh,96,3072,10.)
        check(np.allclose(cp.rest_centers,old_operator['rest_centers'],atol=2.e-10,rtol=0.) and
              abs(cp.short_axis_skin_width_mm-old_operator['short_axis_skin_width_mm'])<2.e-10,'Different fixed finger centers')
        oldtarget=fields['chronological_001'];first_deg=oldtarget['theta_deg']
        # The original per-field contract also binds the exact angle. Use its identical signed contract for the
        # corresponding five-degree controls. Other nodes share the same physical chart and their actual angles.
        model_sha=sha256(encoded(dict(first_source=source,material=owner,frame=fsha,control_rows=raw(A),
                                       contact_rule=[96,3072,256.],first_created_by=oldscript))).hexdigest()
        first_contract_sha=sha256(json.dumps(previous_sha,sort_keys=True).encode()).hexdigest()
        caches={}
        def rule(order,nt,cap,share,persistent=False):
            st=StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            name='g%dt%d'%(order,nt)
            if persistent:
                caches[name]=attach(st,a.grid_dir,share*a.kernel_cache_mib,dict(model=model_sha,A=raw(A),W=previous_sha['W'],rule=name),guard)
            return (RecordedMaterialRule if persistent else ShellRule)(st,name)
        def probe(key):
            c=args[key];return rule(c['order'],c['angular'],c['cap_panels'],0)
        low=rule(3,256,16,.15,True);high=rule(5,512,32,.85,True)
        def emit(event):
            with (a.out/'phase_direction_events.jsonl').open('a',encoding='utf8') as file:
                file.write(json.dumps(event,separators=(',',':'))+'\n')
        try:
            check(high.stream.rule==old_operator['source_rule'],'Different registered fine-source quadrature')
            high.stream=MaterialTangentCache(ShoulderMomentTangent(high.stream,emit),capacity=1)
            hs=AcceptedHistory(a.out,model_sha,a.plan_sha256);hs.attach((low,high))
            recover_reads(hs,a.grid_dir,req if a.resume else None)
            controls={}
            def ctrl(deg):
                rad=float(np.deg2rad(deg));key=rad.hex()
                if key in controls:return controls[key]
                context=first_contract_sha if rad==float(np.deg2rad(first_deg)) else model_sha
                c=LoadedControl(sh,ex,cp,W,p,rad,context);c.refine_contact_switch=True
                def solve(mixed,fine,x,d,keep,check_time):
                    initial=c.read(fine,x,d);z,e,v=correct(c,fine,x,d,initial,keep,emit,check_time)
                    m=c.read(mixed,z,e)[2]
                    return z,e,dict(initial_fine=initial[2],final_fine=v[2],mixed_same_final_field=dict(
                        projected_inf=m['projected_inf'],projected_l2=m['projected_l2'],proper_pose=m['proper_pose'],
                        stationary=c.allowed(m),physics=source_comparison(m,v[2])))
                c.solve_candidate=solve;controls[key]=c
                return c
            physical0=FreeShell(a.cache,16,128,12,8,.6,grid_dir=a.grid_dir);physical0._geom=tiled
            nmode=len(physical0.basis.m)
            check(np.array_equal(physical0.basis.m,old.basis.m[:nmode]) and physical0.enrichment==old.enrichment and
                  len(old.enrichment)==15 and list(sh.enrichment[:15])==list(old.enrichment),
                  'Different native material coordinates for the alternate starts')
            reg=np.arange(old.basis.size).reshape(old.basis.shape)
            idx=np.r_[reg[:nmode,:12,:].ravel(),np.arange(old.basis.size,old.size)]
            from contact_F15_nested_ritz_4f20805d import audit_field
            check(len(idx)==627 and len(set(idx.tolist()))==627,'Different native embedding')
            field_check=audit_field(physical0,old,nx[6],idx)
            native_A=physical0.frame(((physical0.grid.d<=.1*D)&(physical0.grid.side>0))[:,None])
            check(max(np.linalg.norm(A[:,idx]-native_A,axis=1)/np.linalg.norm(native_A,axis=1))<2.e-10,
                  'Native alternative changed the constrained physical patch')
            def native_seed(i):
                v=np.zeros(4131);v[idx]=nx[i];d=nd[i].copy();r=native['states'][i]
                check(not np.any(d),'Original fixed travel changed')
                return v,d,dict(index=i,theta_deg=r['theta_deg'],direction=r['direction'],raw_x_sha256=raw(nx[i]),
                                raw_d_sha256=raw(d),archive=native_id['zip'])
            terms=first['terms'];gx=first['x'];gd=first['d'];t=first['terminal'];ob=t['final']
            details=lambda z:{k:z[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
            high.bind_signed(gx,1000*ob['shell_J'],terms['shell_gradient'],details(ob))
            c=ctrl(first_deg);_,g1,found=c.read(high,gx,gd)
            _,gc,gtravel,_,_=cp.value(gx,c.theta,gd,p.penalty)
            check(c.operator_identity==ob['operator_identity'] and c.allowed(found) and
                  np.allclose(g1,terms['projected_total'],rtol=2.e-7,atol=2.e-8) and
                  np.allclose(gc,terms['contact_gradient'],rtol=2.e-7,atol=2.e-8) and
                  np.allclose(gtravel,terms['contact_travel_gradient'],rtol=2.e-7,atol=2.e-8) and
                  abs(found['total_potential_J']-ob['total_potential_J'])<2.e-10 and
                  abs(found['drive_torque_Nm']-ob['drive_torque_Nm'])<2.e-8 and abs(found['amplitude_ratio']-ob['amplitude_ratio'])<2.e-10,
                  'Different accepted source field at the first real control')
            z=np.zeros(sh.size);d0=np.zeros(2)
            # At reference shape every strain and bending mismatch vanishes on both rules. Only hand terms change with the angle.
            for r in (high,low):r.bind_signed(z,0.,np.zeros_like(z),details(zero))
            z0=ctrl(0.);natural=z0.read(high,z,d0)[2]
            check(z0.allowed(natural) and natural['total_potential_J']<=2.e-12 and max(abs(np.array(natural['finger_N'])))<2.e-8,
                  'Natural configuration changed at zero hand rotation')
            zero_at_five=c.read(high,z,d0)[2];coarse=first['screens']['chronological_001']['same_physical_field']
            check(oldtarget['selected_seed']=='source_predecessor' and
                  coarse['x_sha256']==raw(np.r_[oldtarget['x'],np.zeros(12)]) and coarse['d_sha256']==raw(gd) and
                  coarse['total_potential_J']<=zero_at_five['total_potential_J']+2.e-10 and
                  ob['total_potential_J']<=coarse['total_potential_J']+2.e-10,
                  'The registered multilevel predictor did not continue downhill at the actual first control')
            natural_previous=(z,d0,dict(theta_deg=0.,actual=natural,endpoint='natural:'+raw(z)+':'+raw(d0)))
            zero_state=frozen_node(hs,0,natural_previous,native_seed(0),z0,z,d0,natural,
                  dict(method='verified stress-free reference; complete spectrum unmeasured',classification=UNASSESSED),
                  dict(method='Reference geometry with zero membrane, bending and fixed-hand energy; the new 12 directional derivatives vanish at zero strain.'))
            spec=first['spectrum'];classification=physical_label(spec)
            proof=dict(method='identical signed physical state and operator',previous=dict(classification=classification,
                     original_classification=spec['classification'],dimension=spec['dimension'],lambda_min=spec['active_side_lowest'],
                     tolerance=spec['tolerance'],operator_identity=c.operator_identity,x_sha256=raw(gx),d_sha256=raw(gd),
                     source_spectrum_sha256=t['spectrum_sha256']))
            frozen_node(hs,1,zero_state,native_seed(1),c,gx,gd,ob,proof,dict(
                 method='The actual zero state continued to five degrees in the retained subspace, then the same five-degree hand was relaxed in all 4125 directions.',
                 parent_seed_x=coarse['x_sha256'],zero_at_actual_5_deg_J=zero_at_five['total_potential_J'],
                 embedded_five_J=coarse['total_potential_J'],final_five_J=ob['total_potential_J'],parent=source),publish=False)
            put(a.out/'phase_history_start.json',encoded(dict(source=source,reference_model=model_sha,source_faces=t.get('face'),
                first_terminal=t['final'],first_spectrum=t['spectrum_head'],independent_source=t['source_axes'],
                zero_at_first_control=zero_at_five,first_multilevel_predictor=coarse,native_embedding=field_check)))
            if '1' not in hs.doc['nodes']:
                key=(c.operator_identity,raw(gx),raw(gd));known={key:proof['previous']}
                x1,d1,r1=advance(c,low,high,zero_state,native_seed(1),first_deg,1,plan['events'].get('1',[]),known,
                        hs.record,guard,hs.candidates(1),hs.finish,stability_events=lambda *a:['actual enriched first control'],
                        gradient_trials=8)
                if not r1['stationary_on_fine_rule']:
                    put(a.out/'source_unresolved_001.json',encoded(r1));return 2
                r1['multilevel_parent']=dict(actual_5deg=source,original_operator=oldtarget['old_operator_identity'],
                      original_x=raw(oldtarget['x']),natural_at_five=zero_at_five['total_potential_J'],
                      embedded_J=coarse['total_potential_J'],enriched_J=ob['total_potential_J'])
                hs.node(r1)
            start=hs.restore(1)
            if start[2]['selected_spectrum_classification']=='resolved_negative':
                put(a.out/'source_unresolved_001.json',encoded(start[2]));return 2
            def other(j):
                key='chronological_002' if j==2 else 'independent_out30' if j==6 else None
                if key is None:return None
                scr=first['screens'][key]
                if key=='independent_out30':fx,fd=parent['x'],parent['d']
                else:fx,fd=fields[key]['x'],fields[key]['d']
                check(scr['same_physical_field']['x_sha256']==raw(np.r_[fx,np.zeros(12)]) and
                      scr['same_physical_field']['d_sha256']==raw(fd),'Different registered same-control source')
                return np.r_[fx,np.zeros(12)],fd,scr['same_physical_field'],dict(original=key,signed_summary=source['summary_sha256'])
            twice=native['states']+native['states'][1:]
            def measure(indices):return sample(hs,indices,sh,ex,cp,ctrl,twice,probe,guard)
            def release_at(i):
                from contact_source_cycle_closure_4f20805d import select_releases
                from contact_source_releases_measured_4f20805d import process
                reasons,complete,aliases=select_releases(hs,sh,cp)
                put(a.out/'phase_release_candidates.json',encoded(dict(latest_available_index=max(map(int,hs.doc['nodes'])),
                    physical_model=model_sha,first_loading_cycle_complete=complete,parents={
                    k:dict(reasons=v,node=hs.doc['nodes'][str(k)],endpoint=hs.restore(k)[2]['endpoint'],
                        requested_hands=['waist','polar']) for k,v in reasons.items()},aliases=aliases)))
                if a.release_action=='register':return None
                result=process(hs,sh,ex,cp,p,model_sha,low,high,probe,guard)
                count=sum(s['complete'] for s in result['states'])
                put(a.out/'phase_release_status.json',encoded(dict(last_temporal_milestone=i,complete=count,available=len(result['states']))))
                return count==len(result['states'])
            if a.release_action=='only':
                check(a.resume and hs.doc['nodes'],'Expected an actual signed history for release-only execution')
                return 0 if release_at(max(map(int,hs.doc['nodes']))) else 2
            summary=follow(hs,ctrl,low,high,native,native_seed,other,start,guard,a.through_index,plan['events'],measure,release_at)
            if summary['stage'] not in ('requested actual chronological states complete','first actual cycle closed at arithmetic resolution'):return 2
            pending=summary.get('last_release_milestone',{}).get('all_due_processes_finished')
            return 2 if pending is False else 0
        finally:
            put(a.out/'phase_sample_cache_stats.json',encoded(caches));low.stream.close();high.stream.close()


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('out','grid-dir','cache','plan'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--through-index',type=int,required=True)
    p.add_argument('--resume',type=Path);p.add_argument('--resume-sha256')
    p.add_argument('--release-action',choices=('run','register','only'),default='run')
    p.add_argument('--minutes',type=float,default=270.);p.add_argument('--tile-rings',type=int,default=4)
    p.add_argument('--kernel-cache-mib',type=float,default=7500.);a=p.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):p.error('Incomplete partial archive registration')
    try:sys.exit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc)[:500],traceback=traceback.format_exc()[-2500:]))
        raise
