"""Use the actual registered reference immersion to replace material patches of the physical spindle movie."""
import json
import sys
from pathlib import Path

import numpy as np

import r939_evaluate_a_rigid_copy_of_the_true_reference_patch_and_both_spatial_derivatives_in_its_transition as patch

core=patch.field.engine


class Layout:
    def __init__(self,z):
        self.s=z['s'];self.u=z['u'];self.times=z['times'];self.Y=z['physical_world'];self.p=z['poles'];self.n=z['pole_normals']
        self.M=z['mapped_material'];self.J=z['label_jac'];self.G=z['fixed_anchor_at_mapped_point']
        self.K=patch.tr(self.J)@self.G@self.J

    def read(self):
        records=[]
        for j,k,p,n,t in zip(self.Y,self.K,self.p,self.n,self.times):
            v=core.fast_metric(j,k);kk=np.abs(core.prev.shape.principal(j)[0]).max()
            records.append((float(t),float(v.max()),float(np.mean(v*v)),float(kk),float(core.prev.prev.pair_gap(j,p,n,.716))))
        return np.asarray(records)

    def save(self,path):
        np.savez_compressed(path,s=self.s,u=self.u,times=self.times,physical_world=self.Y,mapped_material=self.M,label_jac=self.J,
                           poles=self.p,pole_normals=self.n,fixed_anchor_at_mapped_point=self.G)


def select(layouts,movie,cfg):
    candidates=[]
    for i,L in enumerate(layouts):
        for k,t in enumerate(L.times):
            if t==.5:continue
            e=core.fast_metric(L.Y[k],L.K[k])
            for j in np.argsort(e)[-cfg['marks_per_frame']:]:
                s,u=L.s[j],L.u[j]%(2*np.pi)
                gap=movie.model.pole-.62*movie.model.S-abs(s)
                if gap<.11:continue
                ws=min(cfg['radial_width'],.84*gap);wu=cfg['angular_width']
                candidates.append((float(e[j]),float(s),float(u),ws,wu,i,k,int(j)))
    candidates.sort(reverse=True);chosen=[]
    for row in candidates:
        _,s,u,ws,wu,*_=row
        if any(abs(s-b[1])<=ws+b[3] and abs(np.angle(np.exp(1j*(u-b[2]))))<=2*np.arcsin(wu/2)+2*np.arcsin(b[4]/2) for b in chosen):continue
        chosen.append(row)
        if len(chosen)==cfg['patches']:break
    return chosen


