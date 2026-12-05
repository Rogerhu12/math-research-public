"""Change the signed radial clock and Cartesian body after both real donor transports have finished."""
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

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_text());out=args.out;out.mkdir(exist_ok=True)
    o=cfg['world_clock'];old=cfg['donor_difference'];start=time.perf_counter_ns()
    doc=dict(status='reading the saved actual fields',old_proposals=0,old_shape_solves=0,old_metric_solves=0,bodies=[])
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
        prior=read('donor_return','summary');t0=n['t'][cfg['shifted']['ring']]
        mesh=n['jets'][:cfg['shifted']['ring']+1,:,::13];shoulder=np.moveaxis(mesh,1,0).reshape(6,-1,3)
        nl,_,_,kl,_=parent.diam.fit.W.geometry(shoulder);belt=shoulder[0,:mesh.shape[2]].copy();belt[:,2]=0.
        for i,b in enumerate(prior['bodies']):
            pre=str(i)+'_';p=read('pose_return',pre+'state');cap=p['cap'].tolist();S,H,theta,h,axis,_=cap
            L=float(p['L']);state=p['metric'];pose=np.asarray(b['pose']);top=cap.copy();top[1]+=pose[3];path_r=top[1]/5.
            env=read('pose_return',pre+'envelope'+str(b['selected']))
            hard=[int(z) for z in env['raw']];den=int(env['scale']);M=cfg['pose']['full_phase_cells']
            prof=parent.previous.ref.build.Profiles(parent.previous.ref.build.Edges(definition['controls'],Q(float(t0)),L,S,theta),p['knots'],10.42)
            if np.max(abs(state[0,::3]-1/L**2))>5e-14 or np.max(abs(state[0].reshape(-1,3)[:,1:]))>1e-14:
                raise ValueError('This change starts from a physical-arclength reference')
            law=BPoly(np.array([v@state[1] for v in prof.B]).T,prof.x);radial=iso.Radial(law,L)
            full=[read('donor_return',pre+'full'+str(j)) for j in (0,1)]
            thin=[read('donor_return',pre+'thin'+str(j)) for j in (0,1)]
            for g in full:
                if abs(float(g['base_length'])-L)>1e-12 or np.max(np.abs(g['pose']-pose))>1e-12 or np.any(g['scale']):
                    raise ValueError('The saved radial or physical registration is different')
            field=full[0];locked=field['locked'];knots=o['knots']
            def basis(g):
                return iso.Basis(g['x'],g['v'],old['knots'],old['modes'])
            train=basis(field);whole=field['W']
            tt,uu=np.meshgrid(np.linspace(0,theta,33),np.arange(111)*2*np.pi/111,indexing='ij')
            xp,nc=parent.prev.prior.old.old.actual_disk(S,H,h,int(axis),tt,uu)
            co,si=np.cos(pose[0]),np.sin(pose[0]);rot=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
            fixed=(np.vstack((shoulder[0],belt,(xp.reshape(-1,3)+p['shift'])@rot.T+pose[1:4])),
                   np.vstack((nl,nl[:len(belt)],nc.reshape(-1,3)@rot.T)))
            kh=max(float(abs(kl).max()),float(np.sqrt(1-h*h*np.sin(theta)**2)/(S*h*np.cos(theta))))
            path=b['held'][0]['chain'];diam=b['held'][0]['actual']
            pts=fit.sites(whole,[g['W'] for g in thin],path,diam)
            work=[whole]+[g['W'][:,:,::3] for g in thin]
            xx=[field['x'][:,None]]+[g['s'][:,::3]/L for g in thin]
            move,sigma,nu,linear=fit.direction(work,xx,L,train,radial,locked,knots,pts,path,diam,
                                              (fixed[0][::4],fixed[1][::4]),path_r,o['trust'])
            report=dict(cap=cap,pose=pose.tolist(),base_length=L,phase_index=b['selected'],linear=linear,clocks=[],trials=[],held=[],thin=[])
            doc['bodies'].append(report);save()
            accepted=0.;newlength=L
            if np.max(abs(np.r_[sigma,nu]))>1e-12:
                for fac in o['metric_amplitudes']:
                    z=check.certificate(prof,state,top,knots,fac*sigma,fac*nu,o['depth'],
                        hard,den,M,cfg['pose']['calibration_slopes'],parent.previous.ref.lower_by_phase)
                    report['clocks'].append(dict(amplitude=fac,**z));save()
                    if z['gauss_pass'] and z['phase_pass'] and not z['signed_mean']['strict']:
                        accepted=fac
                        nodes,weights=np.polynomial.legendre.leggauss(24);edges=np.r_[0.,knots,1.]
                        x=((edges[1:,None]+edges[:-1,None]+np.diff(edges)[:,None]*nodes)/2).ravel()
                        w=(np.diff(edges)[:,None]*weights/2).ravel()
                        newlength=float(L*(w@np.exp(fit.radial_basis(x,knots)@(fac*(sigma+nu)))))
                        break
            sg=accepted*sigma;nv=accepted*nu
            report.update(metric_amplitude=accepted,actual_reference_length=newlength,
                          sigma_coefficients=sg.tolist(),additional_lapse_coefficients=nv.tolist());save()
            cols=[fit.physical_columns(g,y,L,pts) for g,y in zip(work,xx)]
            best=None
            for amp in [0.]+o['world_amplitudes']:
                W=fit.move(whole,cols[0],amp*move);fr,B=fit.frame(W,L,train,radial,locked,knots)
                mt=fit.metric(fr,B,sg,nv);ac=parent.actual(W,(fixed[0][::4],fixed[1][::4]),kh)
                path=parent.prev.rings.geom.chains(W[0],path_r);peaks=[parent.peak(fit.move(g,c,amp*move)) for g,c in zip(work[1:],cols[1:])]
                score=(1.55*max(peaks+[ac['maximum_absolute_curvature']])*ac['radius']+
                    1.15*mt['log_stretch']+1.9*max(newlength-path['value'],0)/newlength+
                    1.55*max(t['penetration'] for t in ac['balls'])+2.2*max(ac['finite_diameter']/3.065-1,0))
                report['trials'].append(dict(amplitude=amp,score=score,metric=mt,actual=ac,thin=peaks,chain=path['value']))
                if ac['minimum_bearing_J']>0 and (best is None or score<best[0]):best=score,amp
                save()
            if best is None:raise ArithmeticError('No positive bearing chart among the candidates')
            _,amp=best;report['world_amplitude']=amp
            for j,g in enumerate(full):
                C=fit.physical_columns(g['W'],g['x'][:,None],L,pts);Y=fit.move(g['W'],C,amp*move)
                F,B=fit.frame(Y,L,basis(g),radial,locked,knots)
                report['held'].append(dict(metric=fit.metric(F,B,sg,nv),actual=parent.actual(Y,fixed,kh),
                    chain=parent.prev.rings.geom.chains(Y[0],path_r),source_seam=b['held'][j]['seam'],
                    endpoint_update=abs(Y[:,[0,-1]]-g['W'][:,[0,-1]]).max(axis=(1,2,3)).tolist(),
                    archive=archive(f'signed-world-and-clock-{i}-{j}.npz',W=Y,x=g['x'],v=g['v'],L=L,
                        knots=knots,sigma=sg,nu=nv,pose=pose,beta=b['beta'],locked=locked,
                        centers=pts,xyz=amp*move)));save()
            for j,g in enumerate(thin):
                C=fit.physical_columns(g['W'],g['s']/L,L,pts);Y=fit.move(g['W'],C,amp*move)
                report['thin'].append(dict(curvature=parent.peak(Y),archive=archive(f'signed-world-collar-{i}-{j}.npz',W=Y,s=g['s'],v=g['v'])));save()
        doc.update(status='complete',scope='Each adopted signed clock has directed curvature, two-ended mean screening and all hard phase comparisons. The full fixed-chart spectra, finite normal balls, shortest finite chains and the two independent collar probes are physical measurements.');save()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));save();raise
if __name__=='__main__':main()
