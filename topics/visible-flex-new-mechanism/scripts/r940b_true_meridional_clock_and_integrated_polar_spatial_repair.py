"""Continue the complete released-cap body, jointly testing real meridian registration and Cartesian corrections."""
import argparse
import json
from pathlib import Path
import numpy as np
import r940b_tilted_blind_cap_and_curved_tube_physical_two_jets as base
import r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve as hoops
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import Surface,pocket,jet_check,actual_jet_usable
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import (
    Port,Shoulder,geometry_all_angles,cap_read)
from r940b_exact_screw_frames_and_full_circle_Gaussian_acceleration import Screw,Moved
from r940b_forced_transverse_Frenet_ring_fields import Field,Applied
from r940b_coupled_ring_velocities_and_accelerations_on_true_Cartesian_steps import Data
from r940b_complete_Frenet_sleeve_on_the_retained_spatial_repair import worst,quality,acceptance
from r940b_measured_vector_area_and_its_true_Cartesian_spatial_derivative import build_flux,normal_screws,joined_directions
from r940b_two_ended_positive_meridional_arclength_registration import Registered,build
from r940b_cartesian_integral_of_true_polar_gradient_after_meridian_alignment import fit
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured,SCIENCE,listify


def restore(path):
    with np.load(path,allow_pickle=False) as f:
        pkg={k:f[k].copy() for k in f.files}
    if str(pkg['material'])!=base.MATERIAL:raise ValueError('wrong frozen material')
    raw=Moved(Surface(pkg['q'],pkg['projection_center_and_shape'],float(pkg['width'])),Screw(pkg['cuts'],pkg['screw']))
    bank=[]
    for i in range(len(pkg['coeff'])):
        j=str(i)
        if 'analytic_port_'+j in pkg:
            x=json.loads(str(pkg['analytic_port_'+j]))
            if x['kind']=='upper-rim':b=Port(x['harm'],x['sine'],x['radial'],x['velocity'])
            elif x['kind']=='full-shoulder':b=Shoulder(x['patch'],x['harm'],x['sine'],x['vertical'])
            else:raise ValueError('unknown stored physical collar field')
        else:
            b=Field.__new__(Field);b.knots=pkg['radial_'+j];b.controls=pkg['Bernstein_Fourier_'+j]
            b.tail=pkg['tail_'+j];b.n=int(pkg['order_'+j])
        bank.append(b)
    return Applied(raw,bank,pkg['coeff']),pkg


@measured('read_true_metric_and_same_surface_principal_curvatures_on_six_rules')
def prepare_fields(world,fields,groups):
    return Data(world,fields,groups)


@measured('true_registered_three_Gram_and_principal_rows')
def simple(world,groups):
    from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import assess
    return assess(world,groups)


