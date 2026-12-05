"""Fit the vertical metric of each real wide world by a rigid-section bend and recertify its new hard polar pose."""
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

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_text());out=args.out;out.mkdir(exist_ok=True)
    o=cfg['section_beam'];so=cfg['shell_bend'];op=cfg['world_clock'];mark=cfg['donor_difference'];start=time.perf_counter_ns()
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
        prior=read('separation_return','summary');beam_prior=read('beam_return','summary');ring=cfg['shifted']['ring'];t0=n['t'][ring];M=cfg['pose']['full_phase_cells']
        lower=check.mean.phase.lower_boxes(n,[1.,0.,.3,.8,0,1.],ring,1/512,M)
        mesh=n['jets'][:ring+1,:,::13];shoulder=np.moveaxis(mesh,1,0).reshape(6,-1,3)
        nl,_,_,kl,_=parent.diam.fit.W.geometry(shoulder);belt=shoulder[0,:mesh.shape[2]].copy();belt[:,2]=0.
        for i,b in enumerate(prior['bodies']):
            pre=str(i)+'_';p=read('pose_return',pre+'state');cap=p['cap'].tolist();S,H,theta,h,axis,_=cap;L=float(p['L'])
            ph=read('pose_return',pre+'envelope'+str(o['old_pose_indices'][i]))['phase'];iph=int(ph[0])*(M//int(ph[1]))
            if M%int(ph[1]):raise ValueError('Different angular registration')
            full=[read('separation_return',pre+'full'+str(j)) for j in (0,1)];thin=[read('separation_return',pre+'thin'+str(j)) for j in (0,1)]
            g=full[0];pose=g['pose'];shift=p['shift'];sg=g['sigma'];nu=g['nu'];ck=g['knots'].tolist();locked=g['locked']
            prof=parent.previous.ref.build.Profiles(parent.previous.ref.build.Edges(definition['controls'],Q(float(t0)),L,S,theta),p['knots'],10.42)
            law=BPoly(np.array([v@p['metric'][1] for v in prof.B]).T,prof.x);radial=iso.Radial(law,L)
            original=tilted.registered.gate.upper_rim(cap,1.,M)
            t,u0=np.meshgrid(np.linspace(0,theta,39),np.arange(137)*2*np.pi/137,indexing='ij')
            xcap,ncap=parent.prev.prior.old.old.actual_disk(S,H,h,int(axis),t,u0)
            co,si=np.cos(pose[0]),np.sin(pose[0]);R=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
            xcap=(xcap.reshape(-1,3)+shift)@R.T+pose[1:4];ncap=ncap.reshape(-1,3)@R.T
            kh=max(float(abs(kl).max()),float(np.sqrt(1-h*h*np.sin(theta)**2)/(S*h*np.cos(theta))))
            def hard(obj,step):
                X,N=obj.hard(xcap[::step],ncap[::step])
                return np.vstack((shoulder[0,::step],belt[::step],X)),np.vstack((nl[::step],nl[:len(belt):step],N))
            def objective(ac,pk,chain,haus,metric,target):
                short=max(0.,target-chain)/target
                over=max(0.,haus-chain)/target
                balls=max(z['penetration'] for z in ac['balls'])
                if chain>=1e5:return 1e4+metric['log_stretch']
                return (4.2*short+6.0*over+1.17*ac['radius']*max([ac['maximum_absolute_curvature']]+pk)+
                    2.1*max(0.,ac['finite_diameter']/3.065-1)+1.15*metric['log_stretch']+1.7*balls)
            ix=np.unique(np.r_[np.arange(0,len(g['x']),3),len(g['x'])-1]);x=g['x'][ix];u=g['v'][::3];W=g['W'][:,ix,::3]
            bas=iso.Basis(x,u,mark['knots'],mark['modes'])
            coarse=[z['W'][:,::3,::9] for z in thin]
            rep=dict(cap=cap,original_pose=pose.tolist(),records=[],finalists=[],held=[],thin=[]);doc['bodies'].append(rep);save()
            saved=beam_prior['bodies'][i];rows=saved['records']
            choose=[min(rows,key=lambda t:t['diameter']),min(rows,key=lambda t:t['score']),
                    min(rows,key=lambda t:t['coarse_curvature']),min(rows,key=lambda t:t['hausdorff']-t['chain'])]
            choose=list({r['index']:r for r in choose}.values())
            old_pole=(np.asarray(shift)+np.array([0.,0.,H]))@R.T+pose[1:4]
            rep.update(candidates=[],source_indices=[r['index'] for r in choose],shape_steps=[],stopped_before_geometry=0)
            if H+pose[3]-S*h+S*h*np.cos(theta)*np.cos(theta/h)<=o['z_interval'][1] or theta/h>=np.pi/2:
                raise ValueError('Cap is outside its constant rigid pose')
            for source in choose:
                for height in so['heights']:
                    obj=rescue.reheight(source['raw'],source['speed'],o,old_pole,height)
                    if min(obj.signs())<=0 or np.min(obj.speed)<=0:
                        rep['stopped_before_geometry']+=1;continue
                    moved=obj.hard(xcap,ncap)[0];pole=obj.hard(old_pole,old_pole)[0]
                    axis=np.r_[pole[:2]/max(np.linalg.norm(pole[:2]),1e-8),0.]
                    centers=[j*axis for j in so['center_offsets']]
                    def inner(c):
                        return max(1.429+np.linalg.norm(c),np.linalg.norm(moved-c,axis=1).max()+
                                   S*theta/76+S*np.sin(theta)*np.pi/137+.0003)
                    center=min(centers,key=inner);a0=inner(center);rmax=so['central_ball_radius']
                    if a0+.002>=rmax:rep['stopped_before_geometry']+=1;continue
                    for power in so['powers']:
                        shell=rescue.Shell(center,a0,rmax,power)
                        Y=shell.field(obj.field(W));fr,B=fit.frame(Y,L,bas,radial,locked,ck);met=fit.metric(fr,B,sg,nu)
                        ac=parent.actual(Y,hard(obj,15),kh);pk=[parent.peak(shell.field(obj.field(v))) for v in coarse]
                        hd,ch=tilted.span(Y,height/5)
                        score=objective(ac,pk,ch,hd,met,b['fixed_reference_length'])
                        rep['candidates'].append(dict(source=source['index'],raw=obj.raw.tolist(),speed=obj.speed.tolist(),
                            height=height,center=center.tolist(),identity=a0,power=power,curvature=max(pk+[ac['maximum_absolute_curvature']]),
                            hausdorff=hd,chain=ch,score=score,diameter=ac['finite_diameter'],metric=met['relative']))
            if not rep['candidates']:raise ValueError('No fresh pole and cap lay inside the physical ball')
            opts=rep['candidates'];leaders=[min(opts,key=lambda z:z['score']),min(opts,key=lambda z:z['curvature']),
                                                min(opts,key=lambda z:z['hausdorff']-z['chain'])]
            for t in sorted(opts,key=lambda z:z['score']):
                if t not in leaders:leaders.append(t)
                if len({id(v) for v in leaders})>=so['leaders']:break
            leaders=list({id(v):v for v in leaders}.values());chosen=None;fallback=None;save()
            for j,t in enumerate(leaders):
                obj=beam.Beam(t['raw'],t['speed'],o);shell=rescue.Shell(t['center'],t['identity'],so['central_ball_radius'],t['power'])
                captest=rescue.hard_upper(obj,cap,shift,pose,shell,so['cap_depth'])
                trial=dict(index=opts.index(t),hard_cap=captest,clock_checks=[])
                rep['finalists'].append(trial);save()
                if not captest['strict']:continue
                raw,den,env,hbox=beam.envelope(obj,lower,original,cap,pose,shift,iph,M)
                if not hbox.upper()<check.a(Q(31,20)):raise ValueError('Polar diameter alone exceeds the true waist budget')
                top=cap.copy();top[1]=np.nextafter(float(hbox.lower()),-np.inf);pathr=top[1]/5
                fallback=fallback or (t['score'],t,0.,b['fixed_reference_length'],False,pathr,trial)
                trial['envelope']=archive(f'capped-beam-envelope-{i}-{j}.npz',raw=np.array(raw),scale=den,phase=ph)
                for gamma in so['lapse_changes']:
                    z=check.certificate(prof,p['metric'],top,ck,sg,nu+gamma,5,raw,den,M,
                          cfg['pose']['calibration_slopes'],parent.previous.ref.lower_by_phase)
                    trial['clock_checks'].append(dict(gamma=gamma,**z));save()
                    if not(z['gauss_pass'] and z['phase_pass'] and not z['signed_mean']['strict']):continue
                    nodes,weights=np.polynomial.legendre.leggauss(18);edges=np.r_[0.,ck,1.]
                    gx=((edges[1:,None]+edges[:-1,None]+np.diff(edges)[:,None]*nodes)/2).ravel()
                    gw=(np.diff(edges)[:,None]*weights/2).ravel()
                    target=float(L*(gw@np.exp(fit.radial_basis(gx,ck)@(sg+nu+gamma))))
                    Y=shell.field(obj.field(g['W']));bas0=iso.Basis(g['x'],g['v'],mark['knots'],mark['modes'])
                    fr,B=fit.frame(Y,L,bas0,radial,locked,ck);m=fit.metric(fr,B,sg,nu+gamma)
                    ac=parent.actual(Y,hard(obj,3),kh);hd,ch=tilted.span(Y,pathr)
                    pk=[parent.peak(shell.field(obj.field(v['W'][:,:,::3]))) for v in thin]
                    score=objective(ac,pk,ch,hd,m,target);trial.update(target=target,score=score,gamma=gamma)
                    if chosen is None or score<chosen[0]:chosen=(score,t,gamma,target,True,pathr,trial)
                    break
            if chosen is None:chosen=fallback
            if chosen is None:raise ValueError('Whole-cap inclusion did not transfer to the directed bound')
            _,t,gamma,target,approved,pathr,final=chosen;obj=beam.Beam(t['raw'],t['speed'],o)
            shell=rescue.Shell(t['center'],t['identity'],so['central_ball_radius'],t['power'])
            hs=obj.signs(True)
            if min(hs)<=0:raise ValueError('The selected whole-strip certificate failed')
            rep.update(selected=t,admitted=approved,reference_length=target,gamma=gamma,strip_certificate=hs,
                       certified_cap=final['hard_cap'],hypothetical_reach_lower=pathr);save()
            fullW=[shell.field(obj.field(v['W'])) for v in full];thinW=[shell.field(obj.field(v['W'])) for v in thin]
            space=[np.meshgrid(v['x']*L,v['v'],indexing='ij') for v in full];thinspace=[(v['s'],v['v']) for v in thin]
            workcoords=[space[0]]+[(s[:,::3],u[:,::3]) for s,u in thinspace]
            region_history=[];used=0.;basefit=iso.Basis(g['x'],g['v'],mark['knots'],mark['modes'])
            def read_work(gr):
                fr,B=fit.frame(gr[0],L,basefit,radial,locked,ck);m=fit.metric(fr,B,sg,nu+gamma)
                ac=parent.actual(gr[0],hard(obj,3),kh);hd,ch=tilted.span(gr[0],pathr)
                peaks=[parent.peak(v) for v in gr[1:]];return dict(score=objective(ac,peaks,ch,hd,m,target),metric=m,
                        diameter=ac['finite_diameter'],bend=ac['maximum_absolute_curvature'],
                        balls=[v['penetration'] for v in ac['balls']],thin=peaks,chain=ch)
            for it in range(so['shape_steps']):
                grids=[fullW[0]]+[z[:,:,::3] for z in thinW];before=read_work(grids)
                diag=[rescue.peak_info(w,s,u) for w,(s,u) in zip(grids,workcoords)]
                room=so['position_allowance']-used
                if room<=1e-9:break
                regions,coef,sv=rescue.fit(grids,workcoords,L,so,room)
                sec=dict(before=before,peaks=diag,solver=sv,trials=[]);rep['shape_steps'].append(sec);save()
                if not len(coef) or abs(coef).max()<1e-8:break
                best=None
                for factor in so['amplitudes']:
                    trial=[rescue.change(w,s,u,regions,factor*coef) for w,(s,u) in zip(grids,workcoords)]
                    val=read_work(trial)
                    sec['trials'].append(dict(factor=factor,**val))
                    if val['score']+1e-7<before['score'] and (best is None or val['score']<best[0]):best=(val['score'],factor)
                if best is None:save();break
                f=best[1];used+=f*sv['position_budget'];sec.update(accepted=f,used_position_budget=used)
                for j,(s,u) in enumerate(space):fullW[j]=rescue.change(fullW[j],s,u,regions,f*coef)
                for j,(s,u) in enumerate(thinspace):thinW[j]=rescue.change(thinW[j],s,u,regions,f*coef)
                for w,v in zip(regions,f*coef):region_history.append([*w[:4],*w[4],*w[5],w[6],float(v)])
                save()
            exact_spent=Q(0)
            for row in region_history:
                _,_,ws,wu,cs,cu,nx,ny,nz,_,amp=map(lambda x:Q(float(x)),row)
                normal_upper=(1+nx*nx+ny*ny+nz*nz)/2
                exact_spent+=abs(amp)*normal_upper*Q(4**4,2*5**5)*((ws*cs)**2+(wu*cu)**2)
            total=Q(float(shell.limit))+exact_spent
            if total>=Q(31,20):raise ArithmeticError('The exact all-angle position radius exceeds the true waist budget')
            rep.update(global_radius_upper=np.nextafter(float(total),np.inf),exact_radius_fraction=str(total),native_shoulder_origin_bound=1.42724,
                       exact_open_lock=so['hard_lock'],local_patches=len(region_history))
            if rep['global_radius_upper']>=1.55:raise ArithmeticError('Position reserve exceeded the true waist diameter')
            for j,(Wj,v) in enumerate(zip(fullW,full)):
                mk=iso.Basis(v['x'],v['v'],mark['knots'],mark['modes']);fr,B=fit.frame(Wj,L,mk,radial,locked,ck)
                U=v['W'][:,-1]@obj.rotation.T;U[0]+=obj.translation
                rep['held'].append(dict(metric=fit.metric(fr,B,sg,nu+gamma),actual=parent.actual(Wj,hard(obj,1),kh),
                     chain=parent.prev.rings.geom.chains(Wj[0],pathr),peak=rescue.peak_info(Wj,*space[j]),
                     current_hard_seams=[abs(Wj[:,0]-v['W'][:,0]).max(axis=(1,2)).tolist(),abs(Wj[:,-1]-U).max(axis=(1,2)).tolist()],
                     archive=archive(f'bounded-section-wide-world-{i}-{j}.npz',W=Wj,x=v['x'],v=v['v'],L=L,
                         beam=t['raw'],speed=t['speed'],old_pose=pose,R=obj.rotation,translation=obj.translation,beta=v['beta'],
                         sigma=sg,nu=nu+gamma,knots=ck,locked=locked,regions=np.asarray(region_history),center=shell.center,
                         inner=shell.inner,limit=shell.limit,power=shell.k)));save()
            for j,(Wj,v) in enumerate(zip(thinW,thin)):
                rep['thin'].append(dict(peak=rescue.peak_info(Wj,*thinspace[j]),
                       archive=archive(f'bounded-section-physical-collar-{i}-{j}.npz',W=Wj,s=v['s'],v=v['v'])));save()
        doc.update(status='complete',scope='A global radial compactification and explicit uniform value budgets enforce the diameter. The rigid pole moves and whole analytic cap identity are checked separately. The true physical tensors, directed clock gates, conditional crossing chains and finite ordered-ball and curvature extrema are reported for both retained openings.');save()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));save();raise
if __name__=='__main__':main()
