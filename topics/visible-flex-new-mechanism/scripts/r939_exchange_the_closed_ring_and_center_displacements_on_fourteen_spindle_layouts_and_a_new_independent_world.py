"""Move actual material latitudes and their centers while keeping both polar caps and one middle metric."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

import r939_close_the_true_material_latitude_tangents_and_fit_their_radial_center_velocities_on_the_spindle as rings

bd, belt, md, ray = rings.bd, rings.belt, rings.md, rings.ray


class Frame(md.Frame):
    def __init__(self, t, s, u, y, H, p, n, model, cfg):
        self.t, self.s, self.u, self.Y, self.H, self.p, self.n = float(t),s,u,y,H,p,n
        self.P = md.core.cap.tangent(y)
        self.C = rings.ray.tr(np.linalg.inv(np.linalg.cholesky(H)))
        self.ids = np.flatnonzero(abs(s)<cfg['ring_end'])
        self.dim = 48
        self.bump = [None]*(self.dim-12)
        self.raw = []
        if t==.5 or not len(self.ids):
            return
        a = self.ids
        u1 = u[a,None]-np.arange(3)*2*np.pi/3
        self.W = np.stack(((1+np.cos(u1))/2,-np.sin(u1)/2,-np.cos(u1)/2))
        for mode in rings.spatial_jets(t,s[a],u[a],model):
            for sign in (1.,-1.):
                self.raw.append(rings.guarded(t,y[:,a],sign*mode,cfg))

    def directions(self, idx):
        out = np.zeros((self.dim,6,len(idx),3))
        if not self.raw:
            return out
        j = np.searchsorted(self.ids,idx)
        at = np.flatnonzero((j<len(self.ids)) & (self.ids[np.minimum(j,len(self.ids)-1)]==idx))
        if not len(at):
            return out
        slots = j[at]
        for q,raw in enumerate(self.raw):
            y = raw[:,slots]
            for k in range(3):
                a,b,c = self.W[:,slots,k,None]
                d = y*a
                d[2]+=y[0]*b
                d[4]+=y[1]*b
                d[5]+=2*y[2]*b+y[0]*c
                for l,time in enumerate((1-self.t,self.t)):
                    out[(3*q+k)*2+l][:,at]=time*d
        return out

    def change(self,x):
        y = self.Y.copy()
        if not self.raw:
            return y
        weights = x.reshape(8,3,2) @ np.array([1-self.t,self.t])
        for q,raw in enumerate(self.raw):
            if not np.any(weights[q]):
                continue
            a,b,c = (self.W@weights[q])[:,:,None]
            d = raw*a
            d[2] += raw[0]*b
            d[4] += raw[1]*b
            d[5] += 2*raw[2]*b+raw[0]*c
            y[:,self.ids] += d
        return y


def exchange(frames,cfg,out,report,save):
    dim=frames[0].dim
    x=np.zeros(dim)
    A=[np.c_[np.tile(np.eye(2),(1,dim//2)),np.zeros(2)]]
    b=[np.ones(2)]
    for f in frames:
        if f.t!=.5:
            mats,offs=f.geometry(cfg['radius'],cfg)
            for m,(base,is_k) in zip(mats,offs):
                A.append(np.c_[m,np.zeros(len(m))])
                b.append(np.maximum(cfg['max_k'],base+1e-9)-base if is_k else np.maximum(0.,base)-base)
    for i in range(cfg['cycles']):
        for f in frames:
            if f.t!=.5:
                rows,lim=f.metric(x,cfg['rays'])
                for m,v in zip(rows,lim):
                    A.append(np.c_[m,-np.ones(len(m))]);b.append(v)
        M=np.vstack(A);rhs=np.concatenate(b)
        lp=linprog(np.r_[np.zeros(dim),1.],A_ub=M,b_ub=rhs,bounds=[(0,1)]*(dim+1),method='highs')
        row=dict(status=int(lp.status),cycle=i);cache=dict(A=M,b=rhs)
        if lp.success:
            cache['winner']=lp.x
            row.update(e=float(lp.fun),x=lp.x[:-1].tolist(),step=float(np.max(abs(lp.x[:-1]-x))))
            x=lp.x[:-1]
        np.savez_compressed(out/f'closed-ring-model-{i:02d}.npz',**cache)
        report['models'].append(row);save()
        if not lp.success or row['step']<2e-8:
            break


def run(cfg,out):
    report=dict(source=47520291158,fits=[],models=[],trials=[],restored=[])
    def save():
        (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    world=rings.SavedWorld(cfg)
    model=rings.fit(world,cfg,out,report,save)
    print('MEASURED_MATERIAL_RING_CLOSURES',json.dumps(report['fits']),flush=True)
    io=rings.patch.portable
    groups=[];archives=[]
    def full(z):
        H=ray.tr(z['label_jac'])@z['fixed_anchor_at_mapped_point']@z['label_jac']
        return [Frame(t,z['s'],z['u'],y,h,p,n,model,cfg)
                 for t,y,h,p,n in zip(z['times'],z['physical_world'],H,z['poles'],z['pole_normals'])]
    for i in range(14):
        z=io.arrays(f'newradius/radius-and-band-spindle-{i}.npz')
        groups.append(full(z));archives.append(z)
        report['restored'].append(i);save()
    for tag in ('known','south','north'):
        z=io.arrays(f'newradius/radius-and-band-sector-{tag}.npz')
        g=[]
        for t in np.unique(z['t']):
            a=np.flatnonzero(z['t']==t)
            g.append(Frame(t,z['s'][a],z['u'][a],z['physical_world'][:,a],z['fixed_metric'][a],None,None,model,cfg))
        groups.append(g)
    cache=json.loads(Path('newradius/summary.json').read_text())
    report['before']=cache['after'][:13]+[cache['new_after']]+cache['after'][13:]
    base=max(r['e'] for r in report['before'])
    allf=[f for group in groups for f in group]
    zero=np.zeros(allf[0].dim);chosen=zero.copy()
    exchange(allf,cfg,out,report,save)
    directions=[]
    for m in reversed(report['models']):
        if 'x' in m:
            a=np.asarray(m['x'])
            if all(np.max(abs(a-v))>1e-7 for v in directions):
                directions.append(a)
    for a in directions:
        for fraction in cfg['scales']:
            x=fraction*a
            rows=md.scan(groups,x,cfg['radius'],False)
            e=max(r['e'] for r in rows); k=max(r['k'] for r in rows)
            test=dict(fraction=fraction,e=e,k=k);report['trials'].append(test);save()
            if e<base-8e-8 and k<=cfg['verify_k']:
                gap=max(float(md.core.prev.prev.pair_gap(f.change(x),f.p,f.n,cfg['radius'])) for f in allf if f.p is not None)
                test['ball']=gap;save()
                if gap<=0:
                    chosen=x;test['accepted']=True;break
        if np.any(chosen):
            break
    np.savez_compressed(out/'accepted-latitude-and-center-update.npz',x=chosen)
    report['after']=md.scan(groups,chosen,cfg['radius'],True);report['x']=chosen.tolist();save()
    print('FOURTEEN_CLOSED_RING_WORLDS',json.dumps({k:report[k] for k in ('models','trials','after')}),flush=True)
    for i,(g,z) in enumerate(zip(groups,archives)):
        z['physical_world']=np.stack([f.change(chosen) for f in g])
        np.savez_compressed(out/f'closed-ring-spindle-{i}.npz',**z)
    for tag,g in zip(('known','south','north'),groups[14:]):
        np.savez_compressed(out/f'closed-ring-sector-{tag}.npz',t=np.concatenate([np.full(len(f.s),f.t) for f in g]),
                s=np.concatenate([f.s for f in g]),u=np.concatenate([f.u for f in g]),
                physical_world=np.concatenate([f.change(chosen) for f in g],axis=1),fixed_metric=np.concatenate([f.H for f in g]))
    # Check the exact endpoint convex-combination coefficients. Each angular factor is in [0,1].
    from flint import arb,ctx
    ctx.prec=140
    parts=[sum(arb(float(x)) for x in chosen[l::2]).upper() for l in (0,1)]
    if not max(parts)<arb('1.000000001'):
        raise ArithmeticError('convex combination exceeds diameter tolerance')
    extra=max(arb(0),parts[0]-1)
    d0=arb('7.156447803')+4*arb('3.570956612')*extra
    cap_d1=arb('8.04042075')
    report['endpoint']=dict(weight=[str(x) for x in parts],D0=str(d0),D1_from_hard_caps=str(cap_d1),
                            E_from_hard_caps=str((cap_d1-d0)/2),material='2.2889031645006488')
    if np.any(chosen):
        z=bd.independent(world.world,cfg)
        H=ray.tr(z['label_jac'])@z['fixed_anchor_at_mapped_point']@z['label_jac']
        for it,t in enumerate(z['times']):
            z['physical_world'][it]=world.from_meridian(t,z['s'],z['u'],z['physical_world'][it],H[it])
        g=full(z);report['new_before']=md.scan([g],zero,cfg['radius'],True)[0]
        report['new_after']=md.scan([g],chosen,cfg['radius'],True)[0]
        z['physical_world']=np.stack([f.change(chosen) for f in g])
        np.savez_compressed(out/'closed-ring-spindle-14.npz',**z)
    save();print('NEW_CLOSED_RING_LAYOUT',json.dumps({k:report[k] for k in ('endpoint','new_before','new_after') if k in report}),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
