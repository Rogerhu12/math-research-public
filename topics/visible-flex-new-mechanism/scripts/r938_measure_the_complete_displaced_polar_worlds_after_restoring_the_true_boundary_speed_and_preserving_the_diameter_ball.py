"""Measure bounded spatial meridians, the actual hard-end collars and distinct complete-grid failure modes."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.interpolate import BPoly
import r938_compute_the_annular_harmonic_coordinates_both_hard_boundary_fluxes_and_their_spatial_variations as iso
import r938_compute_the_two_marked_annular_trial_energies_their_exact_boundary_pairing_and_their_physical_stresses as energies
import r938_transport_only_the_true_marked_polar_donor_difference_and_fit_the_radial_conformal_factor_of_the_resulting_annulus as patch
import r938_enclose_the_gauss_and_two_ended_mean_of_a_positive_radial_conformal_change_to_the_registered_polar_clock as scale
import r938_fit_the_full_earlier_wide_world_after_matching_its_donors_on_common_spatial_rays_and_releasing_its_horizontal_centers as parent

import r938_change_the_two_true_marked_polar_worlds_in_cartesian_balls_and_select_two_independent_radial_metric_factors as fit
import r938_certify_the_new_gauss_mean_and_every_hard_phase_after_independent_signed_radial_and_circumferential_changes as check

import r938_lengthen_every_crossing_by_a_joint_spatial_and_scalar_calibration_cone_on_the_actual_marked_wide_annulus as cone

import r938_tilt_a_whole_nonround_registered_polar_cap_about_its_true_pole_and_bend_the_full_annulus_by_global_ambient_diffeomorphisms as tilted

import r938_bend_rigid_horizontal_sections_by_an_integrated_rational_heading_and_fit_the_actual_vertical_metric_factor as beam

import r938_keep_both_hard_donors_inside_a_global_diameter_bound_and_correct_the_true_curvature_on_local_material_patches as rescue

import r938_vary_a_positive_tensor_partition_of_ball_valued_cartesian_targets_on_the_two_complete_bounded_wide_annuli as targets

import r938_move_the_intrinsic_pole_before_immersing_the_complete_nonround_spherical_cap_and_transport_its_true_two_jets as donor
from scipy.spatial import cKDTree

import r938_preserve_the_true_polar_collar_speed_and_the_original_diameter_ball_when_transporting_a_displaced_hard_donor as carry


def physical_readings(parts, frozen, radial, hard, hard_curvature, r, radius, basis, L):
    W = parts[0]
    fr, cols = fit.frame(W,L,basis,radial,frozen['locked'],frozen['knots'].tolist())
    metric = fit.metric(fr,cols,frozen['sigma'],frozen['nu'])
    actual = parent.actual(W,hard,hard_curvature)
    bends = [float(np.abs(targets.geom.curvature(v)[3]).max()) for v in parts]
    normal = cone.bends.contacts(W,hard,radius/5.,16)[0]
    path = min(targets.routes(W,r,8),key=lambda p:p[2])
    Z = W[0]; mid = Z[1:-1]
    far = cKDTree(Z[0]).query(mid)[0]+cKDTree(Z[-1]).query(mid)[0]
    j = np.unravel_index(np.argmax(far),far.shape)
    return dict(metric=metric,actual=actual,curvature=bends,design_penetration=float(normal.max()),
                chain=float(path[2]),through_sample=float(far[j]),through_position=mid[j].tolist())


def main():
    ap = argparse.ArgumentParser()
    for key in ('config','input','out'):
        ap.add_argument('--'+key,type=Path,required=True)
    args=ap.parse_args(); cfg=json.loads(args.config.read_bytes()); out=args.out;out.mkdir(exist_ok=True)
    tic=time.perf_counter_ns(); spec=cfg['speed_carry']; arc=cfg['offset_caps']; mark=cfg['donor_difference']
    doc=dict(status='recovering two true upper collars',bodies=[],old_geometry_trials=0)
    def write():
        doc['inner_ns']=time.perf_counter_ns()-tic
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def read(slot,k):
        it=cfg[slot][k];raw=(args.input/slot/it['name']).read_bytes()
        if len(raw)!=it['bytes'] or hashlib.sha256(raw).hexdigest()!=it['sha256']:
            raise ValueError('Changed physical source')
        if it['name'].endswith('.json'):return json.loads(raw)
        with np.load(args.input/slot/it['name'],allow_pickle=False) as z:
            return {q:z[q] for q in z.files}
    def save(name,**fields):
        p=out/name;np.savez_compressed(p,**fields);data=p.read_bytes()
        return dict(name=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    write()
    try:
        ctx.prec=144
        n=read('native','samples');definition=read('native','definition')
        bounded=read('bounded_return','summary');offset=read('displaced_return','summary')
        idx=cfg['shifted']['ring'];t0=n['t'][idx];mesh=n['jets'][:idx+1,:,::13]
        lower=np.moveaxis(mesh,1,0).reshape(6,-1,3)
        normals,_,_,lower_k,_=parent.diam.fit.W.geometry(lower)
        belt=lower[0,:mesh.shape[2]].copy();belt[:,2]=0.
        fixed=(np.vstack((lower[0],belt)),np.vstack((normals,normals[:len(belt)])))
        for side,b in enumerate(bounded['bodies']):
            prefix=str(side)+'_'; state=read('pose_return',prefix+'state'); cap=state['cap'].tolist()
            S,H,cut,h,axis,_=cap;L=float(state['L']);target=b['reference_length'];radius=b['target_ball_radius']
            full=[read('bounded_return',prefix+'full'+str(i)) for i in (0,1)]
            collars=[read('bounded_return',prefix+'thin'+str(i)) for i in (0,1)]
            z=full[0]; center=z['center']; beta=float(z['beta'])
            section=beam.Beam(z['beam'],z['speed'],cfg['section_beam'])
            def make(pose):
                return donor.Cap(cap,state['shift'],z['old_pose'],section,*pose)
            old=make((0.,0.,0.))
            edges=parent.previous.ref.build.Edges(definition['controls'],Q(float(t0)),L,S,cut)
            prof=parent.previous.ref.build.Profiles(edges,state['knots'],10.42)
            law=BPoly(np.array([v@state['metric'][1] for v in prof.B]).T,prof.x); radial=iso.Radial(law,L)
            bases=[iso.Basis(v['x'],v['v'],mark['knots'],mark['modes']) for v in full]
            spaces=[np.meshgrid(v['x']*L,v['v'],indexing='ij') for v in full]
            thinspace=[(v['s'],v['v']) for v in collars]
            t,a=np.meshgrid(np.linspace(0.,cut,35),np.arange(129)*2*np.pi/129,indexing='ij')
            runrec=dict(h=h,coordinate_length=L,reference_length=target,
                        upper_archive_distances=np.unique(L-thinspace[1][0]).round(12).tolist(),variants=[])
            doc['bodies'].append(runrec);write()
            for j,(pose_id,guide_id,recipe_id) in enumerate(spec['cases'][side]):
                recipe=spec['recipes'][recipe_id]; src=offset['bodies'][side]['cap_trials'][pose_id]
                actual_pose=[src[q] for q in ('material_pole_offset','normal_frame_yaw','vertical_move')]
                if actual_pose!=arc['poses'][side][pose_id] or not src['complete_cap_and_open_collar']['strict']:
                    raise ValueError('The certified donor and its stored pose differ')
                if not (recipe['certified_depth']<=sum(arc['sample'])/2 and
                        0<recipe['margin']<radius**2-arc['identity_radius']**2):
                    raise ValueError('The new true open collar must be inside the paid identity region')
                new=make(actual_pose); X,N=new.samples(t,a)
                hard=(np.vstack((fixed[0],X[0].reshape(-1,3))),np.vstack((fixed[1],N.reshape(-1,3))))
                r=float(np.nextafter(float(arb(src['pole_necessary_radius']).lower()),0.))
                kh=max(float(abs(lower_k).max()),float(np.nextafter(1./float(arb(src['cap_normal_radius_lower']).lower()),np.inf)))
                amount=arc['amounts'][guide_id]
                marks=[(ang,np.array(p),share) for ang,p,share in src['interior_guides']]
                def changed(w,s,u):
                    return carry.field(w,s,u,L,beta,old,new,center,radius,marks,amount,recipe)
                newthin=[changed(v['W'],s,u)[0] for v,(s,u) in zip(collars,thinspace)]
                rec=dict(pose_id=pose_id,guide_id=guide_id,recipe=recipe_id,pose=actual_pose,amount=amount,
                         thin=[],held=[])
                runrec['variants'].append(rec)
                for i,(v,(s,u)) in enumerate(zip(newthin,thinspace)):
                    rec['thin'].append(dict(peak=rescue.peak_info(v,s,u),archive=save(
                        f'exact-speed-collar-{side}-{j}-{i}.npz',W=v,s=s,v=u)))
                for i,(sf,(s,u)) in enumerate(zip(full,spaces)):
                    w,amplitude=changed(sf['W'],s,u)
                    obs=physical_readings([w]+newthin,sf,radial,hard,kh,r,radius,bases[i],L)
                    upper=new.collar(s[-1],u[-1],L,beta,arc['sample'])
                    obs.update(peak=rescue.peak_info(w,s,u),carry_minimum=float(amplitude.min()),
                               maximum_radius=float(np.linalg.norm(w[0]-center,axis=-1).max()),
                               hard_error=dict(lower=np.max(abs(w[:,0]-sf['W'][:,0]),axis=(1,2)).tolist(),
                                               upper=np.max(abs(w[:,-1]-upper),axis=(1,2)).tolist()),
                               archive=save(f'exact-speed-crown-{side}-{j}-{i}.npz',**dict(sf,W=w,
                                   displaced_cap=np.array(actual_pose),carry_id=np.array(recipe_id),
                                   guide_id=np.array(guide_id),guide_amount=amount,guide_angles=np.array([k for k,_,_ in marks]),
                                   guide_points=np.array([p for _,p,_ in marks]))))
                    rec['held'].append(obs);write()
        doc.update(status='complete',scope='The full donor difference and the physical hard-collar arclength have separate extensions. Every displacement preserves the original global bounding ball. The two finite metric, curvature, path and normal-ball tables concern their individual complete Cartesian fields.');write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise

if __name__=='__main__':main()
