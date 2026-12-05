"""Change the whole position on each admitted frozen metric, using an annular separation potential and two-sided reach witnesses."""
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

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_text());out=args.out;out.mkdir(exist_ok=True)
    o=cfg['calibration'];start=time.perf_counter_ns()
    doc=dict(status='restoring the two frozen signed metrics and complete worlds',old_joint_solves=0,old_actions_repeated=0,bodies=[])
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
        prior=read('new_return','summary');ring=cfg['shifted']['ring'];t0=n['t'][ring]
        mesh=n['jets'][:ring+1,:,::13];shoulder=np.moveaxis(mesh,1,0).reshape(6,-1,3)
        nl,_,_,kl,_=parent.diam.fit.W.geometry(shoulder);belt=shoulder[0,:mesh.shape[2]].copy();belt[:,2]=0.
        for i,b in enumerate(prior['bodies']):
            pre=str(i)+'_';p=read('pose_return',pre+'state');cap=p['cap'].tolist();S,H,theta,h,axis,_=cap
            L=float(p['L']);target=b['actual_reference_length'];pose=np.asarray(b['pose']);pathr=(H+pose[3])/5.
            prof=parent.previous.ref.build.Profiles(parent.previous.ref.build.Edges(definition['controls'],Q(float(t0)),L,S,theta),p['knots'],10.42)
            law=BPoly(np.array([v@p['metric'][1] for v in prof.B]).T,prof.x);radial=iso.Radial(law,L)
            full=[read('new_return',pre+'full'+str(j)) for j in (0,1)]
            thin=[read('new_return',pre+'thin'+str(j)) for j in (0,1)]
            g0=full[0];sg=g0['sigma'];nv=g0['nu'];locked=g0['locked']
            for g in full:
                if np.max(abs(g['pose']-pose)) or np.max(abs(g['sigma']-sg)) or np.max(abs(g['nu']-nv)):
                    raise ValueError('One physical or metric registration changed')
            if max(abs(g0['knots']-o['clock_knots']))>0:raise ValueError('Different signed metric knots')
            tt,uu=np.meshgrid(np.linspace(0,theta,33),np.arange(111)*2*np.pi/111,indexing='ij')
            xp,nc=parent.prev.prior.old.old.actual_disk(S,H,h,int(axis),tt,uu)
            co,si=np.cos(pose[0]),np.sin(pose[0]);rot=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
            fixed=(np.vstack((shoulder[0],belt,(xp.reshape(-1,3)+p['shift'])@rot.T+pose[1:4])),
                   np.vstack((nl,nl[:len(belt)],nc.reshape(-1,3)@rot.T)))
            kh=max(float(abs(kl).max()),float(np.sqrt(1-h*h*np.sin(theta)**2)/(S*h*np.cos(theta))))
            work=g0['W'];x=g0['x'];u=g0['v']
            grids=[work]+[g['W'][:,:,::4] for g in thin];paired=[(g['s'][:,::4]/L,g['v'][:,::4]) for g in thin]
            sub=(fixed[0][::4],fixed[1][::4])
            prob=cone.Separation(grids,x,u,paired,L,radial,locked,sg,nv,o,sub,b['held'][0]['chain'],b['held'][0]['actual'],pathr)
            w,z,sol=prob.solve(True);rep=dict(cap=cap,fixed_reference_length=target,pose=pose.tolist(),cone=sol,
                 signed_metric=prior['bodies'][i]['clocks'][-1],trials=[],held=[],thin=[]);doc['bodies'].append(rep);save()
            best=None
            for amp in [0.]+o['amplitudes']:
                W=cone.move(work,prob.C[0],amp*w,L)
                cal,obs=cone.recalibrate(W,L,x,u,o,z)
                new=cone.measure(W,L,x,u,o,cal)
                f,B=fit.frame(W,L,iso.Basis(x,u,o['marked_knots'],o['marked_modes']),radial,locked,o['clock_knots'])
                metric=fit.metric(f,B,sg,nv)
                ac=parent.actual(W,sub,kh);path=parent.prev.rings.geom.chains(W[0],pathr)
                peaks=[parent.peak(cone.move(g,c,amp*w,L)) for g,c in zip(grids[1:],prob.C[1:])]
                score=(4.2*max(0.,1-new['sampled_crossing_lower']/target)+3.0*max(0.,1-path['value']/target)+
                       1.08*ac['radius']*max(peaks+[ac['maximum_absolute_curvature']])+1.15*metric['log_stretch']+
                       1.6*max(t['penetration'] for t in ac['balls'])+1.9*max(ac['finite_diameter']/3.065-1,0))
                rep['trials'].append(dict(amplitude=amp,score=score,actual=ac,metric=metric,calibration=new,scalar_solve=obs,
                     thin=peaks,short_chain=path['value']))
                if ac['minimum_bearing_J']>0 and (best is None or score<best[0]):best=(score,amp,cal)
                save()
            if best is None:raise ArithmeticError('No positive angular-height chart')
            _,amp,cal=best;rep['selected']=amp
            for j,g in enumerate(full):
                x,u=g['x'],g['v'];W=cone.move(g['W'],cone.field(x,u,o),amp*w,L)
                f,B=fit.frame(W,L,iso.Basis(x,u,o['marked_knots'],o['marked_modes']),radial,locked,o['clock_knots'])
                rep['held'].append(dict(metric=fit.metric(f,B,sg,nv),calibration=cone.measure(W,L,x,u,o,cal),
                   actual=parent.actual(W,fixed,kh),chain=parent.prev.rings.geom.chains(W[0],pathr),
                   prior_donor_seam=b['held'][j]['source_seam'],end_update=abs(W[:,[0,-1]]-g['W'][:,[0,-1]]).max(axis=(1,2,3)).tolist(),
                   archive=archive(f'calibrated-separation-world-{i}-{j}.npz',W=W,x=x,v=u,L=L,xyz=amp*w,scalar=cal,
                      sigma=sg,nu=nv,knots=g0['knots'],pose=pose,beta=g0['beta'],locked=locked)));save()
            for j,g in enumerate(thin):
                W=cone.move(g['W'],cone.field(g['s']/L,g['v'],o,True),amp*w,L)
                rep['thin'].append(dict(curvature=parent.peak(W),
                    archive=archive(f'calibrated-separation-collar-{i}-{j}.npz',W=W,s=g['s'],v=g['v'])));save()
        doc['status']='complete';doc['scope']='The finite gradient maxima and conditional short-chain upper reads are reported separately. A proof of minimum distance on the analytic surface requires an interval gradient bound over every chart cell.';save()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));save();raise
if __name__=='__main__':main()
