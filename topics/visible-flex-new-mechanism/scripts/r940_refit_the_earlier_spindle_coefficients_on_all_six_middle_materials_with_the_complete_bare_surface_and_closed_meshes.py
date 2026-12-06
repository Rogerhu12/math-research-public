"""Change source multipliers after resolving their supports on every retained middle layout."""
from pathlib import Path
import json
import sys
import time

import numpy as np
from scipy.optimize import linprog
import r940_select_signed_changes_of_the_original_middle_spindle_primitives_with_both_actual_registered_curvature_and_metric_grids_inside_the_optimization as signed

combined=signed.combined
legacy,repair,measured=combined.legacy,combined.repair,combined.measured
fit,core=combined.fit,combined.core
read=combined.read_np


def top_ids(score,ids,n):
    return ids[np.argsort(np.asarray(score)[ids])[-min(n,len(ids)):]] if len(ids) else np.array([],dtype=int)


def direction(z,fn,limits,objective,trust):
    current=fn(z)
    J=[np.zeros((len(value),len(z))) for value in current]
    for i,x in enumerate(z):
        perturb=.00015 if x<.9998 else -.00015
        u=z.copy();u[i]+=perturb
        for jac,a,b in zip(J,current,fn(u),strict=True):
            jac[:,i]=(b-a)/perturb
    A=[];B=[]
    for r,(value,jac,lim) in enumerate(zip(current,J,limits,strict=True)):
        for sg in (-1.,1.):
            A.append(np.c_[sg*jac,np.zeros(len(value))]);B.append(lim-sg*value)
        if r in objective:
            move=np.max(np.abs(jac),axis=1)>1e-7
            if np.any(move):
                ceiling=float(abs(value[move]).max())
                for sg in (-1.,1.):
                    A.append(np.c_[sg*jac[move],-np.ones(move.sum())]);B.append(ceiling-sg*value[move])
    A=np.vstack(A);b=np.concatenate(B)
    bounds=[(max(-trust,-1-x),min(trust,1-x)) for x in z]
    ans=linprog(np.r_[np.zeros(len(z)),1.],A_ub=A,b_ub=b,bounds=bounds+[(-.25,0.)],method='highs')
    stats=dict(rows=len(b),columns=len(z),nonzero_goals=int(np.count_nonzero(A[:,-1])),success=ans.success)
    if not ans.success or not stats['nonzero_goals'] or ans.x[-1]>=-2e-6:return None,stats
    stats['prediction']=-float(ans.x[-1])
    n=len(z);I=np.eye(n)
    obj=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=np.vstack((np.c_[A[:,:n],np.zeros((len(A),n))],np.c_[I,-I],np.c_[-I,-I])),
                b_ub=np.r_[b-A[:,-1]*.94*ans.x[-1],np.zeros(2*n)],bounds=bounds+[(0,2)]*n,method='highs')
    return (obj.x[:n] if obj.success else ans.x[:n]),stats


