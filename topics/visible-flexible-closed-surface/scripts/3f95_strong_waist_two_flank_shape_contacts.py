"""Price the actual Gram, two signed curvatures and common branch on both clamped flanks together."""
import argparse
import importlib.util
from pathlib import Path
import numpy as np
from scipy.optimize import linprog


def load(name):
    sel=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(sel);sel.loader.exec_module(m)
    return m


F=load('3f95_strong_waist_two_fixed_flanks')
Q,W,D=F.Q,F.W,F.D


def propose(sets,c,pre,raw,start,goals,contact):
    scales=np.maximum(start-goals,[.002,.03,.03]);rows=[[],[],[]];values=[[],[],[]]
    # Keep each phase represented. Pure sorting across all phases discards
    # relevant frontier rows when two phases have nearly the same score.
    for space in sets:
        for h,arc,b,gg in space.blocks:
            local=space.local(c,h,b)
            for _,_,grid in gg:
                for k,(dr,v) in enumerate(Q.contacts(grid,local,contact)):
                    if not len(v):continue
                    ix=np.argsort(v)[-min(3,len(v)):]
                    for i in ix:
                        g=space.axes.change(dr[i],h)
                        rows[k].append((b[:,None,None]*g[None]/scales[k]).ravel())
                        values[k].append((v[i]+(2.59 if k==1 else 0.)-goals[k])/scales[k])
    a=np.concatenate([np.array(x) for x in rows if len(x)])
    origin=np.concatenate([v for v in values if len(v)])
    # Disjoint angular or time derivatives stay distinct in the physical
    # witness set even if their scalar curvature values happen to coincide.
    columns=np.vstack([raw.ravel(),*[pre(v) for v in a]])
    mat=a@columns.T
    divisor=np.maximum(1.e-16,np.max(abs(mat),axis=0));mat/=divisor;columns/=divisor[:,None]
    candidates=[('regularized-normal',raw)]
    for trust in (3.,12.,40.):
        n=len(columns)
        constraints=np.vstack((np.c_[mat,-mat,-np.ones(len(a))],np.r_[np.ones(2*n),0.]))
        res=linprog(np.r_[np.zeros(2*n),1.],A_ub=constraints,b_ub=np.r_[-origin,trust],
                    bounds=[(0,None)]*(2*n)+[(0,None)],method='highs')
        if res.success:
            candidates.append(('common-shape-'+str(trust),((res.x[:n]-res.x[n:2*n])@columns).reshape(c.shape)))
    return candidates


def solve(parent,side,ns,m,nt,steps,c):
    fit=F.Geometry(parent,side,ns,m,nt,np.linspace(0,1,nt+1),[(35,43,.19,.26)])
    extra=F.Geometry(parent,side,ns,m,nt,(np.arange(nt+1)+.37)/(nt+1),[(41,53,.62,.84)])
    watch=F.Geometry(parent,side,ns,m,nt,(np.arange(nt+3)+.71)/(nt+3),[(47,61,.17,.53)])
    def scores(z):return np.maximum.reduce([space.score(z) for space in (fit,extra,watch)])
    if c is None:c=np.zeros(fit.shape)
    initial=current=scores(c)
    goals=np.asarray([.0,2.67,0.])
    scales=np.maximum(initial-goals,[.002,.03,.03])
    def merit(q):return float(np.max((q-goals)/scales))
    D.report('physical-common-shape-start',side=side,shape=fit.shape,current=initial.tolist())
    for i in range(steps):
        best=None
        # Smoother and more localized real position responses are tested
        # independently. Their score is recomputed on three full phase grids.
        for bend in ([6e-4,1e-2] if i%2==0 else [1e-4,2e-3]):
            raw,pre=F.Y.direct(fit,c,max(current[0],1e-14),bend,150,i==0)
            for name,d in propose((fit,extra),c,pre,raw,initial,goals,3):
                for a in (1.,.65,.32,.13,.045,.016,.005,.0015):
                    u=c+a*d;q=scores(u);v=merit(q)
                    if not v<merit(current)*(1-1e-6):continue
                    if best is None or v<best[0]:
                        best=(v,q,u,bend,name,a)
        if best is None:break
        v,current,c,bend,name,a=best
        D.report('physical-common-shape-accepted',side=side,step=i+1,merit=v,values=current.tolist(),
                 curvature_cost=bend,direction=name,alpha=a)
    return c


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('exterior','front','out'):p.add_argument(k,type=Path)
    p.add_argument('--warm',type=Path);p.add_argument('--spans',type=int,default=10)
    p.add_argument('--modes',type=int,default=4);p.add_argument('--time-controls',type=int,default=4)
    p.add_argument('--steps',type=int,default=5);o=p.parse_args()
    f=F.B.Family(F.R.Parent(o.exterior),o.front,0.,.12,0.,0.)
    warm=(None,None)
    if o.warm:
        source=F.Family(f,o.warm);warm=source.co
        if (source.ns,source.modes,len(warm[0]))!=(o.spans,o.modes,o.time_controls):raise ValueError('warm space differs')
    c=np.stack([solve(f,side,o.spans,o.modes,o.time_controls,o.steps,q) for side,q in zip(('upper','lower'),warm)])
    np.savez_compressed(o.out,c=c,spans=o.spans,modes=o.modes,parent=f.physical,g=f.original.metric_id,
                        source=F.C.sha(F.__file__),optimizer=F.C.sha(__file__))
    child=F.Family(f,o.out)
    D.report('joint-shape-terminal',physical=child.physical,archive=F.C.sha(o.out),parent=f.physical,
             material=W.material(*W.witnesses(child)),seams=F.C.H.H.checks(child))
    F.C.complete(child,83,149,15)
