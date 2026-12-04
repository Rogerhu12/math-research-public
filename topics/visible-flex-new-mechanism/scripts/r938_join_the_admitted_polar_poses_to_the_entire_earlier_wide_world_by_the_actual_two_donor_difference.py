"""Join earlier polar bodies by the actual difference of the two upper donors and compare admissible radial conformal enlargements."""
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

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_text());out=args.out;out.mkdir(exist_ok=True)
    o=cfg['donor_difference'];start=time.perf_counter_ns()
    doc=dict(status='reading original physical fields and admitted poses',old_pose_proposals=0,old_shape_directions=0,bodies=[])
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
        oldposes=read('pose_return','summary');ring=cfg['shifted']['ring'];t0=n['t'][ring]
        mesh=n['jets'][:ring+1,:,::13];shoulder=np.moveaxis(mesh,1,0).reshape(6,-1,3);nl,_,_,kl,_=parent.diam.fit.W.geometry(shoulder)
        belt=shoulder[0,:mesh.shape[2]].copy();belt[:,2]=0.
        for i,old in enumerate(oldposes['bodies']):
            pre=str(i)+'_';p=read('pose_return',pre+'state');cap=p['cap'].tolist();S,H,theta,h,axis,_=cap;shift=p['shift']
            L=float(p['L']);L0=float(p['oldL']);state=p['metric']
            if old['L']!=L or cap!=old['cap']:raise ValueError('pose return registration changed')
            prof=parent.previous.ref.build.Profiles(parent.previous.ref.build.Edges(definition['controls'],Q(float(t0)),L,S,theta),p['knots'],10.42)
            law=BPoly(np.array([v@state[1] for v in prof.B]).T,prof.x);radial=iso.Radial(law,L)
            nsource=parent.port.cap_source(cap)
            def donor(t,v):
                W=nsource(t,v);W[0]+=shift;return W
            grids=[read('energy_return',pre+'full'+str(j)) for j in (0,1)]
            thin=[read('energy_return',pre+'thin'+str(j)) for j in (0,1)]
            tt,uu=np.meshgrid(np.linspace(0,theta,33),np.arange(111)*2*np.pi/111,indexing='ij')
            xp,nc=parent.prev.prior.old.old.actual_disk(S,H,h,int(axis),tt,uu)
            kh=max(float(abs(kl).max()),float(np.sqrt(1-h*h*np.sin(theta)**2)/(S*h*np.cos(theta))))
            body=dict(cap=cap,old_length=L0,admitted_length=L,hard_pose_windows=[],trials=[],held=[],thin=[],new_clocks=[])
            doc['bodies'].append(body);save()
            oldtab=parent.previous.ref.phase.cells(prof,state,5,Q(1,5))
            poses=[]
            for j,rep in enumerate(old['hard_candidates']):
                if j==old['winner']:
                    rec=rep['clocks'][-1]
                    assert rec['L']==L and rec['full_phase'] and not rec['signed_mean_excludes']
                else:
                    paid=next((rr for rr in rep['clocks'] if rr['L']==L),None)
                    if paid:rec=paid
                    else:
                        ev=read('pose_return',pre+'envelope'+str(j));M=cfg['pose']['full_phase_cells']
                        passed,gap,where=parent.previous.ref.lower_by_phase(oldtab,prof.bounds[1][1][0],M,[int(value) for value in ev['raw']],int(ev['scale']),cfg['pose']['calibration_slopes'])
                        top=cap.copy();top[1]+=rep['world_pose'][3]
                        signed=parent.previous.ref.mean.transport(prof,state,top,Q(1,5),Q(0),5,5)
                        rec=dict(L=L,full_phase=passed,gap=gap,offset=where,signed_mean_excludes=signed['strict'])
                body['hard_pose_windows'].append(dict(index=j,**rec))
                if rec['full_phase'] and not rec['signed_mean_excludes']:poses.append((j,rep))
            best=None
            for j,rep in poses:
                c=np.array(rep['world_pose']);b,N=rep['phase'];beta=2*np.pi*b/N
                if beta>np.pi:beta-=2*np.pi
                co,si=np.cos(c[0]),np.sin(c[0]);rot=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
                fixed=(np.vstack((shoulder[0],belt,(xp.reshape(-1,3)+shift)@rot.T+c[1:4])),np.vstack((nl,nl[:len(belt)],nc.reshape(-1,3)@rot.T)))
                for m,recipe in enumerate(o['recipes']):
                    f=grids[0];v=f['v'][::3]
                    W,s,floor=patch.posed(f['W'][:,:,::3],donor,L0*f['x'][:,None],v[None,:],L0,L,c,beta,recipe)
                    y=s[:,0]/L;y[0]=0.;y[-1]=1.
                    act=parent.actual(W,(fixed[0][::4],fixed[1][::4]),kh)
                    path=parent.prev.rings.geom.chains(W[0],(H+c[3])/5)
                    peaks=[]
                    for g in thin:
                        Y,_,_=patch.posed(g['W'][:,:,::5],donor,L0*g['x'][:,::5],g['v'][:,::5],L0,L,c,beta,recipe)
                        peaks.append(parent.peak(Y))
                    basis=iso.Basis(y,v,o['knots'],o['modes']);har=iso.Harmonic(W,L,basis,radial,True);alpha,_=har.safe_scale()
                    stat,_=har.record(W,L,basis,alpha)
                    score=(1.22*max([act['maximum_absolute_curvature']]+peaks)*act['radius']+1.43*stat['maximum_absolute_log_stretch']+
                        1.8*max(o['diameter_floor'] and act['finite_diameter']/o['diameter_floor']-1,0)+1.64*max(1-path['value']/L,0)+
                        1.23*max(a['penetration'] for a in act['balls']))
                    body['trials'].append(dict(pose_index=j,recipe=m,score=score,physical=act,thin=peaks,path=path['value'],locked=stat))
                    if best is None or score<best[0]:
                        best=(score,j,m,c,beta,fixed)
                    save()
            if best is None:raise ArithmeticError('no admitted material pose on the pinned clock')
            _,j,m,c,beta,fixed=best;recipe=o['recipes'][m];body.update(selected=j,recipe=m,beta=beta,pose=c.tolist())
            W,s,_=patch.posed(grids[0]['W'][:,:,::3],donor,L0*grids[0]['x'][:,None],grids[0]['v'][None,::3],L0,L,c,beta,recipe)
            y=s[:,0]/L;y[0]=0.;y[-1]=1.;v=grids[0]['v'][::3]
            basis=iso.Basis(y,v,o['knots'],o['modes']);fit=iso.Harmonic(W,L,basis,radial,True);alpha,_=fit.safe_scale()
            coord=iso.coordinates(basis,radial,fit.coeff*alpha);chosen,wstat=patch.temporal_profile(fit.info[0],coord,radial,law,L,o['scale_knots'])
            top=cap.copy();top[1]+=c[3]
            accepted=np.zeros_like(chosen)
            for factor in (1.,.5,.20,.06,.015):
                if not chosen.any():break
                b=scale.certificate(prof,state,top,o['scale_knots'],chosen*factor,5)
                body['new_clocks'].append(dict(factor=factor,**b))
                if b['gauss_pass'] and not b['signed_mean']['strict']:
                    accepted=chosen*factor;break
            body['scale_control']=accepted.tolist();body['unrestricted_fit']=chosen.tolist()
            for q,g in enumerate(grids):
                W,s,_=patch.posed(g['W'],donor,L0*g['x'][:,None],g['v'][None,:],L0,L,c,beta,recipe)
                y=s[:,0]/L;y[0]=0.;y[-1]=1.;v=g['v']
                bx=iso.Basis(y,v,o['knots'],o['modes']);pos=iso.coordinates(bx,radial,fit.coeff*alpha)
                A=iso.geometry(W,L)[0];_,stat=patch.temporal_profile(A,pos,radial,law,L,o['scale_knots'],accepted)
                tar=donor(np.ones_like(v),v+beta);co,si=np.cos(c[0]),np.sin(c[0]);rot=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
                tar=tar@rot.T;tar[0]+=c[1:4]
                seam=[abs(W[:,0]-g['W'][:,0]).max(axis=(1,2)).tolist(),abs(W[:,-1]-tar).max(axis=(1,2)).tolist()]
                body['held'].append(dict(metric=stat,actual=parent.actual(W,fixed,kh),chain=parent.prev.rings.geom.chains(W[0],top[1]/5),seam=seam,
                    archive=archive(f'donor-difference-wide-field-{i}-{q}.npz',W=W,x=y,v=v,base_length=L,scale=accepted,pose=c,beta=beta,locked=alpha*fit.coeff)));save()
            for q,g in enumerate(thin):
                W,s,_=patch.posed(g['W'],donor,L0*g['x'],g['v'],L0,L,c,beta,recipe)
                body['thin'].append(dict(curvature=parent.peak(W),archive=archive(f'donor-difference-wide-collar-{i}-{q}.npz',W=W,s=s,v=g['v'])));save()
        doc.update(status='complete',scope='The actual marked difference of the two donor pieces, continued into their common valid band, changes the complete world. Only hard poses and radial metrics passing both gates are used. Every new radial enlargement is tested against the signed mean and full Gauss bound. The two independent spatial measurements and the finite collar jets have separate scope.');save()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));save();raise
if __name__=='__main__':main()
