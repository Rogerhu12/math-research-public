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

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_text());out=args.out;out.mkdir(exist_ok=True)
    o=cfg['section_beam'];op=cfg['world_clock'];mark=cfg['donor_difference'];start=time.perf_counter_ns()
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
        prior=read('separation_return','summary');ring=cfg['shifted']['ring'];t0=n['t'][ring];M=cfg['pose']['full_phase_cells']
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
            if n['jets'][:ring+1,0][...,2].max()>=o['z_interval'][0]:
                raise ArithmeticError('The starting physical shoulder is outside the identity interval')
            hard_floor=H+pose[3]-S*h+S*h*np.cos(theta)*np.cos(theta/h)
            if hard_floor<=o['z_interval'][1] or theta/h>=np.pi/2:
                raise ArithmeticError('The full receiving cap must lie in the rigid interval')
            F,B=fit.frame(W,L,bas,radial,locked,ck);K=F[3]*np.stack((np.exp(-B@(sg+nu)),np.exp(-B@sg)),axis=1)[:,:,None]
            P=iso.geometry(W,L)[0];df=(cone.scalar_basis(x,u,cfg['calibration'])@g['scalar'])*b['fixed_reference_length']/g['scalar'][-1]
            old_pole=(np.asarray(shift)+np.array([0.,0.,H]))@R.T+pose[1:4]
            rep['proposals']=0;rep['irregular']=0;rep['outside_pole_budget']=0
            for j,(raw,weight) in enumerate(beam.candidates(dict(o,seed=o['seed']+i))):
                obj=beam.fit(raw,W,K,P,df,o,weight);rep['proposals']+=1
                signs=obj.signs()
                if min(signs)<=1e-5:rep['irregular']+=1;continue
                pole=old_pole@obj.rotation.T+obj.translation
                if not 1.23<pole[2]<1.598:rep['outside_pole_budget']+=1;continue
                Y=obj.field(W);fr,B=fit.frame(Y,L,bas,radial,locked,ck);m=fit.metric(fr,B,sg,nu)
                ac=parent.actual(Y,hard(obj,16),kh);pk=[parent.peak(obj.field(q)) for q in coarse]
                hd,ch=tilted.span(Y,pole[2]/5)
                score=objective(ac,pk,ch,hd,m,b['fixed_reference_length'])
                rep['records'].append(dict(index=j,raw=raw.tolist(),speed=obj.speed.tolist(),potential_weight=weight,
                    score=score,coarse_curvature=max(pk+[ac['maximum_absolute_curvature']]),diameter=ac['finite_diameter'],
                    max_ball=max(z['penetration'] for z in ac['balls']),hausdorff=hd,chain=ch,metric=m['relative'],
                    bearing=ac['minimum_bearing_J'],pole=pole.tolist(),orientation=float(2*np.arctan(raw[1]))))
            if not rep['records']:raise ValueError('No admissible rigid-section field remained')
            ordered=sorted(rep['records'],key=lambda z:z['score'])
            leaders=[ordered[0],min(rep['records'],key=lambda z:z['hausdorff']-z['chain']),
                    min(rep['records'],key=lambda z:z['coarse_curvature'])]
            for t in ordered:
                if all(t['index']!=z['index'] for z in leaders):leaders.append(t)
                if len(set(z['index'] for z in leaders))>=o['leaders']:break
            leaders=list({z['index']:z for z in leaders}.values());save()
            chosen=None
            for t in leaders:
                obj=beam.Beam(t['raw'],t['speed'],o);top=cap.copy()
                raw,den,env,pole_height=beam.envelope(obj,lower,original,cap,pose,shift,iph,M)
                top[1]=np.nextafter(float(pole_height.lower()),-np.inf)
                if not pole_height.upper()<check.a(Q(8,5)):raise ValueError('The fixed 25/8 hard turn budget must include the entire pole interval')
                trial=dict(index=t['index'],speed=t['speed'],clock_checks=[],pole_height=str(pole_height),envelope=archive(f'rigid-section-phase-{i}-{t["index"]}.npz',
                    costs=np.array(raw),scale=den,field=t['raw'],speed=t['speed'],phase=ph))
                rep['finalists'].append(trial);save()
                for gamma in o['lapse_changes']:
                    z=check.certificate(prof,p['metric'],top,ck,sg,nu+gamma,5,raw,den,M,
                         cfg['pose']['calibration_slopes'],parent.previous.ref.lower_by_phase)
                    trial['clock_checks'].append(dict(interior_log_lapse=gamma,**z));save()
                    if not(z['gauss_pass'] and z['phase_pass'] and not z['signed_mean']['strict']):continue
                    nodes,weights=np.polynomial.legendre.leggauss(18);edges=np.r_[0.,ck,1.]
                    gx=((edges[1:,None]+edges[:-1,None]+np.diff(edges)[:,None]*nodes)/2).ravel()
                    gw=(np.diff(edges)[:,None]*weights/2).ravel()
                    target=float(L*(gw@np.exp(fit.radial_basis(gx,ck)@(sg+nu+gamma))))
                    Y=obj.field(g['W']);bas0=iso.Basis(g['x'],g['v'],mark['knots'],mark['modes'])
                    fr,B=fit.frame(Y,L,bas0,radial,locked,ck);m=fit.metric(fr,B,sg,nu+gamma);ac=parent.actual(Y,hard(obj,3),kh)
                    hd,ch=tilted.span(Y,top[1]/5);pk=[parent.peak(obj.field(q['W'][:,:,::3])) for q in thin]
                    score=objective(ac,pk,ch,hd,m,target)
                    trial.update(admitted_gamma=gamma,admitted_length=target,score=score,work=ac,metric=m,hausdorff=hd,chain=ch,thin=pk)
                    if chosen is None or score<chosen[0]:chosen=(score,t,gamma,target,True)
                    break
            if chosen is None:
                t=leaders[0];chosen=(t['score'],t,0.,b['fixed_reference_length'],False)
            _,t,gamma,target,approved=chosen;obj=beam.Beam(t['raw'],t['speed'],o)
            rr,tt=obj.strict_rigid();hs=obj.signs(True)
            if min(hs)<=0:raise ValueError('Whole-strip positive symmetric derivative failed its rational control certificate')
            pole=old_pole@obj.rotation.T+obj.translation
            # The radius for actual path readings uses the same lower pole-height bound as the directed final gate.
            row=next(q for q in rep['finalists'] if q['index']==t['index'])
            import flint
            path_radius=np.nextafter(float(flint.arb(row['pole_height']).lower())/5.,-np.inf)
            rep.update(selected=t['index'],raw=t['raw'],speed=t['speed'],pole=pole.tolist(),admitted=approved,
                 reference_length=target,extra_log_lapse=gamma,strip=o['horizontal_strip'],strip_certificate_lower=hs,
                 upper_rotation=[[str(v) for v in row] for row in rr],upper_translation=[str(v) for v in tt]);save()
            for j,gq in enumerate(full):
                Y=obj.field(gq['W']);bas0=iso.Basis(gq['x'],gq['v'],mark['knots'],mark['modes'])
                fr,B=fit.frame(Y,L,bas0,radial,locked,ck);m=fit.metric(fr,B,sg,nu+gamma)
                U=gq['W'][:,-1].copy();U=U@obj.rotation.T;U[0]=obj.hard(gq['W'][0,-1],gq['W'][1,-1])[0]
                rep['held'].append(dict(metric=m,actual=parent.actual(Y,hard(obj,1),kh),
                    chain=parent.prev.rings.geom.chains(Y[0],path_radius),
                    current_hard_seams=[abs(Y[:,0]-gq['W'][:,0]).max(axis=(1,2)).tolist(),abs(Y[:,-1]-U).max(axis=(1,2)).tolist()],
                    original_strip_extent=float(abs(gq['W'][0]@obj.e-obj.p).max()),
                    archive=archive(f'complete-rigid-section-wide-world-{i}-{j}.npz',W=Y,x=gq['x'],v=gq['v'],L=L,
                            beam=t['raw'],speed=t['speed'],old_pose=pose,rotation=obj.rotation,translation=obj.translation,beta=gq['beta'],sigma=sg,nu=nu+gamma,knots=ck,locked=locked)));save()
            for j,gq in enumerate(thin):
                Y=obj.field(gq['W']);rep['thin'].append(dict(curvature=parent.peak(Y),
                    archive=archive(f'rigid-section-physical-collar-{i}-{j}.npz',W=Y,s=gq['s'],v=gq['v'])));save()
        doc.update(status='complete',scope='The exact rigid-section map is one-to-one on its certified convex spatial strip and rigid on both hard collars. Full continuous containment of the seed in that strip is a separate condition. The two radial references and the fully recomputed finite physical tests use the new cap pose and the actual selected meridians.');save()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));save();raise
if __name__=='__main__':main()