def validate_source(movie,layouts):
    worst=np.zeros(5)
    for L in layouts:
        ids=np.unique(np.linspace(0,len(L.s)-1,17).astype(int))
        for k in (0,len(L.times)//3,len(L.times)-1):
            Y,Z,p,n,phi=movie.read(L.times[k],L.s[ids],L.u[ids]);P=core.cap.tangent(Z)
            errs=np.array([abs(Y-L.Y[k][:,ids]).max(),abs(p-L.p[k]).max(),abs(n-L.n[k]).max(),
                            abs(phi[0]-L.M[k,ids]).max(),abs(patch.tr(P)@P-L.K[k,ids]).max()])
            worst=np.maximum(worst,errs)
    if worst.max()>8e-8:raise ArithmeticError(('wrong full material source or pullback metric',worst.tolist()))
    return worst.tolist()


def records(L,part,movie):
    s=L.s;u=L.u;w=patch.material_window(s,u,part.c);ids=np.flatnonzero(w[0]>0)
    if not len(ids):return [],dict(points=0,peak=0.)
    keep=[];mismatch=np.zeros(3);peak=0.;observed_core=0;nonmiddle=0;affected=0;inside_error=0.
    for k,t in enumerate(L.times):
        phi,_=movie.chart(t,s[ids],u[ids])
        Z=movie.model.read(.5,phi[0,:,0],phi[0,:,1]);Z=patch.compose(Z,phi)
        W=L.Y[k][:,ids];K=L.K[k,ids]
        delta,a,_=part.delta(t,s[ids],u[ids],W,Z,w[:,ids],1.)
        P=core.cap.tangent(Z);mismatch=np.maximum(mismatch,[
            abs(phi[0]-L.M[k,ids]).max(),abs(phi[1:3].transpose(1,2,0)-L.J[k,ids]).max(),
            abs(patch.tr(P)@P-K).max()])
        if mismatch.max()>8e-8:raise ArithmeticError(('true fixed reference mismatch',mismatch.tolist()))
        core_points=a[0]==1.
        if np.any(core_points):
            v=core.fast_metric((W+delta)[:,core_points],K[core_points])
            direct=core.cap.metric((W+delta)[:,core_points])-K[core_points]
            inside_error=max(inside_error,float(abs(direct).max()));observed_core+=len(v)
            if t!=.5:nonmiddle+=len(v)
        affected+=int(np.count_nonzero(a[0]>1e-10))
        peak=max(peak,float(core.fast_metric(W,K).max()))
        keep.append((k,ids,delta,core_points))
    return keep,dict(points=len(ids),frames=len(L.times),maximum_baseline=peak,exact_core_samples=observed_core,
                     nonmiddle_core_samples=nonmiddle,affected_samples=affected,maximum_core_matrix_error=inside_error,reference_check=mismatch.tolist())


def local_trial(layouts,measure,scale):
    worst=0.;bend=0.;tail=0.;n=0
    for L,frames in zip(layouts,measure):
        for k,ids,delta,_ in frames:
            j=L.Y[k][:,ids]+scale*delta
            e=core.fast_metric(j,L.K[k,ids]);worst=max(worst,float(e.max()))
            bend=max(bend,float(np.abs(core.prev.shape.principal(j)[0]).max()))
            tail+=float(np.maximum(e-.075,0.)@np.maximum(e-.075,0.));n+=len(e)
    return worst,bend,tail/max(n,1)


def apply(L,frames,scale):
    for k,ids,d,_ in frames:L.Y[k][:,ids]+=scale*d


def independent(movie,cfg):
    nr,na,nt=cfg['held'];i=np.arange(nr)[:,None];j=np.arange(na)[None,:]
    s=(-movie.model.pole+2*movie.model.pole*(i+.478+.256*np.sin(1.827*j))/nr).ravel()
    u=(2*np.pi*(j+.465+.218*np.cos(1.368*i))/na).ravel();times=np.unique(np.r_[0.,.5,1.,(np.arange(nt)+.276)/nt])
    worlds=[];maps=[];jacs=[];gs=[];pos=[];normal=[]
    for t in times:
        yy=[];mm=[];jj=[];GG=[]
        for k in range(0,len(s),1200):
            sl=slice(k,k+1200);y,p,n,phi=movie.read(float(t),s[sl],u[sl],False)
            g=movie.model.metric(.5,phi[0,:,0],phi[0,:,1])
            yy.append(y);mm.append(phi[0]);jj.append(phi[1:3].transpose(1,2,0));GG.append(g)
        worlds.append(np.concatenate(yy,axis=1));maps.append(np.concatenate(mm));jacs.append(np.concatenate(jj));gs.append(np.concatenate(GG))
        pos.append(p);normal.append(n)
    return Layout(dict(s=s,u=u,times=times,physical_world=np.stack(worlds),mapped_material=np.stack(maps),label_jac=np.stack(jacs),
                       fixed_anchor_at_mapped_point=np.stack(gs),poles=np.stack(pos),pole_normals=np.stack(normal)))


def run(cfg,out):
    movie=patch.Movie(cfg['plans']);movie.restore_motion('motion')
    layouts=[Layout(patch.portable.arrays(f'motion/complete-physical-cap-update-{i}.npz')) for i in range(9)]
    report=dict(source=cfg['source'],checks=validate_source(movie,layouts),initial=[],patches=[],selection=[],fresh=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    initial=[L.read() for L in layouts]
    report['initial']=[np.max(v[:,1:],axis=0).tolist() for v in initial]
    centers=select(layouts,movie,cfg)
    chosen=[];stored=[];magnitudes=[]
    original=np.max(report['initial'],axis=0)
    for ip,c in enumerate(centers):
        part=patch.Patch(movie,c[1:5]);all_records=[];reads=[]
        for L in layouts:
            fields,diag=records(L,part,movie);all_records.append(fields);reads.append(diag)
        base=local_trial(layouts,all_records,0.)
        rec=dict(seed=c,read=reads,local_baseline=base,trials=[]);report['patches'].append(rec)
        best=base;scale=0.
        for alpha in cfg['scales']:
            cur=local_trial(layouts,all_records,alpha)
            rec['trials'].append([alpha,*cur])
            if cur[1]>max(cfg['k_limit'],min(original[2],base[1])+.00005):continue
            if cur[0]>max(original[0],base[0])+1e-6:continue
            if cur[2]<best[2]*(1-1e-5) and cur[0]<=max(original[0]-.000025,best[0]+1e-7):
                best=cur;scale=alpha
        chosen.append(part);stored.append(all_records);magnitudes.append(scale)
        rec['chosen_before_full_contact']=scale
        np.savez_compressed(out/f'patch-{ip}.npz',center=part.c,rotations=part.rotation,selected=scale)
        save();print('ACTUAL_REFERENCE_PATCH',ip,scale,base,best,sum(v.get('exact_core_samples',0) for v in reads),flush=True)
    accepted=0.;final=initial
    for factor in ([1.,.65,.35,.15,.065] if any(magnitudes) else []):
        for rows,alpha in zip(stored,magnitudes):
            for L,frames in zip(layouts,rows):apply(L,frames,factor*alpha)
        measured=[L.read() for L in layouts];v=np.max(np.vstack(measured)[:,1:],axis=0)
        row=dict(factor=factor,all_clouds=[np.max(q[:,1:],axis=0).tolist() for q in measured]);report['selection'].append(row);save()
        if v[0]<=original[0]+2e-7 and v[1]<=original[1]+2e-8 and v[2]<=max(cfg['k_limit'],original[2]+.00001) and v[3]<=0:
            accepted=factor;final=measured;row['accepted']=True;break
        for rows,alpha in zip(stored,magnitudes):
            for L,frames in zip(layouts,rows):apply(L,frames,-factor*alpha)
    weights=np.array(magnitudes)*accepted
    np.savez_compressed(out/'accepted-patch-weights.npz',centers=np.stack([p.c for p in chosen]),rotations=np.stack([p.rotation for p in chosen]),weights=weights)
    report['accepted_weights']=weights.tolist();report['final']=[np.max(q[:,1:],axis=0).tolist() for q in final];save()
    for i,L in enumerate(layouts):L.save(out/f'complete-registered-patch-world-{i}.npz')
    held=independent(movie,cfg);before=held.read()
    for part,alpha in zip(chosen,weights):
        if alpha:
            rr,diag=records(held,part,movie);apply(held,rr,alpha)
    after=held.read();held.save(out/'complete-registered-patch-world-9.npz')
    report['fresh']=[np.max(q[:,1:],axis=0).tolist() for q in (before,after)]
    save();print('COMPLETE_PATCHED_FAMILY',json.dumps(dict(initial=report['initial'],final=report['final'],weights=report['accepted_weights'],fresh=report['fresh'])),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
