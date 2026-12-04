"""Find the first measured downhill phase basin on the signed polar-released H.2 return-zero field."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different polar release registration')
    q=json.loads(a.plan.read_bytes());parent=q['anchor']
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    until=time.monotonic()+a.minutes*60
    def guard():
        if time.monotonic()>=until:raise TimeoutError('Material phase scan reached its time budget')
    manifest=BASE/json.loads(DEFAULT.read_bytes())['frozen_model_manifest']
    check(digest(manifest)==json.loads(DEFAULT.read_bytes())['frozen_model_manifest_sha256'],'Different original shell manifest')
    decl=json.loads(manifest.read_bytes())
    rr,pack=archive(parent,a.grid_dir/'released-parent')
    with pack as z:
        nr=json.loads(member(z,rr,'nested_release_summary.json'));r=nr['releases']['polar']
        test=json.loads(member(z,rr,'released_K16_actual_slide.json'))
        step=json.loads(member(z,rr,q['progress_member']))
        state=raw_arrays(z,rr,q['state_member']);x,extra=state['x'],state['extra']
        owner=step['attempts'][step['chosen']]
        check(rr['script_sha256']==parent['producer_sha256'] and all(rr['outputs'][k]['sha256']==h for k,h in q['signed_outputs'].items())
              and nr['completed'] and r['stage']=='complete' and nr['new_polar_material_phase_sha256']==q['signed_outputs']['released_K16_actual_slide.json']
              and step['origin']==r['source'] and step['complete'] and step['stationary'] and step['observed']==r['actual']
              and owner['state']==r['final_state']==Path(q['state_member']).name,'Wrong actual polar-released endpoint')
        check(r['source']['parent_index']==144 and r['source']['release']=='polar' and r['source']['theta_deg']==0
              and test['K']==16 and x.shape==(831,) and extra.shape==(6,) and raw(x)==owner['x_sha256']==test['x_sha256']==r['actual']['x_sha256']
              and raw(extra)==owner['extra_sha256']==test['extra_sha256']==r['actual']['extra_sha256'] and r['full_dimension']==831
              and test['derivative_resolution']['potential_J']['decreasing_side']=='negative phase','Wrong physical seed or descending side')
    check(rr['source_fields_sha256']==decl['source_fields_sha256'],'Different four shell geometry inputs')
    for name,h in rr['source_fields_sha256'].items():check(digest(a.cache/name)==h,'Different material source '+name)
    result=dict(schema='q151-released-H020-K16-downhill-phase-seed-v1',stage='signed actual field',
                old_release=parent,original_x_sha256=raw(x),original_free_pose_sha256=raw(extra),
                producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,original_phase_derivative=test['derivative_resolution']['potential_J'],
                old_pose_extra=extra.tolist(),new_free_equilibria=0)
    def flush():save(a.out/'downhill_phase_seed.json',result)
    flush()
    with tempfile.TemporaryDirectory(prefix='q151-material-slide-') as work:
        before=[Path(k).stem for k in q['model_sha256'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(work),decl);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Contact
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_released_cyclic_phase_potential_4f20805d import shell_scan,pad_scan,point_pad,align_seed,registered_harmonics
        check(digest(shell_scan.__code__.co_filename)==q['cyclic_reader_sha256'],'Different phase integration')
        check(loaded_sources(frozen,q['model_sha256'],(FreeShell,Contact,Q151Geometry),before)['actual_files_match_signed'],
              'Different imported physical model')
        geom=Q151Geometry.from_cache(a.cache);sh=FreeShell(a.cache,16,128,16,8,.2,grid_dir=a.grid_dir);sh._geom=geom
        check(sh.size==len(x),'The source coordinates changed')
        cp=Contact(sh,48,1536,10.)
        check(np.allclose(cp.rest_centers,test['finger_and_gauge']['fixed_world_centers_mm'],rtol=0,atol=1.e-9),
              'Different actual world finger centers')
        def rule(order,cap,cache):
            return StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',512,None,cap,order,
                                 a.grid_dir,cache,4,guard)
        pads,active=pad_scan(sh,cp,x,extra,guard)
        primary=rule(5,32,a.kernel_cache_mib)
        try:
            S=shell_scan(primary,x)
            energies=S.sum(axis=2)+pads[None,:]
            replay=0.
            for nrule,tag in enumerate(('g5t512','g5t256')):
                for r0 in test['data'][tag]['rows']:
                    j=r0['step_in_512']%512
                    current=[S[nrule,j,0],S[nrule,j,1],pads[j],energies[nrule,j]]
                    previous=[r0[k] for k in ('membrane_J','bending_J','contact_J','potential_J')]
                    replay=max(replay,float(np.max(np.abs(np.asarray(previous)-current))))
            check(replay<=1.e-11,'Cyclic sums changed measured source energies')
            harmonics=registered_harmonics(sh,x)
            reference=np.array([r['actual']['projected_C_mm'],r['actual']['projected_S_mm']])
            check(np.allclose(harmonics[0],reference,atol=1.e-7,rtol=1.e-8),'Different registered native material harmonics at zero shift')
            rho=np.hypot(harmonics[:,0],harmonics[:,1])
            path=a.out/'all_512_material_shifts.csv'
            with path.open('w',newline='') as fp:
                csvout=csv.writer(fp)
                csvout.writerow(('signed_512_step','phase_deg','material_c_mm','material_s_mm','amplitude_mm','amplitude_ratio',
                                 'membrane_J','bending_J','two_pad_J','total_J','plus_active_nodes','minus_active_nodes'))
                for j in range(-256,256):
                    k=j%512
                    values=[j*360/512,*harmonics[k],rho[k],rho[k]/abs(sh.natural_C),S[0,k,0],S[0,k,1],pads[k],energies[0,k]]
                    csvout.writerow((j,*[format(t,'.12g') for t in values],*active[k]))
            result['complete_phase_curve']=dict(path=path.name,sha256=digest(path),bytes=path.stat().st_size,rows=512,
                        harmonic_definition='Original two near-equatorial material rings in the upper-registered body frame. c and s are signed Fourier components in mm, the nonnegative amplitude equals hypot(c,s).')
            n=min(i for i in range(1,513) if energies[0,(-i-1)%512]>energies[0,(-i)%512]+max(8*replay,1.e-13))
            target=min(range(n+1),key=lambda i:energies[0,(-i)%512])
            step=-target
            check(step<0 and energies[0,step%512]<energies[0,0]-max(8*replay,1.e-13),'No resolved measured decrease')
            neighbors=sorted(set([step-2,step-1,step,step+1,step+2,0]))
            def row(j,level=0):
                k=j%512
                return dict(step=j,angle_deg=j*360/512,membrane_J=float(S[level,k,0]),bending_J=float(S[level,k,1]),
                            contact_J=float(pads[k]),total_J=float(energies[level,k]),active_nodes=active[k].tolist(),
                            c_mm=float(harmonics[k,0]),s_mm=float(harmonics[k,1]),amplitude_mm=float(rho[k]),amplitude_ratio=float(rho[k]/abs(sh.natural_C)))
            result.update(stage='first descending phase basin found',signed_seven_offsets_max_energy_delta_J=replay,
                          downhill_path=[row(-i) for i in range(n+2)],candidate=row(step),neighbors=[row(i) for i in neighbors],
                          first_uphill_step=-(n+1),candidate_minus_zero_J=float(energies[0,step%512]-energies[0,0]),
                          step_half_check=dict(one_node_minimum_step=step,two_node_minimum_step=-min(range(0,n+2,2),key=lambda i:energies[0,(-i)%512])))
            flush()
            directly=shell_scan(primary,x,neighbors)
            for k,j in enumerate(neighbors):
                check(np.allclose(directly[:,k,:],S[:,j%512,:],rtol=1.e-8,atol=2.e-12),'New phase candidate failed direct Koiter evaluation')
        finally:primary.close()
        mixed=rule(3,16,0)
        try:coarse=shell_scan(mixed,x,neighbors)
        finally:mixed.close()
        m=neighbors.index(step);k0=neighbors.index(0)
        candidate_at_rules={}
        for label,vals,ii in [('g5t512',directly,0),('g5t256',directly,1),('g3t512',coarse,0),('g3t256',coarse,1)]:
            items=[dict(step=j,membrane_J=float(vals[ii,k,0]),bending_J=float(vals[ii,k,1]),contact_J=float(pads[j%512]),
                        total_J=float(vals[ii,k].sum()+pads[j%512])) for k,j in enumerate(neighbors)]
            candidate_at_rules[label]=dict(rows=items,chosen_minus_zero_J=items[m]['total_J']-items[k0]['total_J'])
        finger=point_pad(sh,cp,x,extra,step,guard)
        check(np.isclose(sum(v['contact_J'] for v in finger),pads[step%512],rtol=2.e-7,atol=1.e-12)
              and np.array_equal([v['active_nodes'] for v in finger],active[step%512]),'Direct two-pad source disagrees at actual seed')
        result.update(stage='complete one-dimensional trial seed',direct_rules=candidate_at_rules,
                      candidate_fingers=finger,seed=align_seed(sh,x,extra,step),fixed_world_sphere_centers_mm=cp.rest_centers.tolist(),
                      interval_criterion='First increase on the discrete sequence of negative material shifts, above measured replays and numerical subtraction.',
                      physical_scope='The world surface is unchanged by material relabeling before any subsequent relaxation. The seed is specified by the archived x, actual shift and registered free pose. Only this one-dimensional path has been minimized.')
        flush()
    return 0


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--minutes',type=float,default=265.)
    ap.add_argument('--kernel-cache-mib',type=float,default=3500.)
    ap.add_argument('--plan-sha256',required=True)
    args=ap.parse_args()
    try:raise SystemExit(run(args))
    except Exception as exc:
        args.out.mkdir(exist_ok=True,parents=True)
        save(args.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
