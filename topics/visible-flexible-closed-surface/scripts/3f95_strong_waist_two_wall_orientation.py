"""Restore positive-Gauss-curvature component signs on the two actual joined outer walls."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog

def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m

Q=load('3f95_strong_waist_both_released_returns')
R,C,W,S=Q.R,Q.C,Q.W,Q.S

def score(grids,co):
    rows=[g.values(co) for g in grids]
    return np.max([[r[k] for k in ('gram','curvature','positive_K_cone_debt')] for r in rows],axis=0)

def cuts(grid,co,count):
    return Q.contacts(grid,co,count)

def direction(grids,co,chol,budgets,cur,trust,pr,cap):
    rows=[];v=[];ob=[]
    for g in grids:
        for group,(j,z) in enumerate(cuts(g,co,17)):
            scale=budgets[group]
            if group==2:
                intercept=z/scale
            elif group==0:
                intercept=z/scale-1
            else:
                intercept=(z+2.59-scale)/.12
                scale=.12
            rows.extend(j/scale);v.extend(intercept);ob.extend([float(group==2)]*len(z))
    if pr is not None:
        for weight in pr:
            for axis in np.eye(3):
                for sign in (-1.,1.):
                    row=sign*weight[:,None]*axis/cap
                    rows.append(row);v.append(np.sum(row*co)-1/np.sqrt(3));ob.append(0.)
    rows=np.asarray(rows);v=np.asarray(v);ob=np.asarray(ob)
    rays=cho_solve(chol,rows.transpose(1,0,2).reshape(len(co),-1)).reshape(len(co),len(rows),3).transpose(1,0,2)
    norm=np.sqrt(np.maximum(1e-25,np.einsum('ijk,ijk->i',rays,rows)));rays/=norm[:,None,None]
    basis=rays.reshape(len(rows),-1)
    jac=rows.reshape(len(rows),-1)@basis.T
    scale=np.maximum(1e-9,np.max(abs(jac),axis=0));jac/=scale;basis/=scale[:,None]
    n=len(rows)
    A=np.vstack((np.c_[jac,-jac,-ob],np.r_[np.ones(2*n),0.]))
    fit=linprog(np.r_[np.zeros(2*n),1.],A_ub=A,b_ub=np.r_[-v,trust],bounds=[(0,None)]*(2*n)+[(0,None)],method='highs')
    if not fit.success:return None
    return ((fit.x[:n]-fit.x[n:2*n])@basis).reshape(co.shape)

def run(parent,out,spans,modes,phases,steps):
    controls=[]
    material=W.material(*W.witnesses(parent))
    for it,t in enumerate(np.linspace(0,1,phases)):
        arc=W.Through(parent,t);L=arc.length
        def grid(n,k,dr,da):
            special=np.unique(np.r_[arc.half.mid,L/2,L-arc.half.mid,0.,L])
            near=np.asarray(arc.half.outer_s(np.array([.006,.012,.018,.025,.04,.065,.096])))
            s=np.unique(np.r_[special,near,L-near,L*(np.arange(n)+dr)/n])
            return Q.Grid(arc,s,2*np.pi*(np.arange(k)+da)/k,spans,modes)
        gs=[grid(n,k,dr,da) for n,k,dr,da in ((72,89,.19,.43),(83,101,.61,.23),(94,113,.37,.69))]
        independent=grid(111,143,.53,.87)
        g=gs[0];c=np.zeros((g.A[0].shape[1],3))
        eq=np.einsum('i,uk->uik',W.bspline(L,spans)(L/2),W.fvectors(np.arange(6)*np.pi/3,modes)[0]).reshape(6,-1) if it in (0,phases-1) else None
        cap=max(1e-7,(material-.1853)/2)
        _,ds,du,dss,dsu,duu=g.A;f=g.f[:,None]
        H=(ds.T@ds+(du/f).T@(du/f)+dss.T@dss+2*(dsu/f).T@(dsu/f)+(duu/f**2).T@(duu/f**2))/len(f)
        H.flat[::len(H)+1]+=1e-8;chol=cho_factor(H)
        current=score(gs,c)
        # Allow a feasibility repair to spend actual Gram slack.  A field with
        # increased metric error is recorded as such, even if both signs improve.
        budget=np.array([max(.0068,1.55*current[0]),max(2.712,current[1]+.001),max(.005,current[2])])
        print(json.dumps(dict(stage='oriented-wall-start',t=t,physical=parent.physical,initial=current.tolist(),
                              limits=budget.tolist(),components=arc.half.branches)),flush=True)
        for step in range(steps):
            best=None
            for trust in (8.,28.):
                d=direction(gs,c,chol,budget,current,trust,eq,cap)
                if d is None:continue
                for a in (1.,.56,.31,.17,.085,.035,.012):
                    z=c+a*d;val=score(gs,z)
                    if val[0]>budget[0] or val[1]>budget[1] or val[2]>=current[2]-1e-7:continue
                    if eq is not None and np.max(np.linalg.norm(eq@z,axis=1))>cap:continue
                    if best is None or (val[2],val[0])<(best[0][2],best[0][0]):
                        best=(val,z,a,trust)
            if best is None:break
            current,c,alpha,trust=best
            print(json.dumps(dict(stage='oriented-real-step',t=t,step=step+1,score=current.tolist(),alpha=alpha,trust=trust)),flush=True)
        controls.append(c)
        print(json.dumps(dict(stage='oriented-independent-wall',t=t,values=score([independent],c).tolist())),flush=True)
    np.savez_compressed(out,c=controls,spans=spans,modes=modes,source=C.sha(__file__),
                        parent=parent.physical,g=parent.original.metric_id)

class Family(Q.Band):
    def __init__(self,parent,path):
        self.base=parent;self.original=parent.original;self.m=parent.m;self.rb=parent.rb;self.kind='outer'
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        with np.load(path,allow_pickle=False) as z:
            if str(z['parent'])!=parent.physical or str(z['g'])!=self.original.metric_id or str(z['source'])!=C.sha(__file__):
                raise ValueError('different coorientation field or parent')
            self.ns=int(z['spans']);self.modes=int(z['modes']);self.co=z['c']
        self.arc=W.Through(parent,0);self.spl=W.bspline(self.arc.length,self.ns)
        self.body=np.stack([self.change(c,h) for c,h in zip(self.co,np.linspace(0,np.pi/3,len(self.co)))])
        self.identity=dict(parent=parent.identity,archive=C.sha(path),source=C.sha(__file__),g=self.original.metric_id)
        self.physical=S.identity(self.identity)

def load_family(exterior,opening,inner,outer,orientation):
    return Family(Q.load_family(exterior,opening,inner,outer),orientation)

if __name__=='__main__':
    a=argparse.ArgumentParser()
    for name in ('exterior','opening','inner','outer','out'):a.add_argument(name,type=Path)
    a.add_argument('--steps',type=int,default=10)
    args=a.parse_args()
    parent=Q.load_family(args.exterior,args.opening,args.inner,args.outer)
    run(parent,args.out,30,11,7,args.steps)
    final=Family(parent,args.out)
    C.complete(final,91,193,21)
    print(json.dumps(dict(stage='complete-cooriented-wall-repair',physical=final.physical,identity=final.identity,
                          material=W.material(*W.witnesses(final)))),flush=True)
