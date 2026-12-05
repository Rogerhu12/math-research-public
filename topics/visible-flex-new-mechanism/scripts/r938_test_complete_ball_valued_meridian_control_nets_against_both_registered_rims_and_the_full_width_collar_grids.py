"""Measure bounded spatial meridians, the actual hard-end collars and distinct complete-grid failure modes."""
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

import r938_construct_ball_bounded_full_meridians_from_both_hard_two_jets_and_a_positive_integrated_speed as bow
from scipy.spatial import cKDTree

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_text());out=args.out;out.mkdir(exist_ok=True)
    o=cfg['bounded_targets']; arc=cfg['whole_meridians'];mark=cfg['donor_difference'];start=time.perf_counter_ns()
    doc=dict(status='building clamped meridians from two complete bounded worlds',old_poses=0,old_space_steps=0,bodies=[])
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
            hardwork=(hard[0][::3],hard[1][::3]);center=g['center'];radius=o['radius'];r=radius/5.;pathr=float(np.nextafter(b['pose_height']/5,0.))
            if b['target_ball_radius'] != radius:raise ValueError('The new and original convex balls differ')
            target=b['reference_length'];basis=[iso.Basis(z['x'],z['v'],mark['knots'],mark['modes']) for z in full]
            spaces=[np.meshgrid(z['x']*L,z['v'],indexing='ij') for z in full]
            thinspace=[(z['s'],z['v']) for z in thin]
            fullW=[z['W'].copy() for z in full];thinW=[z['W'].copy() for z in thin]
            rep=dict(cap=cap,reference_length=target,pose_height=b['pose_height'],
                     target_ball_radius=radius,candidates=[],retained=[],donor_certificate=b['donor_certificate']);doc['bodies'].append(rep);save()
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
            geom=targets.geom
            options=dict(o,weights=arc['weights'])
            coords=[spaces[0]]+[(v[:,::3],u[:,::3]) for v,u in thinspace]
            initial=[fullW[0]]+[v[:,:,::3] for v in thinW]
            def assess(fields,layout,hardset):
                q=measure(fields,layout,hardset,options)
                Z=fields[0][0]
                # Distance to a sampled rim is an upper estimate of distance to
                # the continuous rim. This diagnostic only selects real anchors.
                d0=cKDTree(Z[0]).query(Z[1:-1])[0]
                d1=cKDTree(Z[-1]).query(Z[1:-1])[0]
                im=np.unravel_index(np.argmax(d0+d1),d0.shape)
                q['sampled_through_point']=dict(value=float((d0+d1)[im]),
                        position=Z[im[0]+1,im[1]].tolist(),angular_slot=int(im[1]),
                        lower_sample_distance=float(d0[im]),upper_sample_distance=float(d1[im]))
                return q
            rep['initial']=assess(initial,0,hardwork)
            short=lambda q:dict(relative=q['metric']['relative'],log_stretch=q['metric']['log_stretch'],
                    curvature=q['curvature'],diameter=q['actual']['finite_diameter'],bearing=q['actual']['minimum_bearing_J'],
                    balls=q['actual']['balls'],design_penetration=q['design_penetration'],path=q['short_crossing'],
                    through=q['sampled_through_point'],score=q['score'])
            choices=[]
            for j,recipe in enumerate(arc['fields']):
                net,record=bow.make_controls(g['W'],g['v'],L,target,center,radius,arc,recipe)
                field=bow.Field(net,arc['clock_intervals'],arc['speed_floor'])
                proposed=[field.jets(s,u,L) for s,u in coords]
                for k,join in enumerate(arc['joins']):
                    fields=[bow.blend(w,v,s,L,join) for w,v,(s,u) in zip(initial,proposed,coords)]
                    try:
                        result=assess(fields,0,hardwork)
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
                        rep['candidates'].append(dict(field=j,join=k,exception=str(ex)));save();continue
                    data=short(result)
                    rep['candidates'].append(dict(field=j,join=k,arc=record,physical=data))
                    admissible=result['actual']['minimum_bearing_J']>0 and result['metric']['extremes'][0]>.01
                    choices.append((j,k,admissible,result['score'],data['relative'],max(data['curvature'])))
                save()
            if not choices:raise ValueError('No spatial curve measurement returned')
            pool=[z for z in choices if z[2]] or choices
            ids=[]
            for index,label in [(3,'combined'),(4,'marked metric'),(5,'curvature')]:
                w=min(pool,key=lambda z:z[index])
                if w[:2] not in [v[:2] for v in ids]:ids.append((*w[:2],label))
            for j,k,label in ids:
                net,record=bow.make_controls(g['W'],g['v'],L,target,center,radius,arc,arc['fields'][j])
                field=bow.Field(net,arc['clock_intervals'],arc['speed_floor']);join=arc['joins'][k]
                cache=dict(field=j,join=k,selection=label,angular_root=record,held=[],thin=[],
                           controls=archive(f'bounded-meridian-control-net-{i}-{j}-{k}.npz',net=net,center=center,
                                   length=L,reference=target,clock_intervals=arc['clock_intervals'],speed_floor=arc['speed_floor']))
                rep['retained'].append(cache)
                collars=[bow.blend(W,field.jets(s,u,L),s,L,join) for W,(s,u) in zip(thinW,thinspace)]
                for a,W in enumerate(collars):
                    cache['thin'].append(dict(peak=rescue.peak_info(W,*thinspace[a]),archive=archive(
                                     f'bounded-meridian-physical-collar-{i}-{j}-{k}-{a}.npz',W=W,s=thinspace[a][0],v=thinspace[a][1])))
                for a,((s,u),w,z) in enumerate(zip(spaces,fullW,full)):
                    W=bow.blend(w,field.jets(s,u,L),s,L,join)
                    res=assess([W]+collars,a,hard)
                    cache['held'].append(dict(physical=short(res),actual=res['actual'],peak=rescue.peak_info(W,s,u),
                             best_chain=parent.prev.rings.geom.chains(W[0],pathr),
                             hard_seam_error=abs(W[:,[0,-1]]-w[:,[0,-1]]).max(axis=(1,2,3)).tolist(),
                             archive=archive(f'bounded-meridian-world-{i}-{j}-{k}-{a}.npz',**dict(z,W=W))))
                    save()
        doc.update(status='complete',scope='Complete physical Bezier meridians and positive radial clocks under a common diameter bound. Both hard open collars and fixed references are retained. Signed contacts, curvature and registration are finite readouts; sampled through-point sums are diagnostics.');save()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));save();raise
if __name__=='__main__':main()
