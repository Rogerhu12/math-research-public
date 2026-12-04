"""Re-register each actual earlier shoulder by both harmonic fluxes and fit fresh interior spatial bends."""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import time
import numpy as np
from scipy.interpolate import BPoly
import r938_compute_the_annular_harmonic_coordinates_both_hard_boundary_fluxes_and_their_spatial_variations as iso
import r938_change_the_world_position_using_the_variations_of_both_harmonic_boundary_fluxes_and_the_marked_annular_metric as shape
import r938_fit_the_full_earlier_wide_world_after_matching_its_donors_on_common_spatial_rays_and_releasing_its_horizontal_centers as parent

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_text());out=args.out;out.mkdir(exist_ok=True)
    o=cfg['harmonic'];start=time.perf_counter_ns()
    doc=dict(status='reconstructing',old_affine_directions=0,old_pose_proposals=0,bodies=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def read(slot,key):
        pin=cfg[slot][key];f=args.input/slot/pin['name'];raw=f.read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('unregistered input')
        if f.suffix=='.json':return json.loads(raw)
        with np.load(f,allow_pickle=False) as a:return {k:a[k] for k in a.files}
    def archive(name,**data):
        file=out/name;np.savez_compressed(file,**data);b=file.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        native=read('native','samples');definition=read('native','definition');ring=cfg['shifted']['ring']
        mesh=native['jets'][:ring+1,:,::13];shoulder=np.moveaxis(mesh,1,0).reshape(6,-1,3);n,_,_,lk,_=parent.diam.fit.W.geometry(shoulder)
        belt=shoulder[0,:mesh.shape[2]].copy();belt[:,2]=0.;old=read('affine_return','summary')
        for i,previous in enumerate(old['bodies']):
            pre=str(i)+'_';p=read('world_return',pre+'selected')
            cap=p['cap'].tolist();S,H,theta,h,axis,_=cap;L=float(p['L']);shift=p['shift']
            if cap!=previous['cap'] or L!=previous['L']:raise ValueError('parent identity mismatch')
            prof=parent.previous.ref.build.Profiles(parent.previous.ref.build.Edges(definition['controls'],Fraction(float(native['t'][ring])),L,S,theta),p['metric_knots'],10.42)
            law=BPoly(np.array([v@p['metric'][1] for v in prof.B]).T,prof.x);radial=iso.Radial(law,L)
            tt,uu=np.meshgrid(np.linspace(0,theta,33),np.arange(111)*2*np.pi/111,indexing='ij')
            X,N=parent.prev.prior.old.old.actual_disk(S,H,h,int(axis),tt,uu)
            fixed=(np.vstack((shoulder[0],belt,X.reshape(-1,3)+shift)),np.vstack((n,n[:len(belt)],N.reshape(-1,3))))
            grids=[read('affine_return',pre+'full'+str(j)) for j in (0,1)]
            X0=[g['W'] for g in grids];kh=previous['hard_peak']
            thin=[read('affine_return',pre+'probe'+str(j)) for j in (0,1)]
            argsB=(o['radial_breaks'],o['angular_modes'])
            bases=[iso.Basis(g['y'],g['u'],*argsB) for g in grids]
            B=[shape.basis_values(g['y'],g['u'],o['spatial_breaks'],o['spatial_modes']) for g in grids]
            # The first layout alone sets the physical direction and its accepted amplitude.
            sl=o['stride'];ug=grids[0]['u'][::sl]
            if len(grids[0]['u'])%sl:raise ValueError('the training stride must preserve periodicity')
            train=iso.Basis(grids[0]['y'],ug,*argsB);W0=X0[0][:,:,::sl];trainB=B[0][:,:,::sl]
            z=np.zeros((B[0].shape[-1],3));body=dict(cap=cap,L=L,reference_modulus=radial.T,initial=[],steps=[],held=[])
            doc['bodies'].append(body)
            def diagnostics(W,bs):
                f=iso.Harmonic(W,L,bs,radial);q=iso.Harmonic(W,L,bs,radial,True);scale,usage=q.safe_scale()
                r,_=q.record(W,L,bs,scale);ff,_=f.record(W,L,bs)
                k=float(abs(shape.curvature(W)[3]).max())
                score=1.35*r['maximum_absolute_log_stretch']+.32*np.sqrt(np.mean((np.array(ff['flux_density_minmax'])-1)**2))+.86*k*H/5
                return float(score),r,ff,k
            startscore,startlocked,startfree,k0=diagnostics(W0,train)
            body['initial_train']=dict(score=startscore,locked=startlocked,free=startfree,peak=k0);save()
            for fam in o['steps']:
                W=shape.move(W0,trainB,z,L);step,record=shape.make_direction(W,L,train,radial,trainB,fam)
                base=diagnostics(W,train)[0];best=base;take=0.
                record['trials']=[]
                for amp in o['amplitudes']:
                    V=shape.move(W0,trainB,z+amp*step,L)
                    score,reg,con,k=diagnostics(V,train)
                    record['trials'].append(dict(amplitude=amp,score=score,fixed=reg['fixed_metric_error'],peak=k,flux=con['flux_density_minmax']))
                    if score<best-1e-9 and reg['minimum_jacobian']>0:best=score;take=amp
                z+=take*step;record['accepted']=take;body['steps'].append(record);save()
            for label,coef in [('parent',np.zeros_like(z)),('moved',z)]:
                trainW=shape.move(W0,trainB,coef,L)
                free=iso.Harmonic(trainW,L,train,radial);locked=iso.Harmonic(trainW,L,train,radial,True)
                alpha,spec=locked.safe_scale()
                for j,(Wbase,g,bb,ss) in enumerate(zip(X0,grids,bases,B)):
                    W=shape.move(Wbase,ss,coef,L);fr,fc=free.record(W,L,bb)
                    lr,lc=locked.record(W,L,bb,alpha)
                    seam=abs(W[:,[0,-1]]-Wbase[:,[0,-1]]).max(axis=(1,2,3)).tolist()
                    state=dict(free=fr,locked=lr,locked_factor=alpha,global_coefficient_norm=spec,physical_seam_change=seam,
                        actual=parent.actual(W,fixed,kh),chain=parent.prev.rings.geom.chains(W[0],H/5))
                    if label=='moved':
                        state['archive']=archive(f'new-harmonic-wide-world-{i}-{j}.npz',W=W,x=g['y'],v=g['u'],coeff=coef,
                            free_coeff=free.coeff,locked_coeff=locked.coeff*alpha,free_coordinates=fc,locked_coordinates=lc,T=free.T,L=L)
                    body['initial' if label=='parent' else 'held'].append(state);save()
            body['thin']=[]
            for g in thin:
                values=shape.basis_values(g['s']/L,g['u'][None,:],o['spatial_breaks'],o['spatial_modes'],True)
                W=shape.move(g['W'],values,z,L)
                body['thin'].append(dict(peak=parent.peak(W),change=float(abs(W-g['W']).max())))
            save()
        doc['status']='complete';doc['scope']='The finite harmonic fits test both original hard-boundary fluxes and phase traces. The globally derivative-limited locked charts are the identity in the original labels on two open collars. The spatial trials move the surface; the original registered radial metric is held fixed on each branch. Energy and world readings use actual sampled jets.';save()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));save();raise

if __name__=='__main__':main()
