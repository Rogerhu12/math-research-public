"""Actual 13b7 waist refinement with signed Gram, principal-curvature and material rows."""
import argparse
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix


def mod(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    obj=importlib.util.module_from_spec(sp);sp.loader.exec_module(obj);return obj


X=mod('3f95_short_waist_cooriented_full_xyz')
P=mod('3f95_short_waist_true_peak_positions')
J=X.J


def real_space(parent,n,m):
    reference=J.Waist()
    s=J.Eq.space(X.A,parent,n,np.arange(1,m+1),3)
    def factors(j,t):
        t=np.asarray(t)
        if j==5:x=s.arc.length(j,t)-s.arc.edges[5]+s.core
        elif j==0:x=s.arc.length(j,t)+s.L/2
        elif j==4:x=parent.flat*t-(parent.ri-1)
        elif j==1:x=s.L-s.core+parent.flat*t
        else:return [csr_matrix((len(t),s.nr)) for _ in range(3)]
        _,_,_,_,rt,zt,_,_,rtt,ztt,_,_=reference._data(j,t)
        speed=np.hypot(rt,zt);sp=(rt*rtt+zt*ztt)/speed
        active=(x>=0)&(x<=s.L);q=np.clip(x/s.L,0,1)
        b,b1,b2=[s.bs(q,k) for k in range(3)]
        return [csr_matrix(active[:,None]*z) for z in (b,b1*(speed/s.L)[:,None],
                               b2*(speed/s.L)[:,None]**2+b1*(sp/s.L)[:,None])]
    s.factors=factors
    return s


def material_row(s,c,parent):
    u=np.arange(6)*np.pi/3
    jets=[];grad=[]
    for h in (0.,np.pi/3):
        raw=parent.six(0,[0.],u,h)[0][0]
        a=X.A.J.fs(u-h,s.ks,0)
        V=np.einsum('r,uk->urk',s.bs(.5),a)
        co,sn=np.cos(h),np.sin(h);R=np.array([[co,sn,0],[-sn,co,0],[0,0,1.]])
        jets.append(raw+(V.reshape(6,-1)@c)@R);grad.append((V,R))
    best=-1.
    for keys in itertools.combinations(range(6),3):
        pts=[a[list(keys)]-a[list(keys)].mean(axis=0) for a in jets]
        rr=[np.sqrt(np.sum(p*p)/3) for p in pts]
        gap=rr[0]-rr[1]
        if abs(gap)<=best:continue
        best=abs(gap);d=0.
        for i,((V,R),q,r) in enumerate(zip(grad,pts,rr)):
            d=d+np.sign(gap)*(-1.)**i*np.einsum('urk,uj->rkj',V[list(keys)],q@R.T)/(3*r)
    return d,best


def measured(grids,c,s,parent):
    rows=[a.evaluate(c) for a in grids]
    tube=grids[-1].tube(c)
    mat=X.material(s,c,parent)
    return rows,tube,mat


def proposals(rows,walls,metric,s,peak):
    allj=np.concatenate([j for j,b in rows+walls])
    vals=np.concatenate([b for j,b in rows+walls])
    k=sum(len(b) for j,b in rows)
    Z=metric.inverse(allj).reshape(len(vals),-1)
    K=allj.reshape(len(vals),-1)@Z.T
    scale=np.sqrt(np.maximum(np.diag(K),1e-16))
    strength=peak/np.median(scale[:k])
    K=K*(strength/scale)
    n=len(vals); gram=np.r_[np.ones(k),np.zeros(n-k)]
    A=np.column_stack([K,-K,-gram])/peak
    b=np.r_[-vals[:k],-vals[k:]]/peak
    for radius in (2.0,8.0,28.0):
        mat=np.vstack([A,np.r_[np.ones(2*n),0.]])
        ret=linprog(np.r_[np.full(2*n,1e-5),1.],A_ub=mat,b_ub=np.r_[b,radius],
                    bounds=[(0,None)]*(2*n+1),method='highs')
        if ret.success:
            step=((ret.x[:n]-ret.x[n:2*n])*(strength/scale))@Z
            yield step.reshape(-1,3)


def main():
    p=argparse.ArgumentParser();p.add_argument('--warm',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--spans',type=int,default=64);p.add_argument('--degree',type=int,default=31)
    p.add_argument('--rad',type=int,default=83);p.add_argument('--angles',type=int,default=117)
    p.add_argument('--steps',type=int,default=14);p.add_argument('--sites',type=int,default=12)
    p.add_argument('--expected');o=p.parse_args();parent=X.C.Outer();s=real_space(parent,o.spans,o.degree)
    with np.load(o.warm,allow_pickle=False) as f:
        identity=X.sha(f['c'])
        assert str(f['physical_parent'])=='13b7ec9a' and str(f['target'])=='R395-original-angular-mean'
        if o.expected and o.expected!=identity:raise ValueError(('different real field',identity))
    c=J.Eq.load(o.warm,s)
    grids=[X.Grid(s,parent,o.rad+dr,o.angles+du,off,True) for dr,du,off in ((0,0,.29),(11,18,.73),(23,32,.11))]
    hold=X.Grid(s,parent,o.rad+29,o.angles+40,.453,True)
    rz=[P.Riesz(s,v) for v in (.065,.13,.035)]
    accepted=0;o.out.parent.mkdir(parents=True,exist_ok=True)
    def save():
        np.savez(o.out,c=c,ks=s.ks,spans=s.spans,equator_multiplicity=3,eps=parent.eps,roots=parent.bs,
                 physical_parent='13b7ec9a',target='R395-original-angular-mean')
    print('start',json.dumps(dict(parent=identity,rows=measured(grids,c,s,parent),hold=hold.evaluate(c))),flush=True)
    for step in range(o.steps):
        data=[P.Data(g,c) for g in grids];old,tube,gap=measured(grids,c,s,parent)
        peak=max(q['peak'] for q in old);k0=max(q['K'] for q in old)
        mrow,mat=material_row(s,c,parent);goal=1/.370
        rows=[r for q in data for r in q.metric(q,o.sites)]
        # All hard walls use signed excess. The current point is feasible whenever its original observations are.
        walls=[(j,b-peak) for q in data for j,b in q.walls(5,max(goal-.002,k0+.00001),peak,scale=.06)]
        walls.append((-.10*mrow[None,...],np.array([.10*(.1852-mat)])))
        best=None;historical=None;denied={}
        for stage in range(3):
            for delta in proposals(rows,walls,rz[stage],s,peak):
                for alpha in (1.,.55,.27,.13,.06,.025,.01):
                    y=c+alpha*delta;obs,tub,mt=measured(grids,y,s,parent)
                    worst=max(a['peak'] for a in obs);curv=max(a['K'] for a in obs)
                    if historical is None or worst<historical[0]:historical=(worst,y)
                    if worst>=peak or any(a['peak']>=b['peak'] for a,b in zip(obs,old)):why='gram'
                    elif curv>max(goal,k0-2e-6):why='curvature'
                    elif max(a['rmax'] for a in obs)>=1.85 or tub['support']<=.370 or tub['offset']>=2:why='geometry'
                    elif mt<=.185:why='material'
                    else:
                        if best is None or worst<best[0]:best=(worst,y,obs,tub,mt,alpha)
                        continue
                    denied[why]=denied.get(why,0)+1
            if historical is not None:
                rows.extend(v for q,g in zip(data,grids) for v in q.metric(P.Data(g,historical[1]),3))
            if best is not None:break
        if best is None:
            print('stopped',json.dumps(dict(denied=denied,peak=peak,K=k0)),flush=True);break
        _,c,obs,tub,mat,alpha=best;accepted+=1;save()
        print('accepted',json.dumps(dict(n=accepted,coef=X.sha(c),fit=obs,hold=hold.evaluate(c),tube=tub,material=mat,alpha=alpha)),flush=True)
    save();print('final',json.dumps(dict(accepted=accepted,parent=identity,coefficient=X.sha(c),
           archive=hashlib.sha256(o.out.read_bytes()).hexdigest(),fit=measured(grids,c,s,parent),hold=hold.evaluate(c))),flush=True)


if __name__=='__main__':main()

