"""Compare one coupled spatial strain update with its finite spectral minimax combination."""
import json,sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import r939_solve_the_full_symmetric_strain_of_the_frozen_spindle_sphere_and_separate_both_finite_metric_bounds as elastic

old=elastic.old
field=old.field
mod=old.mod


def pair_gap(j,p,n,r):
    _,X,N=elastic.balls.frame(j,p,n)
    d,ii=cKDTree(X-r*N).query(X+r*N,k=2)
    which=(ii[:,0]==np.arange(len(X))).astype(int)
    return float(np.max(2*r-d[np.arange(len(X)),which]))


def all_gaps(w,r):
    return max(pair_gap(j,p,n,r) for j,p,n in zip(*w))


def certificates(block,r):
    reads=[elastic.balls.scan(j,p,n,r) for j,p,n in zip(block.j,block.p,block.n)]
    i=min(range(len(reads)),key=lambda k:reads[k]['radius_upper_pair'])
    row=reads[i].copy()
    row.update(time=float(block.ts[i]),largest_defect=max(x['excess'] for x in reads),
               exact_dyadic_pair_radius=elastic.balls.cert(block.j[i],block.p[i],block.n[i],row['ids']))
    return row


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    mod.native.fit.f.wide.setup(.048)
    tref=cfg['frozen_time'];r=cfg['target_reach']
    src=[np.load(Path('input')/f'final-six-{i}.npz') for i in range(3)]
    report=dict(original=json.loads((Path('input')/'summary.json').read_text())['final'],stages=[],
                final=[],fixed_midpoint=tref,parent=cfg['source_run'],opposed_original=[])
    layers=[]
    def save():
        (out/'summary.json').write_text(json.dumps(report,indent=2,default=lambda x:x.item())+'\n')
        np.savez_compressed(out/'accepted-changes.npz',**{f'c_{i}':v for i,(_,v) in enumerate(layers)})
    save()
    for i,z in enumerate(src):
        b=field.Block(z,cfg,1)
        if not np.array_equal(b.reference(tref),z['reference']):raise ValueError('restored midpoint differs')
        cert=certificates(b,r);report['opposed_original'].append(cert);save()
        print('OPPOSED_PARENT',i,json.dumps(cert),flush=True)
    blocks=[field.Block(z,cfg,1) for z in src[:2]]
    for st,plan in enumerate(cfg['plans']):
        now=[b.evaluate((b.j,b.p,b.n),tref) for b in blocks]
        gaps=[all_gaps((b.j,b.p,b.n),r) for b in blocks]
        base=old.prior.score(now)+8*max(0.,*gaps)
        coef,data=elastic.symmetric_fit(blocks,tref,plan)
        np.savez_compressed(out/f'coupled-{st}.npz',coefficients=coef)
        rec=dict(plan=plan,frequency_solve=data,selected=None,trials=[])
        report['stages'].append(rec);save()
        print('COUPLED_SYSTEM',st,json.dumps(data),flush=True)
        guard,x,detail=elastic.minimize_sup(blocks,tref,plan,coef)
        np.savez_compressed(out/f'finite-cones-{st}.npz',coefficients=guard,weights=x)
        rec['cone']=detail;save()
        print('FINITE_SEPARATION',st,json.dumps(detail),flush=True)
        winner=None;best=base
        for name,d in [('symmetric-strain',coef),('finite-cones',guard)]:
            if abs(d).max()<1e-12:continue
            increments=[elastic.h.increments(b,tref,plan,d) for b in blocks]
            for h in cfg['amplitudes']:
                trial=[(b.j+h*step,b.p,b.n) for b,step in zip(blocks,increments)]
                rr=[b.evaluate(w,tref) for b,w in zip(blocks,trial)]
                gd=[all_gaps(w,r) for w in trial]
                val=old.prior.score(rr)+8*max(0.,*gd)
                rec['trials'].append(dict(branch=name,amplitude=h,score=val,opposed=gd,reads=rr))
                limit=max(2e-8,max(gaps)+2e-8)
                if val<best-1e-7 and max(max(z['balls']) for z in rr)<=2e-8 and max(gd)<=limit:
                    best=val;winner=(name,h,d,trial)
        if winner is not None:
            name,amp,d,trial=winner;rec['selected']=[name,amp]
            layers.append((plan,amp*d))
            for b,w in zip(blocks,trial):b.accept(w)
        save()
        print('COUPLED_STEP',st,json.dumps([base,best,rec['selected'],len(rec['trials'])]),flush=True)
    for i,z in enumerate(src):
        b=field.Block(z,cfg,1);g=b.reference(tref).copy()
        for plan,c in layers:b.j+=elastic.h.increments(b,tref,plan,c)
        if not np.array_equal(b.reference(tref),g):raise ValueError('fixed reference moved')
        q=b.evaluate((b.j,b.p,b.n),tref)
        q['opposed']=certificates(b,r) if layers else report['opposed_original'][i]
        q['time_finite_metric_peaks']=[mod.read(j[None],g)[0]['max'] for j in b.j]
        q['change']=float(np.linalg.norm(b.j[:,0]-z['world'][:,0],axis=-1).max())
        a=old.prior.anchor
        d1,_=a.diameter(a.cloud(b.p[-1]));_,d0=a.diameter(a.cloud(b.p[0]))
        mark=float(Fraction(d1-d0-4,2*a.UNIT))-1e-10
        q['endpoint']=a.transfer(b.j[0,0],b.j[-1,0],b.s,b.u,b.p[[0,-1]],mark)
        report['final'].append(q)
        np.savez_compressed(out/f'final-six-{i}.npz',world=b.j,poles=b.p,pole_normals=b.n,s=b.s,u=b.u,
                            times=b.ts,reference=g,reference_time=tref)
        save();print('COUPLED_END',i,json.dumps(q),flush=True)


if __name__=='__main__':main()
