"""Read the three mapped fields of the measured H060 soft return-90 polar release."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from time import monotonic
import traceback
from types import SimpleNamespace

import contact_H060_softfree_270_exact_original_pad_runtime_4f20805d as profiles


def execute(a, reg):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import BASE, DEFAULT, check, digest, raw, save
    from contact_source_path_inputs_4f20805d import archive, member, raw_arrays
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_H060_soft_sync_return90_fine_pads_and_halfturn_4f20805d import endpoint
    from contact_H060_captured_phase_free_parent_4f20805d import parent as free_capture, install as install_free
    import contact_sync_budget_captured_state_4f20805d as sync_capture
    from contact_resume_4f20805d import freeze
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    for k,v in reg['implementations'].items():
        check(digest(BASE/'scripts'/k)==v,'Different physical implementation '+k)
    def registration(path,expected):
        file=BASE/path
        check(digest(file)==expected,'Different input registration '+path)
        return json.loads(file.read_bytes())
    pair=registration(reg['pair_registration'],reg['pair_registration_sha256'])
    cr=registration(pair['synchronous_solver_registration'],pair['synchronous_solver_registration_sha256'])
    free=free_capture(pair['free_coarse'],a.grid_dir/'free-chart')
    sync=sync_capture.read(cr,a.grid_dir/'sync-chart')
    check(free['geometry']==sync['geometry']==pair['physical_geometry'] and
          all(digest(a.cache/k)==v for k,v in free['geometry'].items()),'Different four material inputs')
    ff=endpoint(pair['free_fine'],a.grid_dir/'free-held',(54,270.,'increasing',635))
    ss=endpoint(reg['held'],a.grid_dir/'sync-held',(126,90.,'decreasing',634))
    check(np.array_equal(ff['x'],ss['x']) and np.array_equal(ff['d'][::-1],ss['d']) and
          ff['contract']['new_reference_weight_hashes']==pair['fine_weights'] and
          ss['contract']['weights']==reg['fine_weights'] and
          [i for i,(f,s) in enumerate(zip(pair['fine_weights'],reg['fine_weights'])) if f!=s]==[0] and
          ff['contract']['centers']==ss['contract']['centers']==pair['centers_sha256'] and
          ff['contract']['spring_k']==ss['contract']['spring_k']==1. and
          ff['contract']['penalty']==ss['contract']['penalty']==128.,'Different independently achieved held parents')
    rf=free['frame']
    # The measured synchronous frame contains its own six-row released basis as well as its seven-row held frame.
    r,z=branch_archive(cr['anchor'],a.grid_dir/'sync-chart')
    with z:
        name='frame.json'
        frm=json.loads(member(z,r,name))
        check(r['outputs'][name]['sha256']==cr['anchor']['members'][name]==reg['sync_frame_sha256'],'Different released frame source')
        for k,shape in (('A_free',(6,639)),('W_free',(639,633))):
            spec=frm['arrays'][k];v=raw_arrays(z,r,spec['path'])['values']
            check(v.shape==shape and r['outputs'][spec['path']]['sha256']==spec['npz_sha256']
                  and raw(v)==spec['raw_sha256']==reg['sync_free_rows_and_columns'][k]
                  and np.array_equal(v,rf[k]),'Different independently stored polar-release coordinates '+k)
            sync['frame'][k]=v
    check(raw(rf['H0'])==raw(sync['frame']['H0']) and raw(sync['frame']['A_sync'])==ss['contract']['A'] and
          raw(sync['frame']['W_sync'])==ss['contract']['W'] and
          raw(sync['frame']['A_free'])==ff['contract']['A'] and raw(sync['frame']['W_free'])==ff['contract']['W'],
          'Different released natural metric or held frame')
    rr,pack=archive(reg['released_free'],a.grid_dir/'released-free')
    with pack:
        for k,v in reg['released_free']['members'].items():
            check(rr['outputs'][k]['sha256']==v,'Different free-release member '+k)
        src=json.loads(member(pack,rr,'releases.json'))
        prefix='release_source/054-polar/'
        trajectory=json.loads(member(pack,rr,prefix+'progress.json'))
        check(rr['script_sha256']==src['producer']==reg['released_free']['producer_sha256'] and
              src['parent']==ff['term']['endpoint_sha256']==trajectory['origin']['parent_endpoint'] and
              src['releases']['polar']['complete'] and trajectory['complete'] and
              trajectory['chosen']=='negative_0_+1' and list(sorted(trajectory['attempts']))==
              ['from_loaded','negative_0_+1','negative_0_-1'],'Different source release and candidate set')
        states={}
        for label,attempt in trajectory['attempts'].items():
            xfile=attempt['state'];d=raw_arrays(pack,rr,prefix+xfile)
            check(rr['outputs'][prefix+xfile]['sha256']==xfile[:-4] and
                  raw(d['x'])==attempt['x_sha256'] and raw(d['extra'])==attempt['extra_sha256']
                  and d['x'].shape==(639,) and d['extra'].shape==(8,),'Different source position or pose')
            states[label]=(d['x'],d['extra'])
        a0=trajectory['attempts']['from_loaded'];mfile=a0['lowest_mode']
        v=raw_arrays(pack,rr,prefix+mfile)['mode']
        check(rr['outputs'][prefix+mfile]['sha256']==mfile[:-4] and v.shape==(641,) and
              abs(np.linalg.norm(v)-1.)<1e-8 and a0['spectrum']['dimension']==641 and
              a0['spectrum']['smallest']<0,'Different compressed-state physical mode')
    rn,pack=archive(pair['sync_native'],a.grid_dir/'native-cycle')
    with pack:
        check(rn['outputs']['cycle.json']['sha256']==pair['sync_native_cycle_sha256'],'Different source controls')
        cy=json.loads(member(pack,rn,'cycle.json'))
    p=argparse.Namespace(**cy['parameters'])
    check((p.h,p.K,p.M,p.end,p.gap,p.finger_stiffness,p.penalty,p.radius,p.gtol,p.hessian_step)==
          (.6,12,8,'sync','compliant',1.,128.,10.,2e-5,2e-5),'Different control and contact law')
    model=cy['model_source_sha256']; fr=json.loads(DEFAULT.read_bytes()); mf=BASE/fr['frozen_model_manifest']
    check(digest(mf)==fr['frozen_model_manifest_sha256'] and
          model==trajectory['origin']['physical']['model'],'Different frozen model')
    limit=monotonic()+60*a.minutes
    def guard():
        if monotonic()>=limit:raise TimeoutError('Saved material-tile prefix and contact comparisons retained')
    with tempfile.TemporaryDirectory(prefix='q151-h6-polar-map-') as td:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),json.loads(mf.read_bytes()));sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from q151_ritz import D,L
        from contact_waist_4f20805d import SIGNS,rotate_z
        from scipy.spatial.transform import Rotation
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_loaded_tangent_4f20805d import signature
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule
        from contact_source_release_measured_control_4f20805d import ReleaseControl
        from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import shells
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different mechanics in memory')
        geom=Q151Geometry.from_cache(a.cache)
        def control(env,field,par,theta,install,folder,physical):
            sh=install(a.cache,a.grid_dir/folder,env,geom);f=env['frame']
            top,lower=[sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side==side))[:,None]) for side in (1,-1)]
            A6,W6=f['A_free'],f['W_free']; actual=top
            A,W=A6,W6
            if par.end=='sync': A,W=f['A_sync'],f['W_sync'];actual=np.vstack((top,lower[-1]))
            check(np.max(np.linalg.norm(actual-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10 and
                  np.max(np.linalg.norm(top-A6,axis=1)/np.linalg.norm(A6,axis=1))<2e-10 and
                  np.max(np.abs((A6/np.linalg.norm(A6,axis=1)[:,None])@W6))<1e-7,'Different physical pose rows')
            def whitener(rows):
                if rows.shape==A.shape and np.allclose(rows,actual,rtol=1.e-12,atol=1.e-12):return W
                check(rows.shape==A6.shape and np.allclose(rows,top,rtol=1.e-12,atol=1.e-12),'Different released pose gauge')
                return W6
            cp=Contact(sh,96,3072,par.radius)
            check(raw(cp.rest_centers)==pair['centers_sha256'] and
                  [raw(b.weights) for b in cp.bands]==(reg['fine_weights'] if par.end=='sync' else pair['fine_weights']),'Different actual fingertip geometry')
            sh.whitener=whitener
            try:ex=Experiment(sh,cp,par)
            finally:del sh.whitener
            ex.W=W;ex.Wrel=W6;ex.constraint_rows=A
            ctrl=ReleaseControl(sh,ex,cp,par,np.deg2rad(theta),physical,'polar',W6,A6)
            # Check the archived held material forces and the two fingers before either polar pose is released.
            sg=field['gradients']
            _,cg,gd,_,_=cp.value(field['x'],ctrl.theta,field['d'],par.penalty)
            g=np.r_[W.T@(sg['shell_gradient']+cg),gd+par.finger_stiffness*field['d']]
            check(np.allclose(cg,sg['contact_gradient'],rtol=2e-7,atol=2e-8) and
                  np.allclose(gd,sg['contact_travel_gradient'],rtol=2e-7,atol=2e-8) and
                  np.allclose(g,sg['projected_total'],rtol=2e-7,atol=2e-8) and np.max(abs(g))<=par.gtol,
                  'Different independently held state before release')
            return ctrl
        Q=np.array([-1.,-1.,1.])
        def map_tail(e):return np.r_[e[:2][::-1],Q*e[2:5],Q*e[5:8]]
        # x, the six released gauge rows and all 633 shape columns have their own verified correspondence.
        # World spin and translation take an axial-vector and vector half-turn respectively.
        mode=np.r_[v[:633],map_tail(v[633:])]
        source_physical=trajectory['origin']['physical']
        pf=argparse.Namespace(**vars(p));pf.end='free'
        original=control(free,ff,pf,270.,install_free,'actual-free-native',source_physical)
        check(original.operator_identity==trajectory['origin']['operator'],'Different exact source polar operator')
        def outer_gap(ctrl,x,e,jets=None):
            sh=ctrl.shell;band=ctrl.cp.bands[0]
            qmax=min(L,np.ceil(.30*sh.grid.nr/L)*L/sh.grid.nr)
            use=~((band.dq<0)&(band.q<qmax))
            # Every off-waist native row is checked on both owners, including zero weights.
            # The omitted near rows carry exactly zero weight on this band by its production definition.
            check(not np.any(band.weights[~use]),'Different native outer support')
            if jets is None:jets=sh.jets(x)
            normal=np.cross(jets[1,use],jets[2,use])
            normal/=np.maximum(np.linalg.norm(normal,axis=-1,keepdims=True),1.e-16)
            skin=jets[0,use]+(sh.h/2)*band.sign[use,:,None]*normal
            fingers,rot,translation=ctrl.split(e)
            spin=Rotation.from_rotvec(rot).as_matrix()@rotate_z(np.eye(3),ctrl.theta).T
            ctr=ctrl.cp.rest_centers.copy();ctr[:,1]+=SIGNS*fingers
            body=(ctr-translation)@spin
            gaps=[float(np.min(np.linalg.norm(skin-center,axis=-1))-ctrl.cp.radius) for center in body]
            return dict(minimum_gap_mm=gaps,all_off_waist_nodes=skin.shape[0]*skin.shape[1],
                        material_rows=raw(use),q=raw(band.q),u=raw(band.u),side=raw(band.side),
                        weights=raw(band.weights),strictly_open=bool(min(gaps)>1.e-7))
        source_gap={'held':outer_gap(original,ff['x'],original.initial(ff['d']))}
        source_data={}
        for name,(x,e) in states.items():
            act,meta=original.active(x,e,1.e-8)
            _,_,hand=original.contact(x,e)
            check(np.allclose(hand['finger_N'],trajectory['attempts'][name]['final']['finger_N'],rtol=2.e-7,atol=2.e-8),
                  'Different source hand forces at the stored polar pose')
            jets=original.shell.jets(x)
            source_data[name]=(jets,act,meta,hand)
            source_gap[name]=outer_gap(original,x,e,jets)
        ox,oe=states['from_loaded']
        for i,step in enumerate((p.hessian_step,p.hessian_step/2)):
            for sign in (1,-1):
                xx,ee=original.trial(ox,oe,sign*step*v)
                source_gap[f'probe_{i}_{sign}']=outer_gap(original,xx,ee)
        del original
        syn_phys=dict(parent=ss['term']['endpoint_sha256'],held_operator=ss['term']['final']['operator_identity'],
                      frame=ss['contract']['W'],A=ss['contract']['A'],H0=ss['contract']['H0'],
                      geometry=pair['physical_geometry'],rule='g5t512',model=model)
        target=control(sync,ss,p,90.,sync_capture.install,'actual-sync-native',syn_phys)
        steps=(p.hessian_step,p.hessian_step/2)
        labels=list(states);mapped=[(states[k][0],map_tail(states[k][1])) for k in labels]
        x0,e0=mapped[labels.index('from_loaded')]
        probes=[target.trial(x0,e0,sign*step*mode) for step in steps for sign in (1.,-1.)]
        target_gap={'held':outer_gap(target,ss['x'],target.initial(ss['d']))}
        for key,(xx,ee) in zip(labels,mapped):
            target_gap[key]=outer_gap(target,xx,ee)
        for k,(xx,ee) in enumerate(probes):
            target_gap[f'probe_{k//2}_{1 if k%2==0 else -1}']=outer_gap(target,xx,ee)
        same_outer_nodes=all(
            all(s[key]==target_gap[name][key] for key in ('all_off_waist_nodes','material_rows','q','u','side'))
            for name,s in source_gap.items())
        open_both=all(row['strictly_open'] for owner in (source_gap,target_gap) for row in owner.values())
        outer=dict(source=source_gap,target=target_gap,same_outer_nodes=same_outer_nodes,
                   all_checked_positions_open=open_both,other_24_weight_arrays_identical=True)
        save(a.out/'both_native_outer_bands.json',outer)
        if not (same_outer_nodes and open_both):
            save(a.out/'mapped_polar_release.json',dict(stage='outer-band equivalence unresolved',outer=outer))
            return 2
        # Equivalent x values are integrated once even when only the world pose differs.
        points=mapped+probes
        unique={raw(x):x for x,e in points}
        stream=StreamedShell(target.shell,SimpleNamespace(geometry=geom),None,'source',512,None,32,5,
                             a.grid_dir,0.,a.tile_rings,guard)
        high=ShellRule(stream,'g5t512')
        owner=dict(operator=target.operator_identity,registration=a.registration_sha256,producer=digest(__file__),
                   source_release=trajectory['origin']['operator'],field=[raw(x) for x in unique.values()])
        try:
            valid,bank=shells(high,list(unique.values()),owner,a.out/'source_accumulation.npz',guard)
            check(all(valid),'Degenerate mapped shell field')
            vals=[target.read(high,x,e) for x,e in points]
            check(high.traversals==0,'Different source bank or unregistered material point')
            out=dict(source_run=reg['released_free'],target_held=reg['held'],source_held=pair['free_fine'],
                     operator=target.operator_identity,source_operator=trajectory['origin']['operator'],source_bank=bank,
                     shape_coordinates=633,independent_springs=2,world_pose_coordinates=6,states={},
                     native_outer_band_check=outer,source_chosen=trajectory['chosen'],scope='Readback of the mapped compressed state and both observed descent endpoints.')
            for i,k in enumerate(labels):
                x,e=mapped[i];old=trajectory['attempts'][k]['final'];ob=vals[i][2]
                jets,act,meta,hands=source_data[k]
                diff=jets-target.shell.jets(x);wt=target.shell.weights/target.shell.area
                six=np.sqrt(np.einsum('ru,jruc,jruc->j',wt,diff,diff))
                active,own=target.active(x,e,1.e-8);swapped={(1-j[0],*j[1:]) for j in act}
                row=dict(source_x=raw(x),target_x=ob['x_sha256'],source_extra=raw(states[k][1]),mapped_extra=raw(e),
                         source_pose_translation_mm=states[k][1][-3:].tolist(),mapped_pose_translation_mm=e[-3:].tolist(),
                         material_six_jet_rms=six.tolist(),material_six_jet_max=np.max(np.linalg.norm(diff,axis=-1),axis=(1,2)).tolist(),
                         source_active=signature(act),swapped_active=signature(swapped),mapped_active=signature(active),
                         active_symmetric_difference=len(swapped^active),active_nodes=len(active),
                         source_minimum_gap_band=meta,mapped_minimum_gap_band=own,
                         energy_difference_J=ob['total_potential_J']-old['total_potential_J'],
                         opening_force_difference_N=(np.asarray(ob['finger_N'])-np.asarray(old['finger_N'])[::-1]).tolist(),
                         source_projected_inf=old['projected_inf'],mapped_observed=ob,allowed=target.allowed(ob))
                scale=np.max(np.linalg.norm(jets,axis=-1),axis=(1,2))
                row['replayed']=bool(np.all(np.asarray(row['material_six_jet_max'])<=2e-8+2e-7*scale) and
                                     np.allclose(ob['finger_N'],old['finger_N'][::-1],rtol=2.e-7,atol=2.e-8) and
                                     abs(row['energy_difference_J'])<2e-10 and swapped==active and row['allowed'])
                out['states'][k]=row
            base,_=target.active(x0,e0,1.e-8);checks=[]
            for i,step in enumerate(steps):
                j=len(labels)+2*i
                action=(vals[j][1]-vals[j+1][1])/(2*step)
                pa,_=target.active(*points[j],0.);ma,_=target.active(*points[j+1],0.)
                value=float(mode@action)
                checks.append(dict(step=step,rayleigh=value,source_rayleigh=a0['spectrum']['mode_checks'][i]['rayleigh'],
                                   eigen_residual=float(np.linalg.norm(action-value*mode)),
                                   active_nodes_changed=len(pa^base)+len(ma^base)))
            tol=a0['spectrum']['tolerance']
            out['compressed_negative_direction']=dict(mode_source=mfile,source_tolerance=tol,checks=checks,
                 resolved=bool(all(z['active_nodes_changed']==0 and
                      z['rayleigh']+z['eigen_residual'] < -tol for z in checks) and
                      abs(checks[0]['rayleigh']-checks[1]['rayleigh'])<tol))
            out['all_three_replayed']=all(r['replayed'] for r in out['states'].values())
            out['computed_target_spectrum']=False
            save(a.out/'mapped_polar_release.json',out)
            return 0 if out['all_three_replayed'] and out['compressed_negative_direction']['resolved'] else 2
        finally:stream.close()

def run(a):
    profiles.require(profiles.digest(a.registration)==a.registration_sha256, 'Different physical recovery registration')
    reg=json.loads(a.registration.read_bytes())
    if a.stage=='probe':
        return profiles.probe(a,reg)
    if a.stage=='execute':
        return execute(a,reg)
    probes=[]
    for profile, overrides in [('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512}),
                               ('native',{}), ('haswell_only',{'OPENBLAS_CORETYPE':'Haswell'}),
                               ('native_avx2',{'NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512})]:
        env=os.environ.copy()
        for k in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):
            env.pop(k,None)
        env.update(overrides)
        for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
            env[k]='1'
        argv=[sys.executable, str(Path(__file__).resolve()), *sys.argv[1:], '--profile', profile]
        probe_status=subprocess.run([*argv,'--stage','probe'],env=env).returncode
        if probe_status not in (0,3):
            raise RuntimeError('Source-weight probe failed for '+profile+' with exit '+str(probe_status))
        probes.append(dict(profile=profile,screen_passed=probe_status==0))
        profiles.publish(a.out/'numeric_profile_selection.json',dict(attempts=probes,
                criterion='First interior band on each grid is a prefilter. Both fine-pad models independently replay all 25 bands and their sphere centers.'))
        if probe_status==0:
            return subprocess.run([*argv,'--stage','execute'],env=env).returncode
    raise ValueError('No tested numeric runtime reproduced the two original interior-band SHA values')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('registration','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    a=parser.parse_args()
    try:
        profiles.require(profiles.digest(a.registration)==a.registration_sha256,'Different released-field registration')
        signed=json.loads(a.registration.read_bytes())
        profiles.require(profiles.digest(Path(profiles.__file__))==signed['numeric_profile_sha256'],
                         'Different numerical dispatch probe')
        raise SystemExit(run(a))
    except Exception as exc:
        profiles.publish(a.out/('failure_'+a.stage+'.json'),dict(type=type(exc).__name__,error=str(exc),
                         profile=a.profile,traceback=traceback.format_exc()[-4400:]))
        raise
