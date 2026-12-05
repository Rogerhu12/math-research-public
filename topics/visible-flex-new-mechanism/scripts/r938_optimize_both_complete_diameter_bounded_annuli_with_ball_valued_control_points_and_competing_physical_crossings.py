"""Optimize the two archived annuli under an exact ball bound, then read both independent spatial layouts."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import ctx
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

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_text());out=args.out;out.mkdir(exist_ok=True)
    o=cfg['bounded_targets'];mark=cfg['donor_difference'];start=time.perf_counter_ns()
    doc=dict(status='reading registered polar bodies and actual crossing anchors',old_poses=0,old_space_steps=0,bodies=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def read(slot,key):
        pin=cfg[slot][key];f=args.input/slot/pin['name'];raw=f.read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('physical input changed')
        if f.suffix=='.json':return json.loads(raw)
        with np.load(f,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def archive(name,**fields):
        f=out/name;np.savez_compressed(f,**fields);v=f.read_bytes();return dict(name=name,bytes=len(v),sha256=hashlib.sha256(v).hexdigest())
    save()
    try:
        ctx.prec=144;n=read('native','samples');definition=read('native','definition')
        prior=read('bounded_return','summary');ring=cfg['shifted']['ring'];t0=n['t'][ring];M=cfg['pose']['full_phase_cells']
        mesh=n['jets'][:ring+1,:,::13];shoulder=np.moveaxis(mesh,1,0).reshape(6,-1,3)
        nl,_,_,kl,_=parent.diam.fit.W.geometry(shoulder);belt=shoulder[0,:mesh.shape[2]].copy();belt[:,2]=0.
        for i,b in enumerate(prior['bodies']):
            pre=str(i)+'_';p=read('pose_return',pre+'state');cap=p['cap'].tolist();S,H,theta,h,axis,_=cap;L=float(p['L'])
            full=[read('bounded_return',pre+'full'+str(j)) for j in (0,1)]
            thin=[read('bounded_return',pre+'thin'+str(j)) for j in (0,1)]
            g=full[0];pose=g['old_pose'];shift=p['shift'];sg=g['sigma'];nu=g['nu'];ck=g['knots'].tolist();locked=g['locked']
            prof=parent.previous.ref.build.Profiles(parent.previous.ref.build.Edges(definition['controls'],Q(float(t0)),L,S,theta),p['knots'],10.42)
            law=BPoly(np.array([v@p['metric'][1] for v in prof.B]).T,prof.x);radial=iso.Radial(law,L)
            t,u0=np.meshgrid(np.linspace(0,theta,41),np.arange(139)*2*np.pi/139,indexing='ij')
            xp,np0=parent.prev.prior.old.old.actual_disk(S,H,h,int(axis),t,u0)
            co,si=np.cos(pose[0]),np.sin(pose[0]);R0=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
            xp=((xp.reshape(-1,3)+shift)@R0.T+pose[1:4])@g['R'].T+g['translation'];np0=np0.reshape(-1,3)@R0.T@g['R'].T
            kh=max(float(abs(kl).max()),float(np.sqrt(1-h*h*np.sin(theta)**2)/(S*h*np.cos(theta))))
            hard=(np.vstack((shoulder[0],belt,xp)),np.vstack((nl,nl[:len(belt)],np0)))
            hardwork=(hard[0][::3],hard[1][::3]);center=g['center'];radius=o['radius'];r=radius/5.;pathr=b['hypothetical_reach_lower']
            if Q(b['exact_radius_fraction'])>=Q(float(radius)):raise ValueError('Original complete surface not covered by the control ball')
            target=b['reference_length'];basis=[iso.Basis(z['x'],z['v'],mark['knots'],mark['modes']) for z in full]
            spaces=[np.meshgrid(z['x']*L,z['v'],indexing='ij') for z in full]
            thinspace=[(z['s'],z['v']) for z in thin]
            fullW=[z['W'].copy() for z in full];thinW=[z['W'].copy() for z in thin]
            rep=dict(cap=cap,reference_length=target,pose_height=b['selected']['height'],initial_exact_radius=b['exact_radius_fraction'],
                     target_ball_radius=radius,stages=[],held=[],thin=[],donor_certificate=b['certified_cap']);doc['bodies'].append(rep);save()
            def frame(W,j):
                F,B=fit.frame(W,L,basis[j],radial,locked,ck)
                adj=np.stack((np.exp(-B@(sg+nu)),np.exp(-B@sg)),axis=1)
                return (F[0],F[3]*adj[:,:,None],F[4]*adj),fit.metric(F,B,sg,nu)
            def measure(gr,level,hardset,options):
                metric,info=frame(gr[0],level);ac=parent.actual(gr[0],hardset,kh)
                k=np.array([np.max(abs(geom.curvature(w)[3])) for w in gr])
                hits=cone.bends.contacts(gr[0],hardset,r,15)[0]
                paths=targets.routes(gr[0],pathr,options['sectors']);lengths=[z[2] for z in paths]
                peaks=np.array([max(0.,r*k.max()-1),info['log_stretch'],max(0.,hits.max()),max(0.,1-min(lengths)/target)])
                score=float(np.dot(options['weights'],peaks)+.06*np.mean(np.maximum(0,r*k-1))+
                           .16*np.mean(np.maximum(0,1-np.asarray(lengths)/target))+.04*np.mean(np.maximum(hits,0)))
                return dict(score=score,metric=info,actual=ac,curvature=k.tolist(),design_penetration=float(hits.max()),
                       short_crossing=min(lengths),all_paths=lengths,extrema=peaks.tolist())
            geom=targets.geom;stored=[]
            for stage,weights in enumerate(o['stage_weights']):
                options=dict(o,weights=weights);part=targets.Partition(L,options,stage)
                coords=[spaces[0]]+[(v[:,::3],u[:,::3]) for v,u in thinspace]
                grids=[fullW[0]]+[z[:,:,::3] for z in thinW]
                pre=measure(grids,0,hardwork,options)
                cases=targets.Rows(grids,coords,frame(grids[0],0)[0],hardwork,r,pathr,target,options)
                groups,anchors,coeff,audit=targets.step(grids[0],coords[0],part,cases,center,radius,options)
                sec=dict(before=pre,proposal=audit,trials=[]);rep['stages'].append(sec);save()
                best=None
                for factor in options['amplitudes']:
                    weights1=coeff*factor
                    if weights1.max()<1e-8:break
                    guard=targets.exact_budget(weights1,anchors,center,radius)
                    fields=[targets.apply(w,s,u,part,groups,anchors,weights1) for w,(s,u) in zip(grids,coords)]
                    obs=measure(fields,0,hardwork,options)
                    sec['trials'].append(dict(factor=factor,score=obs['score'],k=obs['curvature'],metric=obs['metric'],
                          path=obs['short_crossing'],ball=obs['design_penetration'],diameter=obs['actual']['finite_diameter']))
                    if obs['score']+1e-6<pre['score'] and obs['metric']['extremes'][0]>.12 and (best is None or obs['score']<best[0]):
                        best=(obs['score'],factor,guard)
                if best is None:save();continue
                factor=best[1];ws=coeff*factor;sec.update(accepted=factor,exact_partition=best[2])
                for j,(s,u) in enumerate(spaces):fullW[j]=targets.apply(fullW[j],s,u,part,groups,anchors,ws)
                for j,(s,u) in enumerate(thinspace):thinW[j]=targets.apply(thinW[j],s,u,part,groups,anchors,ws)
                stored.append(archive(f'cartesian-control-targets-{i}-{stage}.npz',groups=np.asarray(groups),targets=anchors,weights=ws,
                              knots=part.k,angles=part.nang,shift=part.shift,pole=rep['pose_height']))
                save()
            rep['control_files']=stored
            for j,(W,z) in enumerate(zip(fullW,full)):
                result=measure([W]+thinW,j,hard,dict(o,weights=o['stage_weights'][-1]))
                rep['held'].append(dict(metric=result['metric'],actual=result['actual'],design_ball=result['design_penetration'],
                    path=parent.prev.rings.geom.chains(W[0],pathr),other_paths=result['all_paths'],
                    peak=rescue.peak_info(W,*spaces[j]),hard_seam_error=abs(W[:,[0,-1]]-z['W'][:,[0,-1]]).max(axis=(1,2,3)).tolist(),
                    archive=archive(f'ball-target-wide-world-{i}-{j}.npz',**dict(z,W=W))));save()
            for j,(W,z) in enumerate(zip(thinW,thin)):
                rep['thin'].append(dict(peak=rescue.peak_info(W,*thinspace[j]),archive=archive(f'ball-target-physical-collar-{i}-{j}.npz',W=W,s=z['s'],v=z['v'])));save()
        doc.update(status='complete',scope='All accepted finite positive-partition changes stay in the same diameter ball and keep both hard collars. The two marked references and hard poses are fixed. Principal curvature, signed normal touches, marked metric, bearing and competing crossing paths are checked on both actual complete arrays.');save()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));save();raise
if __name__=='__main__':main()
