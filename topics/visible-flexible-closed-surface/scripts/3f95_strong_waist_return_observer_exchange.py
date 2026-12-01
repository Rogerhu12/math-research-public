"""Continue the literal wall controls by adding the independent nineteen-phase contacts."""
import argparse
import json
from copy import copy
from importlib import import_module
from pathlib import Path
import numpy as np

E=import_module('3f95_strong_waist_return_small_edge')
O=import_module('3f95_strong_waist_foot_closed_observer')
R,D,J=E.R,E.R.D,E.R.J


def sites(arc,folder,phase,expected):
    ss=[];us=[]
    for j in (0,1,4,5):
        z=json.loads((folder/f'chart-{j}-phase-{phase:02d}.json').read_text())
        if z['identity']!=expected or z['phase']!=phase or z['j']!=j:
            raise ValueError('different full-observer field/grid')
        for _,(chart,x,u,h) in z['values'].values():
            if chart!=j:raise ValueError('wrong chart')
            s,live=arc.half.scalar(j,np.array([x]))
            if live[0]:
                ss.append(float(s[0] if j<3 else arc.length-s[0]));us.append(u)
    if not ss:raise ValueError('no outer contact')
    s=np.unique(np.clip(np.concatenate([np.array(ss)+d for d in (0.,-.0017,.0021)]),0,arc.length))
    u=np.unique(np.remainder(np.concatenate([np.array(us)+d for d in (0.,-.010,.013)]),2*np.pi))
    return s,u


def grid(study,c,folder,i,identity):
    h=i*np.pi/54
    b=J.tbasis(study.nt,h)
    s,u=sites(study.arc,folder,i,identity)
    arc=copy(study.arc);arc.t=h/(np.pi/3)
    q=D.Q.Grid.__new__(D.Q.Grid)
    q.nr,q.nu=len(s),len(u)
    radial=[study.spl(s,k) for k in range(3)]
    angular=D.W.fvectors(u,study.modes)
    q.A=[R.T.Tensor(radial[a],angular[b]) for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    q.f=np.repeat(arc.fv(s),len(u))
    q.k=np.arange(1,study.modes+1)
    q.kg=np.repeat(arc.Kg(s),len(u))
    q.sign=np.ones(len(s)*len(u))
    def data(t):
        arc.t=t
        seq=[arc.baseline(s[a:a+5],u) for a in range(0,len(s),5)]
        return np.concatenate(seq,axis=1).reshape(6,-1,3)
    q.base=data(0.)
    c0=study.local(c,0.,J.tbasis(study.nt,0.))
    eig=q.values(c0,True)[1][3]
    q.sign=np.where(np.sum(eig,axis=1)>=0,1.,-1.)
    if h:q.base=data(h/(np.pi/3))
    return h,b,q


def solve(args):
    p=E.parent(args.field,args.exterior,args.previous)
    original=R.Family(p,args.coarse)
    if original.physical!='c4631de35de4249dc6db3e975b241b938cee4a22079452fab5cb9b87a9351455':
        raise ValueError('requires the literal five accepted steps')
    identity=[original.physical,p.original.metric_id,[89,153,19],D.C.sha(O.__file__)]
    folder=args.output;folder.mkdir(exist_ok=True)
    study=R.Repair(p,8,6,13,args.cache)
    c=original.co.copy()
    old_blocks=len(study.blocks)
    study.blocks.extend(grid(study,c,args.observed,i,identity) for i in range(19))
    study.trans=study.make_inverse()
    ceiling=.010735269916733549
    last=folder/'state.json'
    first=1
    if last.exists():
        info=json.loads(last.read_text())
        path=folder/info['file']
        if info['parent']!=original.physical or D.C.sha(path)!=info['sha']:
            raise ValueError('foreign continuation')
        r=R.Family(p,path);c=r.co.copy();first=int(info['step'])+1
    prev=study.nonlinear(c)
    if prev[0]>=ceiling:raise ValueError(('enlarged grid exceeds the fixed cap',prev))
    D.report('curvature-exchange-start',parent=original.physical,restored_step=first-1,
             previous_samples=sum(x.f.size for _,_,x in study.blocks[:old_blocks]),
             added_samples=sum(x.f.size for _,_,x in study.blocks[old_blocks:]),
             joint=prev.tolist(),metric_budget=ceiling)
    for step in range(first,args.steps+1):
        rows,bias,soft=study.contacts(c,ceiling)
        best=None
        for radius,d in R.directions(study,rows,bias,soft):
            for alpha in (1.,.5,.2,.08,.03,.01,.003,.001):
                cand=c+alpha*d
                material=study.material(cand)
                if material<.1851:continue
                score=study.nonlinear(cand)
                if score[0]>ceiling or R.merit(score)>=R.merit(prev)-1.e-7:continue
                if best is None or R.merit(score)<R.merit(best[0]):
                    best=score,cand,material,radius,alpha
                break
        if best is None:
            D.report('curvature-exchange-stopped',step=step,joint=prev.tolist())
            break
        prev,c,mat,rad,alpha=best
        path=folder/f'position-{step:03d}.npz'
        tmp=folder/'position.partial'
        with tmp.open('wb') as out:
            np.savez_compressed(out,c=c,points=study.points,modes=study.modes,
                g=p.original.metric_id,source=D.C.sha(R.__file__),parent=p.physical)
        tmp.replace(path)
        info=dict(parent=original.physical,file=path.name,sha=D.C.sha(path),step=step)
        tmp=last.with_suffix('.partial');tmp.write_text(json.dumps(info));tmp.replace(last)
        D.report('curvature-exchange-accepted',**info,field=R.Family(p,path).physical,
                 curvature=prev[1],orientation_debt=prev[2],gram=prev[0],material=mat,
                 rows=len(rows),rad=rad,alpha=alpha)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('field','exterior','coarse','observed','cache','output'):p.add_argument(k,type=Path)
    p.add_argument('previous',type=Path,nargs=2)
    p.add_argument('--steps',type=int,default=15)
    solve(p.parse_args())
