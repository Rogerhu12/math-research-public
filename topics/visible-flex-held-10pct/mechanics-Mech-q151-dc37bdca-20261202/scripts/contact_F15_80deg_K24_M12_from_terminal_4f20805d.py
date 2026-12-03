"""Read four further azimuthal harmonics at one signed G5t512 hand equilibrium, and correct the field when requested."""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace
from zipfile import ZipFile

for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_F15_80deg_K24_signed_terminal_4f20805d import terminal,stability


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.parent_plan)==a.parent_plan_sha256,'Wrong actual hand and Ritz parent')
    plan=json.loads(a.parent_plan.read_bytes())
    parent=plan['anchor']
    check(parent['kind']=='K24-terminal-80' and digest(terminal.__code__.co_filename)==plan['terminal_loader_sha256'],
          'Wrong dedicated fine-pad K24 source terminal or loader')
    signed=terminal(parent,a.grid_dir/'parents')
    x,d,old=signed['x'],signed['d'],signed['final']
    registered=signed['control'];ko=kt=registered['K'];mo=registered['M'];mt=plan['target_M']
    expected={'K24-terminal-30':(24,8,48,1536,128.,29.999999999999996),'K20-terminal-80':(20,8,96,3072,256.,80.),'K24-terminal-80':(24,8,96,3072,256.,80.)}
    check(parent['kind'] in expected and (ko,mo)==expected[parent['kind']][:2] and mt==12 and plan['fixed_K']==ko,
          'Wrong measured radial terminal or change of more than the azimuthal order')
    matched96=parent['kind']=='K24-terminal-80'
    if matched96:
        check(plan['peak_read_grid']==[96,512] and plan['use_saved_material_peak_positions'],
              'Expected matched 96-ring surface readings and the registered material locations')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    frame=signed['frame'];gs=frame['shell_gradient'];old_spec=signed['original_spectrum']
    prior_contract=signed['contract'];orig=signed['physics']
    parent_label=stability(old_spec,signed['refinement'])
    cfg=json.loads(DEFAULT.read_bytes())
    manifest=BASE/cfg['frozen_model_manifest']
    check(digest(manifest)==cfg['frozen_model_manifest_sha256'],'Frozen geometry plan differs')
    spec=json.loads(manifest.read_bytes())
    check(spec['source_fields_sha256']==orig['geometry'],'Frozen geometry and measured parent differ')
    for path,sha in orig['geometry'].items():check(digest(a.cache/path)==sha,'Different material field '+path)
    r=dict(schema='q151-held-fixed-radial-order-azimuthal-comparison-v1',stage='signed-parent',parent=parent,
           producer_sha256=digest(__file__),old_spectrum=old_spec,parent_stability_classification=parent_label,fixed_K=ko,coarse_M=mo,target_M=mt,timing_s={})
    def flush():
        save(a.out/'ritz_result.json',r)
        keys=('schema','stage','parent','producer_sha256','old_spectrum','inclusion','reference',
              'fixed_K','coarse_M','target_M','parent_stability_classification','angular_probe','initial','final','iterations','endpoint','hand_adjacent','quantities_adjacent','source_axes',
              'face_adjacent','face_sampling','face_comparison_sampling','parent_peak_locations','current_peak_locations','same_physical_peak_read_reused','spectrum_head','spectrum_refinement','timing_s','terminal_arrays')
        summary={k:r[k] for k in keys if k in r}
        summary['detailed_sha256']=digest(a.out/'ritz_result.json')
        save(a.out/'ritz_summary.json',summary)
    flush()
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('Retained source candidate can resume')
    with tempfile.TemporaryDirectory(prefix='q151-held-ritz-') as td:
        before=[Path(k).stem for k in orig['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),spec)
        sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment,Isometry
        from q151_geometry import Q151Geometry
        from q151_ritz import D,L
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_F15_nested_ritz_4f20805d import embed,audit_field,pose_inclusion,contact_inclusion
        from contact_F15_ritz_order_map_4f20805d import coordinate_indices,nested_tangent
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl,candidate,relax
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_held_grid_from_terminal_4f20805d import difference,finger_quantities
        modules=loaded_sources(frozen,orig['model'],(FreeShell,Contact,Experiment,Q151Geometry),before)
        check(modules['actual_files_match_signed'],'Different actual mechanical coefficient source')
        r['loaded_modules']=modules
        p=argparse.Namespace(**orig['parameters'])
        check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.gtol)==(.6,16,128,12,8,'fixed','free',2.e-5)
              and tuple(registered[k] for k in ('radial','angular','penalty','theta_deg'))==expected[parent['kind']][2:]
              and not d.any(),'Different physical contact, original control or specimen')
        qmax=min(L,np.ceil(.30*p.nr/L)*L/p.nr)
        if parent['kind']=='K24-terminal-30':
            check(prior_contract['parent_contract']['K16']['parent_model_contract']['waist_qmax_source_units']==qmax,'Different material waist boundary')
        r['retained_integration_boundary']=dict(native_radial=p.nr,waist_qmax_source_units=float(qmax))
        p.contact_radial=registered['radial'];p.contact_angular=registered['angular'];p.penalty=registered['penalty']
        theta=np.deg2rad(registered['theta_deg'])
        geom=Q151Geometry.from_cache(a.cache)
        def shell(m):
            sh=FreeShell(a.cache,p.nr,p.nt,ko,m,p.h,grid_dir=a.grid_dir)
            sh._geom=geom
            return sh
        coarse,fine=shell(mo),shell(mt)
        ex0=Experiment(coarse,None,p)
        A0=ex0.constraint_rows
        W0=frame['W'];H0=coarse.reference_stiffness()
        Aerr=np.linalg.norm(A0-frame['A'],axis=1)/np.linalg.norm(frame['A'],axis=1)
        Hdiff=H0-frame['H0']
        metric=np.linalg.norm(W0.T@Hdiff@W0,2)/max(1.,np.linalg.norm(W0.T@frame['H0']@W0,2))
        check(max(Aerr)<2.e-10 and metric<2.e-4 and np.linalg.norm(Hdiff)<2.e-8*np.linalg.norm(frame['H0'])
              and raw(W0)==registered['W_sha256'],'Different six upper control rows or parent preconditioner')
        r['reference']=dict(A_rows=Aerr.tolist(),reference_scaled_change=float(metric),old_W=raw(W0))
        kept,add=coordinate_indices(coarse,fine)
        A=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])
        W,inc=nested_tangent(coarse,fine,frame['A'],W0,A,kept,add)
        r['inclusion']=inc
        r['material_field']=audit_field(coarse,fine,x,kept)
        ex0.W=W0
        ex=copy(ex0);ex.shell=fine;ex.W=ex.Wrel=W;ex.constraint_rows=A
        cp=Contact(fine,p.contact_radial,p.contact_angular,p.radius)
        z0=embed(x,fine.size,kept)
        r['old_pose']=pose_inclusion(coarse,fine,ex0,ex,x,z0,kept)
        r['material_hand']=contact_inclusion(coarse,fine,cp,x,z0,d,theta,p,kept)
        if matched96:
            from contact_held_peak_material_locations_4f20805d import read_locations
            check(digest(read_locations.__code__.co_filename)==plan['location_reader_sha256'],'Different signed point reader')
            r['parent_peak_locations']=read_locations(coarse,x,signed['saved_principal_extrema'],signed['saved_fingers'],parent['x_sha256'])
            r['face_comparison_sampling']=dict(old=[96,512],fine=[96,512],old_source=parent['summary_sha256'])
            flush()
        ex.iso=Isometry(fine)
        parent_gc=frame['contact_gradient'];parent_full=frame['projected_total']
        del coarse,ex0,H0,Hdiff,frame
        contract=dict(parent_contract=prior_contract,W_sha256=raw(W),A_sha256=raw(A),K=ko,M=mt,
              contact_radial=p.contact_radial,contact_angular=p.contact_angular,penalty=p.penalty,theta_deg=registered['theta_deg'],
              source_rule='g5t512',producer_sha256=digest(__file__))
        identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        ctrl=LoadedControl(fine,ex,cp,W,p,float(theta),identity)
        ctrl.refine_contact_switch=True
        available=max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.)
        budget=min(a.kernel_cache_mib,available)
        def rule(nt,cap,order,cache):
            stream=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                                a.grid_dir,cache,a.tile_rings,guard)
            return ShellRule(stream,f'g{order}t{nt}')
        mixed=rule(256,16,3,.34*budget);high=rule(512,32,5,.66*budget)
        def keep(z,dd,ob):
            ptr=snapshot(a.out,z,dd,parent,contract,ob['source_rule'],ob)
            r['last_field']=dict(path=ptr['file'],x_sha256=raw(z),npz_sha256=ptr['state_sha256'])
            flush();return ptr
        try:
            here=ctrl.read(high,z0,d)
            parent_fine=here;initial=here[2]
            for key,rec in compare_values(old,initial).items():
                check(rec['absolute']<=2.e-11+2.e-8*abs(rec['coarse']),'Zero-extension changed '+key)
            retained=float(max(abs(here[1][:W0.shape[1]])))
            check(abs(retained-old['projected_inf'])<=3.e-8+2.e-6*old['projected_inf'],'The old projected gradient changed')
            fine_shell_gradient=high(z0)[1];fine_contact_gradient=cp.value(z0,theta,d,p.penalty)[1]
            discrepancies={}
            for label,fine_g,old_g in [('shell',fine_shell_gradient[kept],gs),('finger',fine_contact_gradient[kept],parent_gc),
                                       ('all_parent_projected',here[1][:W0.shape[1]],parent_full)]:
                error=float(np.max(abs(fine_g-old_g)))
                check(error<=2.e-8+2.e-7*np.max(abs(old_g)),'Retained derivative differs in '+label)
                discrepancies[label]=error
            r['initial']=dict(projected_inf=initial['projected_inf'],retained=retained,added=float(max(abs(here[1][W0.shape[1]:]))),
                              all_signed_component_errors=discrepancies)
            # The whitened new admissible columns generally mix azimuthal harmonics. Recover
            # the constrained physical columns indexed by their actual input m and parity.
            new_columns=W[:,W0.shape[1]:]
            T=new_columns[add]
            physical_columns=np.linalg.solve(T.T,new_columns.T).T
            norms=np.sqrt(np.sum(physical_columns*(fine.reference_stiffness()@physical_columns),axis=0))
            check(np.all(np.isfinite(norms)) and np.all(norms>0),'Azimuthal physical direction lacks a reference norm')
            extra_force=np.linalg.solve(T.T,here[1][W0.shape[1]:])/norms
            groups={}
            for m in range(mo+1,mt+1):
                first=(m-mo-1)*2*ko*3;v=extra_force[first:first+2*ko*3].reshape(2,ko,3)
                loc=np.unravel_index(np.argmax(abs(v)),v.shape)
                groups[str(m)]=dict(max_abs_natural_metric_normalized_direction=float(np.max(abs(v))),
                        signed_at_maximum=float(v[loc]),parity=('cos','sin')[loc[0]],radial_degree_index=int(loc[1]+1),
                        cartesian_component=('X','Y','Z')[loc[2]])
            r['angular_probe']=dict(groups=groups,added_columns=len(add),old_allowed=W0.shape[1],new_allowed=W.shape[1],
                       complete_projected_inf=initial['projected_inf'],primary_force_and_shape_at_zero_extension=initial,
                       unchanged_registered_peak_read=signed['face'],unchanged_registered_fingers=signed['hand'],
                       role='The same-field force and peaks test the transfer. New physical values require stationarity on the enriched chart.')
            flush()
            if a.screen_only:
                r['stage']='measured M8-M12 same-field gradient';flush();return 0
            del new_columns,T,physical_columns,norms,extra_force
            z=z0
            if a.resume_artifact_id:
                folder=a.grid_dir/'actual-ritz-partial';folder.mkdir(exist_ok=True);pack=folder/(str(a.resume_artifact_id)+'.zip')
                if not pack.exists():
                    subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                                   '--out',str(folder),str(a.resume_artifact_id)],check=True)
                check(digest(pack)==a.resume_zip_sha256,'Wrong partial Ritz archive')
                with ZipFile(pack) as zz:b=zz.read('states/'+a.resume_sha256+'.npz')
                check(sha256(b).hexdigest()==a.resume_sha256,'Wrong partial Ritz state')
                with np.load(BytesIO(b),allow_pickle=False) as f:
                    m=json.loads(f['metadata'].item());z=f['x'].copy()
                    check(m['model_contract']==contract and m['origin']==parent and raw(z)==m['x_sha256'] and
                          m['d_sha256']==raw(f['d'])==raw(d) and m['rule'] in ('g3t256','g5t512'),'Different partial Ritz hand')
                here=ctrl.read(high,z,d)
            r['stage']='actual source relaxation';flush();t=time.monotonic()
            z,dd,tr=candidate(ctrl,mixed,high,z,d,keep,guard,initial_fine=here)
            final=tr['final_fine']
            if final['total_potential_J']>initial['total_potential_J']+2.e-11:
                fallback=[]
                z,dd,high_final=relax(ctrl,high,mixed,z0,d,parent_fine,keep,guard,fallback)
                r['higher_energy_mixed_candidate']=dict(fine=final,fallback_steps=fallback)
                final=high_final[2]
            r['final']=final;r['trace']=tr
            check(final['total_potential_J']<=initial['total_potential_J']+2.e-11,'Fine-space relaxation increased the admissible parent potential')
            r['iterations']=dict(mixed=mixed.traversals,fine=high.traversals,mixed_optimized=tr['predictor_optimized'],
                               fine_optimized=tr['fine_optimized'])
            r['timing_s']['source_relaxation']=time.monotonic()-t
            sv=keep(z,dd,final);end=a.out/'completed'/Path(sv['file']).name
            end.parent.mkdir(exist_ok=True);shutil.copyfile(a.out/sv['file'],end)
            check(digest(end)==sv['state_sha256'],'Wrong completed fine-space endpoint')
            r['endpoint']=str(end.relative_to(a.out));flush()
            if not ctrl.allowed(final):
                r['stage']='unresolved source stationarity';flush();return 2
            uc,gc,gd,m,stats=cp.value(z,theta,d,p.penalty);fit=ex.iso.evaluate(z,theta,stats)
            gsh=high(z)[1];gp=W.T@(gsh+gc)
            check(abs(max(abs(gp))-final['projected_inf'])<1.e-9,'Saved terminal derivative is not the actual fine gradient')
            arrays=dict(A=A,shell_gradient=gsh,contact_gradient=gc,projected_total=gp)
            for name,matrix in [('H0',fine.reference_stiffness()),('W',W)]:
                for first in range(0,len(matrix),256):arrays[name+'_rows_'+str(first)]=matrix[first:first+256]
            r['terminal_arrays']=dict(files=preserve_arrays(a.out,arrays),x_sha256=raw(z),d_sha256=raw(d),W_sha256=raw(W),H0_sha256=raw(fine.reference_stiffness()))
            r['quantities_adjacent']=compare_values(old,final)
            coeff=z[:fine.basis.size].reshape(fine.basis.shape)
            r['added_azimuthal_coefficient_norms']={str(m):float(np.linalg.norm(coeff[fine.basis.m==m])) for m in range(mo+1,mt+1)}
            r['current_hand']=dict(measured=finger_quantities(stats,m,uc),fit=fit,fingers=stats['fingers'])
            r['hand_adjacent']=difference(signed['hand'],r['current_hand']['measured'])
            r['source_axes']={}
            for name,nt,cap,order in [('g3t512',512,16,3),('g5t256',256,32,5)]:
                other=rule(nt,cap,order,0.)
                try:
                    v=ctrl.read(other,z,d)[2]
                    r['source_axes'][name]=dict(projected_inf=v['projected_inf'],stationary=ctrl.allowed(v),physics=compare_values(v,final))
                finally:other.stream.close()
            t=time.monotonic()
            if raw(z)==raw(z0):
                env=signed['face'];r['face_sampling']=signed['face_sampling']
                r['same_physical_peak_read_reused']=parent['summary_sha256']
                if matched96:
                    r['current_peak_locations']=dict(r['parent_peak_locations'],x_sha256=raw(z),
                          M=mt,reused_from_parent_x_sha256=raw(x),distinct_material_position_reads=0)
            else:
                fields=[('loaded',parent['index'],{'fingers':stats['fingers']},z,d)];levels={}
                nr_final=96 if matched96 else 48
                for nr,nt in ((nr_final//2,512),(nr_final,256),(nr_final,512)):
                    guard();levels[nr,nt]=read_level(fine,fields,nr,nt)[0]
                final_read=levels[nr_final,512]
                env=envelope(final_read);r['current_peak_coordinates']=final_read['extrema']
                r['face_sampling']=dict(radial=compare_envelopes(levels[nr_final//2,512],final_read),
                                        angular=compare_envelopes(levels[nr_final,256],final_read))
                if matched96:
                    r['current_peak_locations']=read_locations(fine,z,final_read['extrema'],stats['fingers'],raw(z))
            r['face_adjacent']=difference(signed['face'],env)
            r['timing_s']['peak_reads']=time.monotonic()-t;flush();t=time.monotonic()
            spectral,hcheck=ctrl.spectrum(high,z,d,guard)
            r['spectrum']=spectral;r['HVP_check']=hcheck
            r['spectrum_head']={k:spectral[k] for k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')}
            if 'same_discrete_field_refinement' in spectral:r['spectrum_refinement']=spectral['same_discrete_field_refinement']
            r['timing_s']['full_current_spectrum']=time.monotonic()-t
            r['stage']='complete';flush()
        finally:mixed.stream.close();high.stream.close()
    return 0


def main():
    pr=argparse.ArgumentParser(description=__doc__)
    for name in ('out','cache','grid-dir','parent-plan'):pr.add_argument('--'+name,type=Path,required=True)
    pr.add_argument('--parent-plan-sha256',required=True);pr.add_argument('--minutes',type=float,default=270.)
    pr.add_argument('--kernel-cache-mib',type=float,default=6500.);pr.add_argument('--tile-rings',type=int,default=4)
    pr.add_argument('--screen-only',action='store_true',help='Read the complete enriched derivative and per-harmonic physical directions without relaxing')
    pr.add_argument('--resume-artifact-id',type=int);pr.add_argument('--resume-zip-sha256');pr.add_argument('--resume-sha256')
    a=pr.parse_args()
    if min(a.minutes,a.tile_rings)<=0 or not (bool(a.resume_artifact_id)==bool(a.resume_zip_sha256)==bool(a.resume_sha256)):
        pr.error('Invalid physical run budget or resume identity')
    try:return run(a)
    except Exception as err:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(err).__name__,message=str(err)[:600],
             frames=[dict(file=Path(k.filename).name,line=k.lineno,function=k.name) for k in traceback.extract_tb(err.__traceback__)[-6:]]))
        raise


if __name__=='__main__':sys.exit(main())
