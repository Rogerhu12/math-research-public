"""Compare the same two global marked energy trials on three layouts, then change actual collars and the full annulus."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
import r938_compute_the_two_marked_annular_trial_energies_their_exact_boundary_pairing_and_their_physical_stresses as trial
import r938_move_the_two_real_earlier_wide_collars_and_the_complete_annulus_using_both_marked_energies_and_normal_balls as step
import r938_change_the_world_position_using_the_variations_of_both_harmonic_boundary_fluxes_and_the_marked_annular_metric as shape
import r938_fit_the_full_earlier_wide_world_after_matching_its_donors_on_common_spatial_rays_and_releasing_its_horizontal_centers as parent

def main():
    ap=argparse.ArgumentParser()
    for key in ('config','input','out'):ap.add_argument('--'+key,required=True,type=Path)
    args=ap.parse_args();out=args.out;out.mkdir(exist_ok=True)
    cfg=json.loads(args.config.read_text());o=cfg['marked_trials'];start=time.perf_counter_ns()
    doc=dict(status='reading both actual registered annuli',previous_harmonic_steps=0,bodies=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def read(slot,key):
        pin=cfg[slot][key];f=args.input/slot/pin['name'];raw=f.read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('wrong physical input')
        if f.suffix=='.json':return json.loads(raw)
        with np.load(f,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def archive(name,**data):
        f=out/name;np.savez_compressed(f,**data);raw=f.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    save()
    try:
        n=read('native','samples');ring=cfg['shifted']['ring'];mesh=n['jets'][:ring+1,:,::13]
        shoulder=np.moveaxis(mesh,1,0).reshape(6,-1,3);ln,_,_,lk,_=parent.diam.fit.W.geometry(shoulder)
        belt=shoulder[0,:mesh.shape[2]].copy();belt[:,2]=0
        old=read('harmonic_return','summary')
        for i,oldbody in enumerate(old['bodies']):
            pre=str(i)+'_';p=read('world_return',pre+'selected');S,H,th,h,axis,_=oldbody['cap'];L=oldbody['L']
            if list(p['cap'])!=list(oldbody['cap']) or L!=float(p['L']):raise ValueError('different hard pieces')
            Xs=[];tpar=[];thin=[];tgrid=[]
            for j in (0,1):
                f=read('harmonic_return',pre+'full'+str(j));Xs.append(f['W']);tpar.append((f['x'],f['v']))
                g=read('affine_return',pre+'probe'+str(j))
                x=g['s']/L;u=np.broadcast_to(g['u'][None,:],x.shape)
                oc=shape.basis_values(x,u,cfg['harmonic']['spatial_breaks'],cfg['harmonic']['spatial_modes'],True)
                D=shape.move(g['W'],oc,f['coeff'],L);thin.append(D);tgrid.append((x,u))
            tt,uu=np.meshgrid(np.linspace(0,th,33),np.arange(111)*2*np.pi/111,indexing='ij')
            xp,npole=parent.prev.prior.old.old.actual_disk(S,H,h,int(axis),tt,uu)
            fixed=(np.vstack((shoulder[0],belt,xp.reshape(-1,3)+p['shift'])),np.vstack((ln,ln[:len(belt)],npole.reshape(-1,3))))
            hard_k=max(float(abs(lk).max()),float(np.sqrt(1-h*h*np.sin(th)**2)/(S*h*np.cos(th))))
            small=(fixed[0][::5],fixed[1][::5]);A0=Xs[0];xx,vv=tpar[0];u=vv[::3]
            if len(vv)%3:raise ValueError('angular stride changes the period')
            work=A0[:,:,::3];ids=[0,1]
            om=(o['trial_knots'],o['trial_modes'])
            bw=trial.MeanBoundaryBasis(xx,u,*om)
            bh=[trial.MeanBoundaryBasis(x,v,*om) for x,v in tpar]
            patches=[]
            for D,(x,v) in zip(thin,tgrid):
                patches.extend(step.pick_patches(D,x,v,L,o['local_caps'],'thin'))
            xm,vm=np.meshgrid(xx,u,indexing='ij')
            patches.extend(step.pick_patches(work,xm,vm,L,o['main_caps'],'main'))
            sw=step.columns(xx,u,o,patches)
            # Use all physical positions for the held reading. Only a fresh independent
            # angular subset of the dense collar arrays enters the variation solve.
            st=[step.columns(x[:,::3],v[:,::3],o,patches,True) for x,v in tgrid]
            W0=[work]+[d[:,:,::3] for d in thin];C=[sw]+st;z=np.zeros(sw.shape[-2])
            r=oldbody['held'][1]['actual']['finite_diameter']/10
            br=dict(cap=oldbody['cap'],L=L,patches=patches,steps=[],base=[],end=[],thin=[]);doc['bodies'].append(br);save()
            def test(c):
                V=[step.add(w,g,c,L) for w,g in zip(W0,C)]
                model=trial.Pair(V[0],L,bw,trial.UnitInterval())
                path=parent.prev.rings.geom.chains(V[0][0],H/5)
                k=[parent.peak(w) for w in V]
                pen=step.contacts(V[0],small,r,8)[0]
                report=model.report
                score=(o['score_bend']*max(k)*r+o['score_path']*max(0,1-path['value']/L)+
                    o['score_energy']*report['sample_obstruction']+o['score_balls']*max(0,float(np.max(pen))))
                return score,dict(energy=report,k=k,penetration=float(np.max(pen)),path=path['value']),path
            for op in o['schedules']:
                base,record,path=test(z)
                V=[step.add(w,g,z,L) for w,g in zip(W0,C)]
                d,diag=step.direction(V,C,path,L,small,r,H/5,op,bw);win=base;chosen=0.
                diag.update(initial_score=base,trials=[])
                for amp in o['amplitudes']:
                    val,rep,_=test(z+amp*d);diag['trials'].append(dict(amplitude=amp,score=val,**rep))
                    if val<win-1e-9:win=val;chosen=amp
                z+=chosen*d;diag['accepted']=chosen;br['steps'].append(diag);save()
            # The same two fitted trial functions are then read on each held layout.
            for key,coef in [('base',0*z),('end',z)]:
                tr=trial.Pair(step.add(work,sw,coef,L),L,bw,trial.UnitInterval())
                br[key+'_work']=tr.report
                for j in ids:
                    x,v=tpar[j];sp=step.columns(x,v,o,patches)
                    V=step.add(Xs[j],sp,coef,L);report,_,_=trial.read(V,L,bh[j],trial.UnitInterval(),tr.coeff,tr.lam)
                    row=dict(energies=report,actual=parent.actual(V,fixed,hard_k),chain=parent.prev.rings.geom.chains(V[0],H/5),
                             hard_change=abs(V[:,[0,-1]]-Xs[j][:,[0,-1]]).max(axis=(1,2,3)).tolist())
                    if key=='end':
                        row['archive']=archive(f'marked-energy-wide-field-{i}-{j}.npz',W=V,x=x,v=v,coeff=coef,patches=np.array(patches),
                            trial_coeff=tr.coeff,lam=tr.lam,L=L)
                    br[key].append(row);save()
            for j,(x,v) in enumerate(tgrid):
                sp=step.columns(x,v,o,patches,True);V=step.add(thin[j],sp,z,L)
                br['thin'].append(dict(before=parent.peak(thin[j]),after=parent.peak(V),archive=archive(f'marked-energy-wide-collar-{i}-{j}.npz',W=V,x=x,v=v)))
            save()
        doc['status']='complete';doc['scope']='The boundary pairing is an exact rational multiple of two pi for each frozen finite Fourier trial. Physical interior energies and the residual use numerical quadrature on distinct actual world grids; a positive inferred tolerance is not a directed exclusion until that integral is controlled. Both rolling-ball signs and thin collar curvatures use the moved positions.';save()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));save();raise

if __name__=='__main__':main()