def main(src,out,run,artifact):
    out.mkdir(parents=True,exist_ok=True)
    path=next(src.rglob('r940b-actual-transverse-ring-Cartesian-state.npz'))
    parent=json.loads(path.with_name('summary.json').read_text())
    if not parent['complete']:raise ValueError('whole source run required')
    world,pkg=restore(path)
    state=dict(material=base.MATERIAL,run_parent=run,artifact_parent=artifact,
        ordered_parents_accepts=parent['accepted'],complete=False,accepted=[],clock_trials=[],space_trials=[],
        continuous_metric_verified=False,continuous_reach_verified=False)
    saved=dict(pkg)
    def save():
        state['science']=SCIENCE;state['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        t=out/'partial';t.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        t.replace(out/'summary.json');np.savez_compressed(out/'r940b-material-and-polar-Cartesian-candidate.npz',**saved)
    try:
        t,p=pocket()
        rules=[hoops.parent.Rule(n,k,off).blocks for n,k,off in ((21,32,.28),(27,48,.15),(32,73,.56),
            (35,89,.31),(38,103,.43),(43,127,.71),(47,137,.23))]
        groups=rules+[[('tube',t,p,base.target(t))]]
        # The new grid is paid on the actual parent shape before any nontrivial trial.
        before=simple(world,groups)
        old_geo=geometry_all_angles(world,before)
        parent_flux=build_flux(world,[],49)
        state['parent_normal_area']=parent_flux.value([],True)
        if any(abs(a['eta']-b['eta'])>3e-8 for a,b in zip(before[:6],parent['final'][:6],strict=True)):
            raise ArithmeticError('physical schema does not replay the parent')
        state['initial']=dict(rows=before,geometry=old_geo);save()
        geo=old_geo;active=world;peaks=before;candidates=[]
        for label in ('radial','transverse'):
            clock,coverage=build(world,kind=label)
            for gain in (.25,.5,.75,1.):
                trial=Registered(world,clock,gain)
                rr=simple(trial,groups);row=dict(type=label,gain=gain,clock=coverage,rows=rr)
                state['clock_trials'].append(row)
                if (worst(rr)<worst(before)-2e-6 and
                    max(r['eta']-b['eta'] for r,b in zip(rr[:-1],before[:-1],strict=True))<.008):
                    candidates.append((worst(rr),trial,row,rr))
        for _,trial,row,rr in sorted(candidates,key=lambda x:x[0]):
            g=geometry_all_angles(trial,rr)
            row['newly_sampled_geometry']=g
            # As sets, the old and new entire moving images agree at every phase.
            # Preserve the parent's geometry samples and independently include the new
            # labels; relabelling cannot remove a known violation of the physical shape.
            if g['passed'] and geo['passed']:
                state['accepted'].append(dict(kind='two-coordinate-radial-material-map',spatial=False,
                    new_material_map=True,clock=row['type'],gain=row['gain'],rows=rr,geometry=g))
                active=trial;peaks=rr;geo=g
                saved.update(clock_nodes=trial.clock.z,clock_Q=trial.clock.Q,clock_W=trial.clock.W,
                    clock_gain=trial.gain,clock_kind=row['type'])
                break
        save()
        # These are physical three-dimensional motions, with rigid end caps. The
        # full positional/curvature changes are re-read on the same labelled state.
        flux0=build_flux(active,[],49) if active is not world else parent_flux
        oldA=flux0.value([],True);screw_cuts,screw_dir=normal_screws(flux0)
        state['normal_screw_trials']=[];rank=[]
        for gain in (.4,-.4,.16,-.16,.065,-.065,.025,-.025):
            controls=gain*screw_dir
            if np.max(abs(controls))<1e-10:continue
            model=Moved(active,Screw(screw_cuts,controls));rr=simple(model,groups)
            row=dict(gain=gain,control=controls,rows=rr);state['normal_screw_trials'].append(row)
            if worst(rr)<worst(peaks)-2e-6:rank.append((worst(rr),gain,model,rr,row))
        for _,gain,model,rr,row in sorted(rank,key=lambda a:a[0]):
            ff=build_flux(model,[],49).value([],True);row['normal_area']=ff
            if ff['rms']>oldA['rms']+.001:continue
            gg=geometry_all_angles(model,rr);row['geometry']=gg
            if not acceptance(quality(rr,gg),quality(peaks,geo)):continue
            chk=jet_check(model);row['position_check']=chk
            if not actual_jet_usable(chk):continue
            active=model;peaks=rr;geo=gg
            state['accepted'].append(dict(kind='vector-area-driven-rigid-hoop-motion',
                gain=gain,spatial=True,new_material_map=False,actual=quality(rr,gg)))
            saved['normal_area_cuts']=screw_cuts;saved['normal_area_screw']=gain*screw_dir
            break
        save()
        fields,rec=fit(active);state['Cartesian_gradient_integration']=rec
        data=prepare_fields(active,fields,groups);co=np.zeros(len(fields))
        for i,f in enumerate(fields):
            saved['polar_knots_'+str(i)]=f.cuts;saved['polar_Fourier_'+str(i)]=f.co;saved['polar_tail_'+str(i)]=f.tail
        saved['polar_coeff']=co.copy()
        flux=build_flux(active,fields,65)
        state['normal_area_at_start_of_polar_space']=flux.value(co,True)
        state['signed_shape_models']=[]
        for nstep in range(3):
            options,model_info=joined_directions(data,flux,co)
            state['signed_shape_models'].append(model_info)
            for i in range(len(co)):
                unit=np.zeros(len(co));unit[i]=1.
                options.append(('integrated-polar-'+str(i),unit))
            # True all-node nonlinear objective along each low-dimensional direction,
            # with precomputed exact affine world/jet columns in this finite family.
            if len(co)>1:options.append(('smooth-average',np.full(len(co),1/len(co))))
            candidates=[]
            for name,d in options:
                for gain in (1.,.65,.38,.2,.1,.045):
                    trial=co+gain*d;rr=data.rows(trial)
                    row=dict(iteration=nstep,field=name,gain=gain,coeff=trial,rows=rr)
                    state['space_trials'].append(row)
                    if worst(rr)>worst(peaks)+.001:continue
                    candidates.append((worst(rr),trial,row))
            accepted=None
            for _,trial,row in sorted(candidates,key=lambda x:x[0])[:10]:
                body=Applied(active,fields,trial);g=geometry_all_angles(body,row['rows'])
                z=quality(row['rows'],g);oldz=quality(peaks,geo)
                reason=acceptance(z,oldz);row['actual_geometry']=g
                row['selected_material_area']=flux.value(trial,True)
                if reason:
                    check=jet_check(body);row['signed_position_derivatives']=check
                    if actual_jet_usable(check):
                        accepted=(trial,row,g,reason);break
            if accepted is None:break
            co,row,geo,reason=accepted;peaks=row['rows']
            state['accepted'].append(dict(phase='integrated-Cartesian-field',field=row['field'],gain=row['gain'],
                coeff=co.copy(),spatial=True,new_material_map=False,reason=reason,actual=quality(peaks,geo)))
            saved['polar_coeff']=co.copy();save()
        body=Applied(active,fields,co)
        state['normal_area_final_65']=flux.value(co,True)
        state['normal_area_final_89']=build_flux(body,[],89).value([],True)
        state.update(complete=True,final=peaks,final_geometry=geo,retained_parent_geometry=old_geo,
            actual_upper_lower_caps=cap_read(Applied(active,fields,co),pkg['q']))
    except Exception as exc:
        state['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=state['complete'],error=state.get('error'),
            accepted=[{k:v for k,v in a.items() if k not in ('rows','geometry')} for a in state['accepted']],
            initial=state.get('initial',{}).get('rows'),final=state.get('final'),
            final_geometry=state.get('final_geometry'),parent_area_rms=state.get('parent_normal_area',{}).get('rms'),
            final_area_65=state.get('normal_area_final_65',{}).get('rms'),final_area_89=state.get('normal_area_final_89',{}).get('rms'),exclusive_scientific_ns=state['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('parent',type=Path);parser.add_argument('out',type=Path)
    parser.add_argument('--run',type=int,required=True);parser.add_argument('--artifact',type=int,required=True)
    args=parser.parse_args();main(args.parent,args.out,args.run,args.artifact)
