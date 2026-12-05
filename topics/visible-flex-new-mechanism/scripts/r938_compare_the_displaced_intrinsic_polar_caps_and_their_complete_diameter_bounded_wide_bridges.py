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

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_text());out=args.out;out.mkdir(exist_ok=True)
    o=cfg['bounded_targets']; arc=cfg['offset_caps'];mark=cfg['donor_difference'];start=time.perf_counter_ns()
    if min(arc['amounts'])<0 or max(arc['amounts'])>1:raise ValueError('Guide amplitudes leave the convex range')
    doc=dict(status='building new spherical hard donors about displaced intrinsic poles',old_poses=0,old_space_steps=0,bodies=[])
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
            center=g['center'];radius=float(b['target_ball_radius']);inner=arc['identity_radius']
            if center[2]!=0 or sum(Q(float(v))**2 for v in center)>=(Q(float(inner))-Q(142724,100000))**2:
                raise ValueError('The original protected shoulder leaves the identity sub-ball')
            section=beam.Beam(g['beam'],g['speed'],cfg['section_beam'])
            target=b['reference_length'];beta=float(g['beta'])
            old=donor.Cap(cap,shift,pose,section,0.,0.,0.)
            shell=rescue.Shell(center,inner,radius,arc['shell_power'])
            basis=[iso.Basis(z['x'],z['v'],mark['knots'],mark['modes']) for z in full]
            spaces=[np.meshgrid(z['x']*L,z['v'],indexing='ij') for z in full]
            thinspace=[(z['s'],z['v']) for z in thin]
            W0=[full[0]['W']]+[z['W'][:,:,::3] for z in thin]
            coords=[spaces[0]]+[(s[:,::3],u[:,::3]) for s,u in thinspace]
            t,u0=np.meshgrid(np.linspace(0.,theta,35),np.arange(129)*2*np.pi/129,indexing='ij')
            fixed=(np.vstack((shoulder[0],belt)),np.vstack((nl,nl[:len(belt)])))
            oldcap=old.samples(t,u0)[0][0]
            current=g['W'];ss,us=spaces[0]
            prior_end=old.collar(ss[-1],us[-1],L,beta,arc['sample'])
            rep=dict(old_cap=cap,L=target,cap_trials=[],retained=[],cap_rim_native_error=np.max(abs(prior_end-current[:,-1]),axis=(1,2)).tolist())
            doc['bodies'].append(rep);save()
            def metrics(W,j):
                F,B=fit.frame(W,L,basis[j],radial,locked,ck)
                return fit.metric(F,B,sg,nu)
            def actual(gr,j,hard,r,kh,full_angles):
                info=metrics(gr[0],j);ac=parent.actual(gr[0],hard,kh)
                shape=[float(abs(targets.geom.curvature(w)[3]).max()) for w in gr]
                contacts=cone.bends.contacts(gr[0],hard,radius/5.,16)[0]
                routes=targets.routes(gr[0],r,8)
                short=float(min(z[2] for z in routes));Z=gr[0][0]
                mids=Z[1:-1]
                far=cKDTree(Z[0]).query(mids)[0]+cKDTree(Z[-1]).query(mids)[0]
                k0=np.unravel_index(int(np.argmax(far)),far.shape)
                k=max(shape+[kh])
                deficits=[max(0,r*k-1),info['log_stretch'],max(0.,float(contacts.max())),
                          max(0.,float(far[k0])/short-1),max(0.,1-short/target)]
                score=float(np.dot(arc['weights'],deficits))
                res=dict(metric=info,actual=ac,curvature=shape,hard_maximum=kh,design_penetration=float(contacts.max()),
                         short=short,through_sample=float(far[k0]),through_position=mids[k0].tolist(),score=score)
                if full_angles:res['chain']=parent.prev.rings.geom.chains(Z,r)
                return res
            def witness_marks(new,hardgrid):
                f=full[0]['W'][0];rf=rep['through_source']
                i0,i1=np.unravel_index(int(np.argmin(np.linalg.norm(f-np.asarray(rf),axis=-1))),f.shape[:2])
                chain=b['held'][0]['path']['indices'];j0,j1=chain[len(chain)//2]
                ts,us0=spaces[0]
                rim=hardgrid[0][-1]
                def near(row,x):return row[np.argmin(np.linalg.norm(row-x,axis=-1))]
                F=(near(f[0],f[i0,i1])+near(rim,f[i0,i1]))/2
                q=f[j0,j1];m=(near(f[0],q)+near(rim,q))/2
                V=q+1.65*(q-m)-center
                G=center+V*min(1.,(radius-.010)/max(np.linalg.norm(V),1e-10))
                marks=[(float(us0[i0,i1]),F,.48),(float(us0[j0,j1]),G,.46)]
                if any(sum((Q(float(v))-Q(float(w)))**2 for v,w in zip(p,center))>Q(radius)**2 for _,p,_ in marks):
                    raise ValueError('An interior guide is outside the complete spatial budget')
                return marks
            Z=current[0];mid=Z[1:-1]
            sums=cKDTree(Z[0]).query(mid)[0]+cKDTree(Z[-1]).query(mid)[0]
            ii=np.unravel_index(int(np.argmax(sums)),sums.shape);rep['through_source']=mid[ii].tolist()
            def hard_values(new):
                X,N=new.samples(t,u0)
                return X,(np.vstack((fixed[0],X[0].reshape(-1,3))),np.vstack((fixed[1],N.reshape(-1,3))))
            choices=[]
            for j,(eta,yaw,dz) in enumerate(arc['poses'][i]):
                new=donor.Cap(cap,shift,pose,section,eta,yaw,dz)
                exact=donor.Exact(new)
                ext=Q(float(theta))+(Q(float(arc['sample'][0]))+Q(float(arc['sample'][1])))/(2*Q(float(S)))
                cert=exact.bound(ext,center,inner,arc['cert_depth'])
                mean,r0=exact.mean(Q(float(theta)),arc['mean_cells'])
                pole_r=(exact.final[2]/5).lower()
                r=float(np.nextafter(float(pole_r),0.))
                rec=dict(material_pole_offset=eta,normal_frame_yaw=yaw,vertical_move=dz,
                         cap_normal_radius_lower=str(r0.lower()),pole_necessary_radius=str(pole_r),
                         end_shape_mean=str(mean),complete_cap_and_open_collar=cert,shapes=[])
                rep['cap_trials'].append(rec);save()
                if not cert['strict'] or not (r0.lower()>pole_r and r0.lower()>0):continue
                X,hard=hard_values(new);kh=max(float(abs(kl).max()),float(np.nextafter(float(1/r0.lower()),np.inf)))
                marks1=witness_marks(new,X)
                rec['same_material_disk_displacement']=float(np.linalg.norm(X[0]-oldcap,axis=-1).max())
                rec['interior_guides']=[[k,point.tolist(),f] for k,point,f in marks1]
                hardwork=tuple(v[::3] for v in hard)
                for k,amount in enumerate(arc['amounts']):
                    vec=[donor.field(w,s,u,L,beta,old,new,arc,shell,marks1,amount) for w,(s,u) in zip(W0,coords)]
                    try:obs=actual(vec,0,hardwork,r,kh,False)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                        rec['shapes'].append(dict(amount=amount,issue=str(exc)));continue
                    rec['shapes'].append(dict(amount=amount,score=obs['score'],k=obs['curvature'],metric=obs['metric']['relative'],
                                              ball=obs['design_penetration'],path=obs['short'],far=obs['through_sample'],
                                              diameter=obs['actual']['finite_diameter'],bearing=obs['actual']['minimum_bearing_J']))
                    good=obs['actual']['minimum_bearing_J']>0 and obs['metric']['extremes'][0]>.015
                    choices.append((j,k,good,obs['score'],obs['metric']['relative'],max(obs['curvature'])))
                save()
            if not choices:rep['no_passing_donor']=True;save();continue
            pool=[q for q in choices if q[2]] or choices
            selections=[]
            for key,label in [(3,'combined'),(4,'marked metric'),(5,'curvature')]:
                w=min(pool,key=lambda q:q[key])
                if w[:2] not in [z[:2] for z in selections]:selections.append((*w[:2],label))
            for j,k,label in selections:
                eta,yaw,dz=arc['poses'][i][j];amount=arc['amounts'][k];caprecord=rep['cap_trials'][j]
                new=donor.Cap(cap,shift,pose,section,eta,yaw,dz)
                X,hard=hard_values(new);marks1=witness_marks(new,X)
                r=float(np.nextafter(float(arb(caprecord['pole_necessary_radius']).lower()),0.))
                kh=max(float(abs(kl).max()),float(np.nextafter(float(1/arb(caprecord['cap_normal_radius_lower']).lower()),np.inf)))
                result=dict(pose_id=j,guide_id=k,selection=label,pose=[eta,yaw,dz],amount=amount,held=[],thin=[])
                rep['retained'].append(result)
                collars=[donor.field(z['W'],s,u,L,beta,old,new,arc,shell,marks1,amount) for z,(s,u) in zip(thin,thinspace)]
                for ix,(v,(s,u)) in enumerate(zip(collars,thinspace)):
                    result['thin'].append(dict(peak=rescue.peak_info(v,s,u),archive=archive(
                        f'off-axis-collar-{i}-{j}-{k}-{ix}.npz',W=v,s=s,v=u)))
                for ix,(z,(s,u)) in enumerate(zip(full,spaces)):
                    W=donor.field(z['W'],s,u,L,beta,old,new,arc,shell,marks1,amount)
                    res=actual([W]+collars,ix,hard,r,kh,True)
                    native=new.collar(s[-1],u[-1],L,beta,arc['sample'])
                    res.update(hard_error=dict(lower=np.max(abs(W[:,0]-z['W'][:,0]),axis=(1,2)).tolist(),
                                               upper=np.max(abs(W[:,-1]-native),axis=(1,2)).tolist()),
                               peak=rescue.peak_info(W,s,u),archive=archive(f'off-axis-crown-{i}-{j}-{k}-{ix}.npz',
                                       **dict(z,W=W,displaced_cap=np.array([eta,yaw,dz]),guide_amount=amount,
                                              guide_angles=np.array([z[0] for z in marks1]),guide_points=np.array([z[1] for z in marks1]))))
                    result['held'].append(res);save()
        doc.update(status='complete',scope='Each passing candidate has a new actual nonround hard cap about a displaced intrinsic pole, an exact unchanged hard metric, both exact hard joining jets, a global radius bound and an individual hard-cap normal-ball radius. Complete-frame metric and tube readings are finite. Earlier excluded centered caps are not recomputed.');save()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));save();raise
if __name__=='__main__':main()