def main(cfg,src,out):
    begin=time.perf_counter();events=[]
    def emit(tag,**kw):
        row=dict(event=tag,seconds=time.perf_counter()-begin,**kw);events.append(row)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False))
        print('REGISTERED_SIX_MATERIAL_SOURCE_CHANGE',json.dumps(row,allow_nan=False),flush=True)
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=combined.Movie(pc,src);j=3;t=M.ts[j];H=M.hard(t)
    _,chain,level=repair.map_nodes(M.parent,j);node=chain[level];suffix=repair.Suffix(M,node,t)
    shell=read(src/'real-upstream-revised-bare-shells-3.npz')
    D=[read(src/f'real-upstream-revised-world-3-{i}.npz') for i in range(6)]
    meshes=[read(src/f'real-upstream-revised-mesh-3-{i}.npz') for i in range(6)]
    classes=[shell,*D];sides=[];refs=[]
    for i,m in enumerate(meshes):
        half,side=fit.earlier.mesh_half(m)
        classes.append(half);sides.append(side)
        r=read(src/cfg['reference'][i%2])
        refs.append(dict(lower=r['CR'],upper=r['P1'],pl=legacy.area.pl(r['X'],r['F'])))
    groups=['shell',*[f'material-{i}' for i in range(6)],*[f'closed-{i}' for i in range(6)]]
    incident=[read(src/f'signed-original-middle-source-{g}.npz') for g in groups]
    for cls,source in zip(classes,incident,strict=True):
        if cls['W'].shape!=source['W'].shape:raise ValueError('Retained cells do not have the same incidence')
    geom=[np.max(abs(d['K']),axis=1) for d in classes[:7]]
    metric=[np.max(abs(repair.tensor(d['W'],d['reference_G'])),axis=1) for d in D]
    keys=set(tuple(map(int,k)) for k in read(src/'accepted-original-middle-signed-coefficients-and-independent-height.npz')['fields'])
    surveys=[]
    for name,classes_used,scores,cap in [('bare_curvature',[0],[geom[0]],12),('six_material_curvatures',list(range(1,7)),geom[1:],8),
                                          ('current_marked_metric',[5,6],metric[-2:],6)]:
        ww=[];nn=[]
        for i,sc in zip(classes_used,scores,strict=True):
            ids=top_ids(sc,np.arange(len(sc)),45)
            ww.append(incident[i]['W'][:,ids]);nn.append(incident[i]['N'][ids])
        probe=repair.OriginalControls(node,j,t,np.concatenate(ww,axis=1),np.vstack(nn),cap)
        surveys.append(dict(objective=name,new=len(set(probe.keys)-keys),influence=probe.audit))
        keys.update(probe.keys);probe.close()
    keys=sorted(keys);hits=[];keyset=set(keys)
    for g,srcdata in zip(groups,incident,strict=True):
        nn=srcdata['N'];a=[]
        for l in range(0,len(nn),600):
            kk=repair.source_hit(srcdata['W'][:,l:l+600],nn[l:l+600],node,j,t,keyset)
            a.extend((kk+l).tolist())
        ids=np.array(a,dtype=int);hits.append(ids)
        np.savez_compressed(out/f'all-six-layouts-earlier-support-{g}.npz',ids=ids,keys=keys)
    qa,_,_,_,_,area=measured.input_mesh(src,j);q=shell['coordinate'];lookup={tuple(v):i for i,v in enumerate(q)}
    ai=np.array([lookup[tuple(v)] for v in qa]);cases,sites,_,masks=repair.history.read_site(src,j)
    masks=measured.witnesses_in_grid(cases,sites,masks,q)
    hits[0]=np.union1d(hits[0],np.concatenate(masks))
    polar_ids=np.unique(np.concatenate(masks))
    hot=[]
    for i in range(7):
        ids=hits[i];sel=top_ids(geom[i],ids,90)
        if i:sel=np.union1d(sel,top_ids(metric[i-1],ids,60))
        else:sel=np.unique(np.r_[sel,polar_ids,np.intersect1d(ai,ids)])
        hot.append(sel)
    def join(lists):
        w=np.concatenate([d['W'][:,ids] for d,ids in zip(incident,lists)],axis=1)
        n=np.vstack([d['N'][ids] for d,ids in zip(incident,lists)])
        coord=np.vstack([d['coordinate'][ids] for d,ids in zip(incident,lists)])
        return w,n,coord,np.cumsum([0]+[len(i) for i in lists])
    small=join(hot);large=join(hits)
    emit('selected',surveys=surveys,keys=keys,complete_support_counts=[len(i) for i in hits],model_counts=[len(i) for i in hot],
         bare_worst_touched=int(np.argmax(geom[0])) in set(hits[0]),current_metric_worst_touched=[int(np.argmax(metric[i])) in set(hits[i+1]) for i in (4,5)],
         retained_source_points=[len(f['N']) for f in incident],new_inverse_calls=0)
    ctrl=signed.SignedControls(node,j,keys)
    def evaluate(z,pack):
        ctrl.set(z);W,N,K=repair.evaluate(suffix,*pack[:3]);cuts=pack[3]
        return [(W[:,a:b],N[a:b],K[a:b]) for a,b in zip(cuts[:-1],cuts[1:])]
    at_small=np.full(len(q),-1,dtype=int);at_small[hot[0]]=np.arange(len(hot[0]))
    small_masks=[at_small[m] for m in masks]
    take_a=np.flatnonzero(at_small[ai]>=0);src_a=at_small[ai[take_a]]
    def local(z):
        vals=evaluate(z,small);w,n,k=vals[0]
        blocks=[repair.site_values(w,n,cases,small_masks),k.ravel()]
        for i,(w1,n1,k1) in enumerate(vals[1:]):
            blocks.extend((k1.ravel(),repair.tensor(w1,D[i]['reference_G'][hot[i+1]]).ravel()))
        v=shell['W'][:,ai].copy();v[:,take_a]=w[:,src_a]
        blocks.append(area(v)*1.e4)
        return blocks
    z=np.ones(len(keys));base=cfg['recorded_parent']
    limits=[base['witness']+.00012,base['curvature']+.00012]
    for k,g in zip(base['registered_K'],base['gram'],strict=True):limits.extend((k+.00010,g+.00008))
    limits.append(max(abs(np.array(base['bare_area'])))*1.e4+.008)
    prior=evaluate(z,large)
    errors=[]
    for i,((w,n,k),base_d,idx) in enumerate(zip(prior,classes,hits,strict=True)):
        if not len(idx):errors.append(0.);continue
        b=base_d['W'][:,idx]
        err=float(np.max(abs(w-b)/(1+abs(b)))) if i<=6 else float(np.max(abs(w[0]-b[0])))
        errors.append(err)
    if max(errors)>2e-7:raise ArithmeticError(('Actual initial incidence reset failed',errors))
    rolling=measured.rolling.RollingPairs()
    emit('replay',errors=errors,model_limits=limits)
    def complete(u):
        raw=evaluate(u,large);updated=[]
        for i,((w,n,k),d,ids) in enumerate(zip(raw,classes,hits,strict=True)):
            b=dict(d,W=d['W'].copy(),N=d['N'].copy())
            b['W'][:,ids]=w;b['N'][ids]=n
            if i<=6:
                b['K']=d['K'].copy();b['K'][ids]=k
            updated.append(b)
        sh=updated[0];marks=updated[1:7]
        mesh=[(d['W'],d['N'],side,old['F']) for d,side,old in zip(updated[7:],sides,meshes,strict=True)]
        marked,hard,L,_=fit.prev.checked.physical(j,t,marks,H,mesh,0.,[],np.zeros(0),sh['W'][:,:1],sh['N'][:1])
        pp,nn=fit.oriented_data(marked,sh,hard);mirror=np.array([1.,1.,-1.])
        roll=rolling.read(np.vstack([pp,pp*mirror]),np.vstack([nn,nn*mirror]),cfg['radius'])
        k,g,ar=legacy.old.diag(marked)
        vals=dict(curvature=float(abs(sh['K']).max()),registered_K=k.tolist(),gram=g.tolist(),areas=ar.tolist(),
                  bare_area=area(sh['W'][:,ai]).tolist(),pl=[legacy.area.pl(x,f)/r['pl']-1. for (x,n,f),r in zip(L,refs,strict=True)],
                  inverse=[item['maximum_inverse_radius'] for item in roll['signs']],penetration=[item['maximum_penetration'] for item in roll['signs']],
                  witness=float(abs(repair.site_values(sh['W'],sh['N'],cases,masks)).max()))
        return vals,(sh,marked,L,roll)
    current=base
    accepted=0
    for objective,trust in [('chord',.9),('curvature',.68),('metric',.6),('chord',.52),('curvature',.44)]:
        targets={'chord':{0},'curvature':{1},'metric':{11,13}}[objective]
        dz,info=direction(z,local,limits,targets,trust)
        emit('proposal',objective=objective,trust=trust,model=info)
        if dz is None:continue
        for alpha in (1.,.60,.30,.13,.05):
            u=np.clip(z+alpha*dz,-1.,1.)
            vals,(sh,marked,L,roll)=complete(u)
            failed=[]
            for key,tol,absolute in [('curvature',.00020,False),('registered_K',.00020,False),('gram',.00015,False),
                                     ('areas',4.e-6,True),('bare_area',1.2e-6,True),('pl',4.e-6,True),
                                     ('inverse',.00065,False),('penetration',1.5e-6,False),('witness',.00015,False)]:
                y=np.asarray(vals[key]);x=np.asarray(base[key])
                if absolute:y=abs(y);x=abs(x)
                if np.any(y>x+tol):failed.append(key)
            gain={'chord':current['witness']-vals['witness'],'curvature':current['curvature']-vals['curvature'],
                  'metric':min(np.asarray(current['gram'][-2:])-vals['gram'][-2:])}[objective]
            if gain<2.e-6:failed.append('objective')
            if not failed:
                spec=core.old.middle.systems(L,refs,cfg['loads'])
                vals['spectra']=[float(max(v['ratios'])) for v in spec]
                if np.any(np.array(vals['spectra'])>np.array(base['spectra'])+.00010):failed.append('closed_spectrum')
            emit('actual',objective=objective,amplitude=alpha,measure=vals,gain=float(gain),rejected=failed)
            if failed:continue
            z=u;current=vals;accepted+=1
            np.savez_compressed(out/'accepted-six-layout-middle-source-controls.npz',index=j,time=t,fields=keys,multipliers=z,extra_height=0.)
            np.savez_compressed(out/'accepted-six-layout-middle-source-bare-surface.npz',**sh)
            for i,d in enumerate(marked):np.savez_compressed(out/f'accepted-six-layout-original-material-{i}.npz',**d)
            for i,d in enumerate(spec):np.savez_compressed(out/f'accepted-six-layout-original-spectrum-{i}.npz',**d)
            (out/'accepted-six-layout-signed-rolling.json').write_text(json.dumps(roll,allow_nan=False))
            break
    emit('complete',accepted_steps=accepted,measure=current)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
