"""Optimize the shape of the existing contact tapers and measure the full physical consequences."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree

import r940_jointly_move_the_two_true_open_neighborhoods_of_spindle_ball_contacts_and_check_inverse_located_material_rings_at_each_focal_peak as original
import r940_sample_every_active_spindle_contact_taper_on_its_actual_incident_surface_and_trace_focal_peaks_through_the_physical_prefixes as shells
import r940_vary_the_transition_profile_of_a_registered_spindle_contact_map_while_preserving_its_exact_central_rigid_pose_and_outer_support as profiles
import r940_find_the_maximum_signed_inverse_rolling_radius_of_an_entire_finite_spindle_cloud_by_constrained_nearest_ball_centers as allpairs

full,area,core,old,tilt=original.full,original.area,original.core,original.old,original.tilt
earlier,prev=original.earlier,original.prev


def replay(W,ops):
    for fs,dz in ops:
        for F,c in fs:W=F.apply(W,c)
        W=full.height(W,dz)
    return W


def replace_data(d,W):
    K,N=shells.curvature(W,d['N'])
    return dict(d,W=W,N=N,K=K)


def wavelengths(W,G):
    T=W[1:3].transpose(1,0,2)
    L=np.linalg.cholesky(G)
    a=np.linalg.solve(L,T@T.transpose(0,2,1))
    return np.linalg.eigvalsh(np.linalg.solve(L,a.transpose(0,2,1)))-1


def sampled(src,j):
    parts=[shells.read(src/f'actual-depth-strain-{s}-{j}.npz') for s in ('patch','independent')]
    parts.append(shells.read(src/f'additional-physical-true-rings-{j}.npz'))
    parts.append(shells.read(src/f'pre-contact-complete-periodic-seed-{j}.npz'))
    for name in sorted(src.glob(f'true-surfaces-of-every-contact-taper-{j}-*.npz')):
        with np.load(name) as f:
            parts.append(dict(W=f['parent_W'],N=f['parent_N'],K=f['parent_K'],coordinate=f['coordinate']))
    if len(parts)<5:raise ArithmeticError("No measured taper-transition points")
    return shells.combine(parts)


def subset(d,ids):
    keys=['W','N']
    if 'reference_G' in d:keys.append('reference_G')
    return {k:(d[k][:,ids] if k=='W' else d[k][ids]) for k in keys}


def choose(values,limit,extra=0):
    v=np.abs(values).max(axis=1);count=min(limit,len(v))
    best=np.argpartition(v,-count)[-count:] if count else np.zeros(0,int)
    regular=np.linspace(0,len(v)-1,min(extra,len(v)),dtype=int)
    return np.unique(np.r_[best,regular])


def oriented_data(D,S,H):
    # Fix the free-chart orientation against its radial outward waist direction.
    tree,outward=tilt.outward(D);_,where=tree.query(S['W'][0]);dot=np.einsum('ni,ni->n',outward[where],S['N'])
    if np.any(abs(dot)<.50):raise ArithmeticError('The enlarged cloud needs a closer independent physical orientation witness')
    P=[d['W'][0] for d in D]+[S['W'][0],H[0]]
    N=[]
    for d in D:
        w,n=d['W'],d['N']
        low=d['x']<=d['x'].min()+1.e-10
        sign=np.sum(w[0,low,:2]*n[low,:2],axis=1)
        if sign.min()*sign.max()<=0:raise ArithmeticError('A waist chart has incompatible orientations')
        N.append(np.sign(sign[0])*n)
    N+=[np.sign(dot)[:,None]*S['N'],H[1]]
    return np.vstack(P),np.vstack(N)


def cloud_measure(D,S,H,r,how_accurate=True):
    p,n=oriented_data(D,S,H)
    mirror=np.array([1.,1.,-1.])
    C=allpairs.Cloud(np.vstack((p,p*mirror)),np.vstack((n,n*mirror)),1.e-4)
    trial=C.trial(r)
    maximum=C.maximum(r,steps=7 if how_accurate else 2,initial_trial=trial)
    return dict(radius=r,signs=trial,maximum=maximum)


def true_chord_rows(measure,current,source):
    # Captured physical coordinates are paired with the same actual input
    # surface and normal. Reversing both hemispheres preserves the indices.
    pc,nc=current;ps,ns=source
    if pc.shape!=ps.shape:raise ArithmeticError('The ordered cloud changed its material indexing')
    n=len(pc)
    ids=[]
    for item in measure['signs']:
        ids.extend((item['sign'],key,item[key]['source'],item[key]['target']) for key in ('gap_witness','ratio_witness'))
    for rec in measure['maximum']['iterations']:
        for item in rec['signs']:
            ids.extend((item['sign'],key,item[key]['source'],item[key]['target']) for key in ('gap_witness','ratio_witness'))
    ids=sorted(set(ids))
    si=np.array([v[2] for v in ids]);ti=np.array([v[3] for v in ids])
    source_mask=np.ones((len(ids),3));target_mask=source_mask.copy()
    source_mask[si>=n,2]=-1;target_mask[ti>=n,2]=-1
    return [np.array([k[0] for k in ids]),ps[si%n],ns[si%n],ps[ti%n],source_mask,target_mask]


def moving_edges(rows,ops,r):
    sg,source,normal,target,sflip,tflip=rows
    source=source.copy();normal=normal.copy();target=target.copy()
    for fs,dz in ops:
        for F,c in fs:
            source,normal=F.move(source,normal,c)
            target=F.geometry(target,c)[0]
        if dz:
            h,_,I=full.base.old.initial.axial.profile(source[:,2],.25,.67)
            normal[:,2]/=1+dz*h;normal/=np.linalg.norm(normal,axis=1)[:,None];source[:,2]+=dz*I
            target[:,2]+=dz*full.base.old.initial.axial.profile(target[:,2],.25,.67)[2]
    d=target*tflip-source*sflip
    dd=np.einsum('ni,ni->n',d,d)
    if dd.min()<5e-9:raise ArithmeticError('An eligible inverse-radius pair collapsed in the trial')
    lin=sg*np.einsum('ni,ni->n',normal*sflip,d)
    pen=(2*r*lin-dd)/(r+np.linalg.norm(d-sg[:,None]*r*normal*sflip,axis=1))
    return 2*lin/dd,pen


def work_inputs(S,Sfinal,D,Dfinal):
    high=np.max(abs(Sfinal['K']),axis=1)
    ids=choose(Sfinal['K'],1350,320)
    extra=[]
    for slot in np.argsort(high)[::-1][:9000]:
        if all(np.linalg.norm(Sfinal['W'][0,slot]-Sfinal['W'][0,k])>.018 for k in extra):extra.append(slot)
        if len(extra)>=50:break
    P=subset(S,np.unique(np.r_[ids,extra]).astype(int))
    material=[]
    for d,new in zip(D[-2:],Dfinal[-2:]):
        g=wavelengths(new['W'],d['reference_G'])
        material.append(subset(d,choose(g,220,90)))
    return P,material


def model(P,material,edges,ops,keys,baseline,mode,r):
    def read(z):
        op=profiles.modified(ops,keys,z)
        kk,_=shells.curvature(replay(P['W'],op),P['N'])
        mm=[wavelengths(replay(d['W'],op),d['reference_G']).ravel() for d in material]
        inv,pen=moving_edges(edges,op,r)
        return [kk.ravel(),*mm,inv,pen]
    dim=len(baseline);base=read(baseline)
    jac=[np.empty((len(v),dim)) for v in base]
    h=2e-4
    for k in range(dim):
        e=np.zeros(dim);e[k]=h
        left,right=read(baseline-e),read(baseline+e)
        for a,l,u in zip(jac,left,right):a[:,k]=(u-l)/(2*h)
    blocks=[];bounds=[]
    scales=(1.,1.,1.,1.,130.)
    for n,(values,g) in enumerate(zip(base,jac)):
        signed=n<3
        peak=float(np.max(abs(values)) if signed else np.max(values))
        improve=((mode=='curvature' and n==0) or (mode=='metric' and n in (1,2)) or (mode=='rolling' and n>=3))
        allowance=(.0002,.00005,.00005,.0005,8e-7)[n] if not improve else 0.
        scale=scales[n]
        for sg in ((-1,1) if signed else (1,)):
            blocks.append(np.column_stack([sg*scale*g,np.full(len(g),-1. if improve else 0.)]))
            bounds.append(scale*(peak+allowance-sg*values))
    A=np.vstack(blocks);b=np.concatenate(bounds)
    box=[(max(-.26,-.38-v),min(.26,.38-v)) for v in baseline]+[(-.2,.000001)]
    result=linprog(np.r_[np.zeros(dim),1.],A_ub=A,b_ub=b,bounds=box,method='highs')
    if not result.success or result.x[-1]>-2e-7:return None
    # Minimize the absolute coefficient mass while retaining 93% of the predicted improvement.
    D=np.eye(dim);target=result.x[-1]*.93
    AA=np.vstack([np.column_stack((A[:,:dim],np.zeros((len(b),dim)))),np.c_[D,-D],np.c_[-D,-D]])
    bb=np.r_[b-A[:,-1]*target,np.zeros(2*dim)]
    sparse=linprog(np.r_[np.zeros(dim),np.ones(dim)],A_ub=AA,b_ub=bb,bounds=box[:-1]+[(0,1)]*dim,method='highs')
    return (sparse.x[:dim] if sparse.success else result.x[:dim]),dict(prediction=float(result.x[-1]),columns=dim,rows=len(b),sparse=bool(sparse.success))


def run(j,cfg,src,out,M,emit):
    r=float(cfg['radius']);t,H0,D,meshes,refs,_,_,_,_=original.read_start(cfg,src,j,M.parent)
    H=M.hard(t);ops,_=M.layers(t);keys=profiles.coefficients(ops)
    zero=np.zeros(2*len(keys));current=zero.copy();S=sampled(src,j)
    def evaluate(z,spectral=False):
        op=profiles.modified(ops,keys,z)
        sd=replace_data(S,replay(S['W'],op))
        dd=[dict(d,W=replay(d['W'],op)) for d in D]
        mm=[(replay(w,op),n,side,fc) for w,n,side,fc in meshes]
        V,HH,L,_=prev.checked.physical(j,t,dd,H,mm,0.,[],np.zeros(0),sd['W'][:,:1],sd['N'][:1])
        K,G,A=old.diag(V)
        pl=np.array([area.pl(X,ft)/ref['pl']-1 for (X,_,ft),ref in zip(L,refs)])
        contacts=earlier.measured.all_pairs.ordered_chords(V,dict(X=HH[0],N=HH[1]),r)
        near,far=original.experiment.ball(contacts)
        values=dict(max_K=max(float(abs(sd['K']).max()),float(K.max())),K=K.tolist(),G=G[-2:].tolist(),
                    area=A[-2:].tolist(),PL=pl.tolist(),near=float(near),far=far.tolist())
        specs=None
        if spectral:
            specs=core.old.middle.systems(L,refs,cfg['loads'])
            values['spectra']=[float(max(a['ratios'])) for a in specs]
        return V,sd,HH,values,L,specs
    def complete_cloud(V,sd,HH,values):
        cp=cloud_measure(V,sd,HH,r)
        values.update(full_rolling=[u['gap_witness']['penetration'] for u in cp['signs']],
                      inverse=cp['maximum']['lower'],upper_numerical=cp['maximum']['upper'])
        return cp
    V,sd,HH,base,L,sp=evaluate(current,True)
    cp=complete_cloud(V,sd,HH,base)
    oldP,oldN=oriented_data(D,S,H0)
    trueP,trueN=oriented_data(V,sd,H)
    edges=true_chord_rows(cp,(trueP,trueN),(oldP,oldN))
    emit('baseline',index=j,measure=base,keys=keys,all_separated_pairs=cp['maximum']['ordered_pairs_before_exclusion'])
    modes=['curvature','rolling','metric','curvature']
    for step,mode in enumerate(modes):
        P,mat=work_inputs(S,sd,D,V)
        row=model(P,mat,edges,ops,keys,current,mode,r)
        if row is None:
            emit('no_direction',index=j,mode=mode)
            continue
        direction,meta=row
        accepted=False
        for alpha in (1.,.55,.23,.09):
            trial=current+alpha*direction
            T,ts,th,a,mesh,news=evaluate(trial)
            if a['max_K']>base['max_K']+.00008:continue
            if a['near']>max(base['near'],1/r)+.00006 or np.any(np.array(a['far'])>np.maximum(base['far'],0.)+3e-9):continue
            if np.any(np.array(a['G'])>np.array(base['G'])+.00006):continue
            if np.any(abs(np.array(a['area']))>abs(np.array(base['area']))+3e-6):continue
            if np.any(abs(np.array(a['PL']))>abs(np.array(base['PL']))+3e-6):continue
            if mode=='curvature' and base['max_K']-a['max_K']<3e-6:continue
            if mode=='metric' and min(np.array(base['G'])-np.array(a['G']))<3e-6:continue
            tc=complete_cloud(T,ts,th,a)
            if a['inverse']>base['inverse']+.00015:continue
            if np.any(np.array(a['full_rolling'])>np.maximum(base['full_rolling'],0.)+3e-8):continue
            benefit=(base['max_K']-a['max_K'] if mode=='curvature' else
                     min(np.array(base['G'])-np.array(a['G'])) if mode=='metric' else
                     max(base['inverse']-a['inverse'],180*(max(base['full_rolling'])-max(a['full_rolling']))))
            if benefit<3e-6:continue
            news=core.old.middle.systems(mesh,refs,cfg['loads'])
            spec=[float(max(v['ratios'])) for v in news]
            if np.any(np.array(spec)>np.array(base['spectra'])+.000065):continue
            a['spectra']=spec
            current=trial;V,sd,cp,base=T,ts,tc,a;accepted=True
            for k,v in enumerate(V):np.savez_compressed(out/f'actual-transition-shaped-world-{j}-{k}.npz',**v)
            for k,v in enumerate(news):np.savez_compressed(out/f'actual-transition-shaped-mesh-{j}-{k}.npz',**v)
            np.savez_compressed(out/f'actual-transition-shaped-bare-shells-{j}.npz',**sd)
            np.savez_compressed(out/f'accepted-original-contact-taper-profiles-{j}.npz',index=j,time=t,group=[k for k,w in keys],kind=[w for k,w in keys],coefficients=current.reshape(-1,2))
            (out/f'full-finite-cloud-rolling-certificate-{j}.json').write_text(json.dumps(cp,allow_nan=False))
            trueP,trueN=oriented_data(V,sd,H)
            edges=true_chord_rows(cp,(trueP,trueN),(oldP,oldN))
            emit('accepted',index=j,step=step,mode=mode,alpha=alpha,benefit=benefit,measure=base,model=meta)
            break
        if not accepted:emit('no_true_step',index=j,mode=mode,model=meta)
    np.savez_compressed(out/f'final-compared-contact-taper-parameters-{j}.npz',index=j,time=t,group=[k for k,w in keys],kind=[w for k,w in keys],coefficients=current.reshape(-1,2))
    (out/f'final-all-ordered-shell-cloud-{j}.json').write_text(json.dumps(cp,allow_nan=False))
    emit('complete',index=j,modified=int(np.count_nonzero(current)),measure=base)


def main(cfg,src,out):
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=shells.live.Movie(pc,src);events=[];tic=time.perf_counter()
    def emit(event,**kw):
        row=dict(event=event,seconds=time.perf_counter()-tic,**kw);events.append(row)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False));print('REGISTERED_REAL_TAPER_PROFILE',json.dumps(row),flush=True)
    emit('analytic_easing_and_full_pair_fixture',easing=profiles.formula_check(),cloud=allpairs.fixture())
    for j in (3,8):run(j,cfg,src,out,M,emit)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
