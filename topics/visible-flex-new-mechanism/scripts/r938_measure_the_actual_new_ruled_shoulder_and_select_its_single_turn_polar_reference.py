"""Measure the actual ruled extension, choose a resolved receiving ring and save complete one-turn metrics."""
import json
from pathlib import Path
import sys
import time
import traceback
import numpy as np
from r938_join_a_short_flattened_shouldering_collar_to_the_actual_core_with_one_curvature_turn_in_the_material_radius import SingleTurn
from r938_develop_the_physical_short_negative_taper_and_continue_its_actual_normal_rulings_across_a_flat_metric import Taper,TAU,Series,dot
from r938_recover_the_complete_small_core_gauss_field_and_its_parallel_frame_in_the_original_material_chart import Frame
from r938_fit_the_spatial_gauss_density_through_every_return_of_the_fixed_small_core_metric_with_coupled_matrix_cones import file_info


def compare(X,Y):return [float(np.max(np.linalg.norm(a-b,axis=-1))) for a,b in zip(X,Y,strict=True)]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    o=cfg['single_turn'];start=time.perf_counter_ns()
    doc=dict(status='enter',old_frame_fits=0,old_characteristic_rays=0,old_control_programs=0,new_tapers=[],flat_stations=[],new_radii=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;f=out/'partial.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    try:
        files={k:inp/v['name'] for k,v in cfg['input_objects'].items()}
        for k,v in files.items():
            if file_info(v)!=cfg['input_objects'][k]:raise ValueError('Changed physical source '+k)
        F=Frame.load(files['frame'])
        with np.load(files['rims'],allow_pickle=False) as f:
            u=f['u'];probe=f['independent_u'];left=f['left'];right=f['right'];left_h=f['independent_left'];right_h=f['independent_right']
        _,p,t,K,*_=F.radial(np.array([0.,F.T]));ends=np.column_stack((p,-t,K));delta=o['taper']
        doc['incoming_metric']=dict(original=cfg['input_objects']['frame'],old_conformal_length=F.T,data=ends.tolist())
        doc['original_rims']=cfg['input_objects']['rims'];doc['native_angles']=len(u)
        # The initial taper needs only its own two left endpoint scalars and curvature.
        class Beginning:
            def __init__(self,ends,d):self.ends=ends;self.taper=d;self.a0=-ends[0,0]*ends[0,2]
            def field(self,s):return SingleTurn.early(self,np.asarray(s))
        B=Beginning(ends,delta);fine=None;small=None;save()
        for scale,steps in o['levels']:
            M=Taper(B,left,u,int(scale*len(u)),steps);s0=Series(M.final).jets(u,0)[0]
            q=out/('taper-state-%d.npz'%M.count)
            np.savez_compressed(q,u=M.uniform,state=M.final,initial=M.initial,beta=M.beta,P=M.p0,v=M.v,taper=delta,ends=ends,original=cfg['input_objects']['rims']['sha256'])
            rec=dict(count=M.count,steps=steps,definition=file_info(q),entry_ell_abs_min=M.initial_ell_min,entry_gauss_defect=M.initial_gauss_residual,
                exit_ell_range=[float(M.ell.min()),float(M.ell.max())],exit_beta_range=[float(M.beta.min()),float(M.beta.max())],
                material_connection=M.rim_development_error)
            if small is not None:
                rec['shared_native_state_maximum']=np.max(abs(s0-small),axis=0).tolist()
                yy,pc=M.reading(0.,probe)
                rec['registered_seam_comparison_to_earlier_resolution']=compare(yy,coarse_zero)
            else:coarse_zero=M.reading(0.,probe)[0]
            small=s0;fine=M;doc['new_tapers'].append(rec);save()
        assert fine is not None
        M=fine;saved=[];rejected=False
        for dist in o['flat_distances']:
            row=dict(s=dist)
            alpha=np.linspace(0,TAU,max(4097,2*M.count+1));_,jac=M.material(dist,alpha);row['ruling_jac_min']=float(jac.min())
            if jac.min()>o['jac_min']:
                raw,diag=M.reading(dist,u);held,other=M.reading(dist,probe);row.update(native=diag,independent=other)
                passed=max(diag['actual_principal_curvature_peak'],other['actual_principal_curvature_peak'])<o['curvature_guard'] and max(diag['maximum_component_metric_error'],other['maximum_component_metric_error'])<o['metric_guard']
                if passed and not rejected:saved.append((dist,raw,held))
                row['physical_budget_pass']=bool(passed)
                if not passed:rejected=True
            else:row['physical_budget_pass']=False;rejected=True
            doc['flat_stations'].append(row);save()
        if not saved:
            doc.update(status='no_admitted_true_ruled_collar',scope='Even the new zero-width ruled rim failed its finite physical gate. The taper states remain available.');save();return
        dist,raw,held=saved[-1];r=out/'resolved-ruled-shoulder-and-unaltered-positive-core-ports.npz'
        np.savez_compressed(r,u=u,independent_u=probe,left=raw,independent_left=held,right=right,independent_right=right_h,
            seam_s=delta+dist,P=M.p0+M.v*dist,original_left=left,original_held_left=left_h,original_rims=cfg['input_objects']['rims']['sha256'])
        doc['selected_ports']=file_info(r);doc['selected_flat_distance']=dist;save()
        best=None
        for length in o['lengths']:
            row=dict(length=length);doc['new_radii'].append(row);save()
            try:C=SingleTurn(ends,length,delta+dist,delta,o['core_collar'])
            except ValueError as err:row.update(status='empty_middle_acceleration_program',error=str(err));save();continue
            row.update(status='reference',**C.report())
            S=np.unique(np.r_[C.sbreaks,np.linspace(0,C.length,601)]);P,vv,acc=C.field(S)
            # For each matching material meridian test its actual directed endpoint tangent projection before giving the reference to a field solve.
            # This is a finite necessary test on registered unit-speed meridians. It includes both signs of the receiving slope in world coordinates.
            s=C.start;L=C.length-s;target_height=o['pole_height'];oldpose=np.array(json.loads(files['summary'].read_text())['pose']['pole']);D=right[0]-raw[0]
            D=D+np.array([0.,0.,target_height])-oldpose
            direc=D/np.maximum(1e-12,np.linalg.norm(D,axis=1))[:,None];T0=raw[1]/np.linalg.norm(raw[1],axis=1)[:,None];T1=right[1]/np.linalg.norm(right[1],axis=1)[:,None]
            A=np.arccos(np.clip(dot(T0,direc),-1,1));B1=np.arccos(np.clip(dot(T1,direc),-1,1));bound=o['curvature_guard']
            def loss(A,x):
                g=np.maximum(A-bound*x,0.);return (A-np.sin(A)-g+np.sin(g))/bound
            excess=np.max([np.linalg.norm(D,axis=1)-L+loss(A,L*w)+loss(B1,L*(1-w)) for w in np.linspace(0,1,21)],axis=0)
            row['mirror_registered_chord_excess']=float(excess.max());row['worst_angle']=float(u[np.argmax(excess)])
            row['minimum_reference_radius']=float(P.min());row['sampled_curvature_range']=[float(np.min(-acc/P)),float(np.max(-acc/P))]
            # Preserve every profile, including the ones that fail this fresh finite gate.
            f=out/('one-turn-reference-%s.npz'%str(length));np.savez_compressed(f,ends=ends,length=length,flat_end=C.start,taper=delta,core_collar=C.core_collar,
                beta=C.coeff,pivots=C.pivot,selected_ports=doc['selected_ports']['sha256'],pole_height=target_height)
            row['definition']=file_info(f)
            if row['mirror_registered_chord_excess']<=0 and C.root_spectral_bound<bound**2:
                score=abs(length-o['preferred_length'])
                if best is None or score<best[0]:best=score,row['definition'],length
            save()
        doc['selected_reference']=None if best is None else dict(definition=best[1],length=best[2])
        doc.update(status='complete',scope='A finite new short negative taper and the normal rulings of its own actual second form define the new physical rim. A separate complete reference has the same endpoint radius, slope and curvature and a nonpositive middle acceleration. Interior spatial matching, a directed true-data enclosure, full normal tube and common-metric closure remain open.');save()
    except BaseException as e:doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:print('ONE_TURN_TRUE_RULED_PORT',json.dumps(doc,allow_nan=False),flush=True)


if __name__=='__main__':main()
