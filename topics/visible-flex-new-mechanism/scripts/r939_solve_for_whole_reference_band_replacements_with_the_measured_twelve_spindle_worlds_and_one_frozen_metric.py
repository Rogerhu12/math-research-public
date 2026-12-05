"""Evaluate a finite family of actual full-band replacements on one fixed material metric."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

import r939_insert_complete_registered_latitude_bands_of_the_actual_reference_sphere_with_a_certified_initial_spatial_envelope as belt

md=belt.md
core=belt.core


def partition(bands,n):
    edge=sorted(set(v for c,_,w in bands for v in (c-w,c+w)))
    out=[]
    for lo,hi in zip(edge,edge[1:]):
        mask=np.array([abs((lo+hi)/2-c)<w for c,_,w in bands])
        if not np.any(mask):continue
        for t in (0,1):
            r=np.zeros((len(bands),2,2));r[mask,:,t]=1.
            out.append(r.ravel())
    return np.unique(np.asarray(out),axis=0)


def solve(frames,cfg,out,save):
    n=frames[0].dim;x=np.zeros(n);run=[]
    allowed=partition(cfg['bands'],n)
    geo=[];rhs=[]
    for f in frames:
        if f.t==.5:continue
        rows,offset=f.geometry(cfg['radius'],cfg)
        for m,(b,is_k) in zip(rows,offset):
            geo.append(m);rhs.append((cfg['max_k'] if is_k else 0)-b)
    A=[np.column_stack((m,np.zeros(len(m)))) for m in geo]
    b=list(rhs);A.append(np.column_stack((allowed,np.zeros(len(allowed)))));b.append(np.ones(len(allowed)))
    for cycle in range(cfg['cycles']):
        for f in frames:
            if f.t==.5:continue
            rows,off=f.metric(x,cfg['rays'])
            for m,v in zip(rows,off):
                A.append(np.column_stack((m,-np.ones(len(m)))));b.append(v)
        mat=np.vstack(A);off=np.concatenate(b)
        sol=linprog(np.r_[np.zeros(n),1.],A_ub=mat,b_ub=off,bounds=[(0,1)]*n+[(0,1.)],method='highs')
        state=dict(cycle=cycle,status=sol.status)
        if sol.success:
            proposed=sol.x[:-1];state.update(e=float(sol.fun),x=proposed.tolist(),
                partition=float((allowed@proposed).max()),radius=float(np.linalg.norm(proposed-x)))
            np.savez_compressed(out/f'whole-band-model-{cycle}.npz',A=mat,b=off,x=sol.x)
        run.append(state);save(run)
        if not sol.success or state['radius']<1e-8:break
        x=proposed
    return run


def full_frames(world,cfg,poses,z):
    H=belt.tr(z['label_jac'])@z['fixed_anchor_at_mapped_point']@z['label_jac']
    return [belt.frame(world,cfg,poses,t,z['s'],z['u'],y,h,p,n)
            for t,y,h,p,n in zip(z['times'],z['physical_world'],H,z['poles'],z['pole_normals'])]


def independent(world,cfg):
    nr,na,nt=cfg['held'];i=np.arange(nr)[:,None];j=np.arange(na)[None,:];pole=world.model.pole
    s=(-pole+2*pole*(i+.381+.164*np.cos(1.5846*j+.171))/nr).ravel()
    u=(2*np.pi*(j+.697+.213*np.sin(1.4701*i+.831))/na).ravel()
    times=np.unique(np.r_[0.,.5,1.,(np.arange(nt)+.629)/nt]);z=dict(s=s,u=u,times=times)
    for k in ('physical_world','mapped_material','label_jac','fixed_anchor_at_mapped_point','poles','pole_normals'):z[k]=[]
    for t in times:
        yy=[];gg=[];aa=[];der=[]
        for k in np.array_split(np.arange(len(s)),int(np.ceil(len(s)/600))):
            y,h,p,n=world.read(t,s[k],u[k]);a,_=world.base.movie.base.chart(t,s[k],u[k])
            ref=world.model.metric(.5,a[0,:,0],a[0,:,1]);J=a[1:3].transpose(1,2,0)
            if np.max(abs(belt.tr(J)@ref@J-h))>3e-8:raise ArithmeticError('inconsistent held reference')
            yy.append(y);gg.append(ref);aa.append(a[0]);der.append(J)
        z['physical_world'].append(np.concatenate(yy,axis=1));z['fixed_anchor_at_mapped_point'].append(np.concatenate(gg))
        z['mapped_material'].append(np.concatenate(aa));z['label_jac'].append(np.concatenate(der))
        z['poles'].append(p);z['pole_normals'].append(n)
    return {k:np.asarray(v) for k,v in z.items()}


def run(cfg,out):
    io=md.prev.patch.portable
    world=belt.World(cfg)
    report=dict(source=47518114109,models=[],amplitudes=[],material_endpoint='2.288903162')
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save();poses=belt.fits(world,cfg,out);groups=[];archives=[]
    for i in range(12):
        z=io.arrays(f'meridian/physical-meridian-spindle-{i}.npz')
        g=full_frames(world,cfg,poses,z);groups.append(g);archives.append(z)
        report.setdefault('restored',[]).append([i,len(g),len(z['s'])]);save()
    for tag in ('known','south','north'):
        z=io.arrays(f'meridian/{tag}-meridian-sector.npz');fs=[]
        for t in np.unique(z['t']):
            ids=np.flatnonzero(z['t']==t)
            fs.append(belt.frame(world,cfg,poses,t,z['s'][ids],z['u'][ids],z['physical_world'][:,ids],z['fixed_metric'][ids],None,None))
        groups.append(fs)
    allf=[f for g in groups for f in g];n=allf[0].dim;zero=np.zeros(n);chosen=zero.copy()
    report['before']=md.scan(groups,zero,cfg['radius'],True);save()
    np.savez_compressed(out/'entire-ring-cutoff-and-coverage.npz',t=[f.t for f in allf],
                         diagnostics=[f.diagnostics for f in allf])
    def step(r):report['models']=r;save()
    solutions=solve(allf,cfg,out,step)
    seen=[]
    for a in reversed(solutions):
        if 'x' not in a:continue
        x=np.asarray(a['x'])
        if all(np.max(abs(x-v))>1e-7 for v in seen):seen.append(x)
    old=max(v['e'] for v in report['before'])
    for cand in seen:
        for scale in cfg['scales']:
            x=scale*cand;rows=md.scan(groups,x,cfg['radius'],False)
            e=max(v['e'] for v in rows);k=max(v['k'] for v in rows)
            item=dict(scale=scale,e=e,k=k);report['amplitudes'].append(item);save()
            if e>=old-1.e-7 or k>cfg['verify_k']:continue
            gap=max(float(core.prev.prev.pair_gap(f.change(x),f.p,f.n,cfg['radius'])) for f in allf if f.p is not None)
            item['ball']=gap;save()
            if gap>0:continue
            chosen=x;item['accepted']=True
            np.savez_compressed(out/'accepted-whole-bands.npz',x=chosen);break
        if np.any(chosen):break
    np.savez_compressed(out/'accepted-whole-bands.npz',x=chosen)
    report['weights']=chosen.tolist();report['after']=md.scan(groups,chosen,cfg['radius'],True);save()
    print('WHOLE_LATITUDE_BAND_MODELS',json.dumps(solutions),flush=True)
    print('ACTUAL_FULL_BAND_TRIALS',json.dumps(report['amplitudes']),flush=True)
    print('TWELVE_BAND_WORLDS',json.dumps(dict(before=report['before'],after=report['after'])),flush=True)
    for i,(g,z) in enumerate(zip(groups,archives)):
        z['physical_world']=np.stack([f.change(chosen) for f in g])
        np.savez_compressed(out/f'whole-band-spindle-{i}.npz',**z)
    for tag,g in zip(('known','south','north'),groups[12:]):
        np.savez_compressed(out/f'whole-band-sector-{tag}.npz',t=np.concatenate([np.full(len(f.s),f.t) for f in g]),
            s=np.concatenate([f.s for f in g]),u=np.concatenate([f.u for f in g]),fixed_metric=np.concatenate([f.H for f in g]),
            physical_world=np.concatenate([f.change(chosen) for f in g],axis=1))
    z=independent(world,cfg);g=full_frames(world,cfg,poses,z)
    report['independent_before']=md.scan([g],zero,cfg['radius'],True)[0]
    report['independent_after']=md.scan([g],chosen,cfg['radius'],True)[0]
    z['physical_world']=np.stack([f.change(chosen) for f in g])
    np.savez_compressed(out/'whole-band-spindle-12.npz',**z)
    from flint import arb,ctx
    ctx.prec=150
    a=partition(cfg['bands'],n);term=chosen.copy();term[::2]=0
    total=max(sum(arb(float(j))*arb(float(k)) for j,k in zip(row,term)) for row in a).upper()
    initial=chosen.copy();initial[1::2]=0
    imax=max(sum(arb(float(j))*arb(float(k)) for j,k in zip(row,initial)) for row in a).upper()
    if imax>1+arb('2e-12') or total>1+arb('2e-12'):raise RuntimeError('finite weights exceed the spatial partition')
    # Even a sub-ulp excess of the stored convex combination is paid in the reported bound.
    excess=max(arb(0),imax-1);D0=arb('7.156447802')+4*arb('3.570956612')*excess
    end=arb(float(cfg['terminal_stop']))*total;D1=arb('8.18243924378')-2*end
    report['endpoint']=dict(D0=str(D0),D1=str(D1),unmarked=str((D1-D0)/2),registered='2.288903162',
                            initial_weight=str(imax),terminal_weight=str(total))
    save();print('INDEPENDENT_THIRTEENTH_BAND_WORLD',json.dumps(dict(before=report['independent_before'],
                      after=report['independent_after'],endpoint=report['endpoint'])),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
