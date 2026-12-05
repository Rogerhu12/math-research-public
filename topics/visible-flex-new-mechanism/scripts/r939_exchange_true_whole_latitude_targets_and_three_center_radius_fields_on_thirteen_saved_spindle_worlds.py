"""Recover the thirteen observed worlds and combine diameter-safe radius and whole-band displacements."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

import r939_reconstruct_the_scalar_radius_at_every_material_point_about_three_distinct_spatial_centers_on_the_full_meridian_spindle as ray

bd=ray.bd
belt=bd.belt
md=bd.md


def partition(cfg):
    count=2*len(cfg['centers'])*len(cfg['fit_scales'])
    ranges=[(c-w,c+w) for c,plateau,w in cfg['bands'] for _ in range(2)]
    ranges += [(-cfg['ray_end'],cfg['ray_end'])]*count
    boundaries=sorted(set(k for v in ranges for k in v));rows=[]
    for a,b in zip(boundaries,boundaries[1:]):
        ok=np.array([x<(a+b)/2<y for x,y in ranges])
        if not ok.any():continue
        for t in (0,1):
            v=np.zeros((len(ranges),2));v[ok,t]=1.;rows.append(v.ravel())
    return np.unique(rows,axis=0)


def exchange(frames,cfg,out,save):
    n=frames[0].dim;allowed=partition(cfg)
    assert n==allowed.shape[1]
    x=np.zeros(n)
    A=[np.column_stack((allowed,np.zeros(len(allowed))))];b=[np.ones(len(allowed))]
    for f in frames:
        if f.t==.5:continue
        mats,rhs=f.geometry(cfg['radius'],cfg)
        for m,(val,k) in zip(mats,rhs):
            A.append(np.column_stack((m,np.zeros(len(m)))))
            b.append(np.maximum(cfg['max_k'],val+1e-8)-val if k else np.maximum(0.,val)-val)
    run=[]
    for cycle in range(cfg['cycles']):
        for f in frames:
            if f.t==.5:continue
            rows,off=f.metric(x,cfg['rays'])
            for M,r in zip(rows,off):A.append(np.column_stack((M,-np.ones(len(M)))));b.append(r)
        mat=np.vstack(A);lim=np.concatenate(b)
        sol=linprog(np.r_[np.zeros(n),1.],A_ub=mat,b_ub=lim,bounds=[(0,1.)]*n+[(0,1.)],method='highs')
        row=dict(cycle=cycle,status=int(sol.status),zero_feas=float(np.max(-lim-mat[:,-1])))
        args=dict(A=mat,b=lim)
        if sol.success:
            args['solution']=sol.x
            q=sol.x[:-1];row.update(e=float(sol.fun),delta=float(np.max(abs(q-x))),x=q.tolist())
        np.savez_compressed(out/f'radius-and-band-model-{cycle}.npz',**args)
        run.append(row);save(run)
        if not sol.success or row['delta']<1e-8:break
        x=q
    return run


def run(cfg,out):
    io=belt.patch.portable;world=belt.World(cfg);report=dict(source=47519235220,amplitudes=[],restored=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    with np.load('bands/fitted-whole-latitude-poses.npz') as f:poses=(f['t'],f['R'],f['b'])
    with np.load('bands/accepted-whole-bands.npz') as f:
        if np.any(f['x']):raise ValueError('expected the unchanged saved meridian world')
    first=io.arrays('bands/whole-band-spindle-9.npz');model=ray.fit(first,cfg,out,report,save);del first
    print('THREE_CENTER_RADIUS_FITS',json.dumps(report['ray_fit']),flush=True)
    def whole(z):
        return [ray.extend(f,model,cfg) for f in bd.full_frames(world,cfg,poses,z)]
    groups=[];all_files=[]
    for i in range(13):
        z=io.arrays(f'bands/whole-band-spindle-{i}.npz')
        groups.append(whole(z));all_files.append(z);report['restored'].append(i);save()
    for tag in ('known','south','north'):
        z=io.arrays(f'bands/whole-band-sector-{tag}.npz');g=[]
        for t in np.unique(z['t']):
            ids=np.flatnonzero(z['t']==t)
            f=belt.frame(world,cfg,poses,t,z['s'][ids],z['u'][ids],z['physical_world'][:,ids],z['fixed_metric'][ids],None,None)
            g.append(ray.extend(f,model,cfg))
        groups.append(g)
    allf=[f for g in groups for f in g];n=allf[0].dim;zero=np.zeros(n);chosen=zero.copy()
    cache=json.loads(Path('bands/summary.json').read_text())
    report['before']=cache['before'][:12]+[cache['independent_before']]+cache['before'][12:]
    old=max(v['e'] for v in report['before']);save()
    def step(m):report['models']=m;save()
    models=exchange(allf,cfg,out,step)
    print('JOINT_RADIUS_BAND_MODELS',json.dumps(models),flush=True)
    seen=[]
    for m in reversed(models):
        if 'x' in m:
            x=np.asarray(m['x'])
            if all(np.max(abs(x-q))>1e-7 for q in seen):seen.append(x)
    for cand in seen:
        for factor in cfg['scales']:
            x=cand*factor;v=md.scan(groups,x,cfg['radius'],False);e=max(r['e'] for r in v);k=max(r['k'] for r in v)
            item=dict(factor=factor,e=e,k=k);report['amplitudes'].append(item);save()
            if e>=old-1.e-7 or k>cfg['verify_k']:continue
            gap=max(float(md.core.prev.prev.pair_gap(f.change(x),f.p,f.n,cfg['radius'])) for f in allf if f.p is not None)
            item['ball']=gap;save()
            if gap>0:continue
            chosen=x;item['accepted']=True;break
        if np.any(chosen):break
    np.savez_compressed(out/'joint-physical-radius-and-patch-weights.npz',x=chosen)
    report['after']=md.scan(groups,chosen,cfg['radius'],True)
    report['weights']=chosen.tolist()
    for i,(g,z) in enumerate(zip(groups,all_files)):
        z['physical_world']=np.stack([f.change(chosen) for f in g])
        np.savez_compressed(out/f'radius-and-band-spindle-{i}.npz',**z)
    for tag,g in zip(('known','south','north'),groups[13:]):
        np.savez_compressed(out/f'radius-and-band-sector-{tag}.npz',t=np.concatenate([np.full(len(f.s),f.t) for f in g]),
          s=np.concatenate([f.s for f in g]),u=np.concatenate([f.u for f in g]),fixed_metric=np.concatenate([f.H for f in g]),
          physical_world=np.concatenate([f.change(chosen) for f in g],axis=1))
    save();print('THIRTEEN_JOINT_RADIAL_WORLDS',json.dumps(dict(amplitudes=report['amplitudes'],after=report['after'])),flush=True)
    from flint import arb,ctx
    ctx.prec=150
    A=partition(cfg);x=chosen.reshape(-1,2);weights=[]
    for t in (0,1):
        weights.append(max(sum(arb(float(z))*arb(float(w)) for z,w in zip(row[t::2],x[:,t])) for row in A).upper())
    if float(max(weights))>1+1e-10:raise ValueError('interval partition overflow')
    extra=max(arb(0),weights[0]-1);d0=arb('7.156447802')+4*arb('3.570956612')*extra
    d1=arb('8.18243924378')-2*arb(float(cfg['terminal_stop']))*weights[1]
    report['endpoint']=dict(D0=str(d0),D1=str(d1),unmarked=str((d1-d0)/2),registered='2.288903162',
                             initial_weight=str(weights[0]),terminal_weight=str(weights[1]))
    if np.any(chosen):
        z=bd.independent(world,cfg);g=whole(z);report['new_before']=md.scan([g],zero,cfg['radius'],True)[0]
        report['new_after']=md.scan([g],chosen,cfg['radius'],True)[0]
        z['physical_world']=np.stack([f.change(chosen) for f in g]);np.savez_compressed(out/'radius-and-band-spindle-13.npz',**z)
    save();print('NEW_JOINT_RADIAL_WORLD',json.dumps({k:v for k,v in report.items() if k in ('endpoint','new_before','new_after')}),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
