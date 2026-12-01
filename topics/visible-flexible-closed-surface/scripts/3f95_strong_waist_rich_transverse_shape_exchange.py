"""Exchange actual shape-operator contact rows on both curved walls of a complete R436 position."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import minimize

sp=importlib.util.spec_from_file_location('cross',Path(__file__).with_name('3f95_strong_waist_rich_transverse_shape_cones.py'))
X=importlib.util.module_from_spec(sp);sp.loader.exec_module(X)
F=X.F;C=X.C;dot=F.dot


def contacts(grid,c,number,fraction,margin):
    sites=[]
    for ir,(rec,(sig,K)) in enumerate(zip(grid.rows,grid.targets,strict=True)):
        good=K>1e-8
        if not good.any():continue
        y,_=grid.evalrow(rec,c);_,v,u,A,B,D=y
        n=np.cross(v,u);n/=np.linalg.norm(n,axis=-1)[:,None]
        l,m,t=dot(A,n),dot(B,n),dot(D,n)
        ii=np.stack([np.stack([l,m],-1),np.stack([m,t],-1)],-2)
        inv=np.linalg.inv(np.linalg.cholesky(rec[1]))
        ev,vec=np.linalg.eigh(sig*inv@ii@np.swapaxes(inv,-2,-1))
        floor=K/2.69+np.minimum(.001,margin*np.maximum(K,0))
        for rank in (0,1):
            debt=floor-ev[:,rank]
            selected=np.flatnonzero(good&(debt>-.001))
            if not len(selected):continue
            selected=selected[np.argsort(-debt[selected])]
            chosen=[]
            for q in selected:
                if any(min(abs(q-a),len(K)-abs(q-a))<max(2,len(K)//12) for a in chosen):continue
                chosen.append(int(q))
                if len(chosen)>=3:break
            for q in chosen:
                sites.append((float(debt[q]),ir,q,rank,
                    (inv[q].T@vec[q,:,rank]).copy(),sig,K[q],n[q].copy(),y[:,q].copy()))
    sites.sort(key=lambda row:-row[0])
    ordered=[]
    # Cover the radial strata before pricing additional angular contacts at the same latitude.
    used=set()
    for pos,site in enumerate(sites):
        if site[1] not in used:
            ordered.append(site);used.add(site[1])
    for site in sites:
        if len(ordered)>=number:break
        if not any(site[1:4]==x[1:4] for x in ordered):ordered.append(site)
    rows=[];b=[]
    for debt,ir,q,rank,direc,sig,K,n,y in ordered[:number]:
        tx,tu=direc;_,v,u,A,B,D=y
        acc=tx**2*A+2*tx*tu*B+tu**2*D
        cx,cu=np.linalg.solve(np.array([[v@v,v@u],[v@u,u@u]]),np.array([v@acc,u@acc]))
        rb=grid.rows[ir][2];val=np.zeros(c.shape[:2])
        for k,(a1,b1) in enumerate(C.RULES[1:]):
            fac=(-cx,-cu,tx**2,2*tx*tu,tu**2)[k]
            val+=fac*rb[a1][:,None]*grid.angular[b1][q,None,:]
        rows.append(sig*(val[:,:,None]*(n@grid.rot.T)[None,None,:]).ravel())
        b.append(fraction*debt if debt>0 else debt)
    if not rows:return np.empty((0,c.size)),np.empty(0)
    return np.asarray(rows),np.asarray(b)


def solve(H,b,A,t):
    d=np.sqrt(np.maximum(H.diagonal(),1e-20));H/=d[:,None]*d[None,:]
    H.flat[::len(d)+1]+=1e-8
    factor=cho_factor(H,check_finite=False)
    delta=cho_solve(factor,b/d,check_finite=False)
    if not len(A):return delta/d,dict(sites=0)
    rows=A/d[None,:]
    Cinv=cho_solve(factor,rows.T,check_finite=False)
    S=rows@Cinv;target=t-rows@delta
    s=np.sqrt(np.maximum(S.diagonal(),1e-25))
    S/=s[:,None]*s[None,:];S=(S+S.T)/2
    S.flat[::len(S)+1]+=2e-7
    target/=s
    def fun(x):
        y=S@x
        return .5*(x@y)-target@x,y-target
    best=minimize(fun,np.zeros(len(t)),jac=True,bounds=[(0,None)]*len(t),
        method='L-BFGS-B',options=dict(ftol=1e-15,gtol=1e-10,maxiter=400,maxls=45))
    delta+=Cinv@(best.x/s)
    return delta/d,dict(sites=len(t),dual_iterations=int(best.nit),
        max_linear_debt=float(max(0,np.max(t-rows@delta))),update_norm=float(np.linalg.norm(delta/d)))


def main():
    p=argparse.ArgumentParser()
    for n in ('position','reference','overlay','out'):p.add_argument(n,type=Path)
    p.add_argument('--warm',type=Path);p.add_argument('--spans',type=int,default=30);p.add_argument('--modes',type=int,default=9)
    p.add_argument('--start',type=float,default=1.071);p.add_argument('--width',type=float,default=.28)
    p.add_argument('--rad',type=int,default=125);p.add_argument('--angles',type=int,default=87)
    p.add_argument('--steps',type=int,default=10);p.add_argument('--sites',type=int,default=96)
    p.add_argument('--merit',type=float,default=.14);p.add_argument('--fraction',type=float,default=.56)
    o=p.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    parent=X.Parent(o.position,o.reference,o.overlay,o.start,o.width);basis=F.Basis(o.spans,o.modes)
    coef=np.zeros((2,)+basis.shape)
    if o.warm:
        with np.load(o.warm,allow_pickle=False) as z:
            if str(z['base'])!=parent.physical or z['c'].shape!=coef.shape:raise ValueError('different complete input')
            coef=z['c'].copy()
    field=X.Field(parent,basis,coef);count=0
    for i,j in enumerate(field.ids):
        gs=[X.Q.Sector(field,j,o.rad,o.angles,.263,0.),X.Q.Sector(field,j,o.rad+11,o.angles+18,.763,.427),
            X.Q.Sector(field,j,o.rad+25,o.angles+28,.513,np.pi/3)]
        c=coef[i]
        def merit(s):return max(s[:,0])+o.merit*(max(s[:,2])+.4*max(s[:,3]))
        for step in range(o.steps):
            before=np.stack([g.scores(c) for g in gs]);peak=max(before[:,0])
            H=np.zeros((c.size,c.size));b=np.zeros(c.size);rows=[];t=[]
            for g in gs[:2]:g.build(c,H,b,1.,peak,.25,.0008)
            for g in gs:
                D,r=contacts(g,c,o.sites,o.fraction,.08)
                rows.extend(D);t.extend(r)
            delta,info=solve(H,b,np.array(rows),np.array(t));delta=delta.reshape(c.shape)
            ok=False
            for a in (1,.72,.5,.32,.20,.12,.07,.04,.02,.01,.005,.002,.001):
                trial=c+a*delta;s=np.stack([g.scores(trial) for g in gs])
                if merit(s)<merit(before)-1e-11 and max(s[:,1])<2.696:
                    c[:]=trial;ok=True;count+=1
                    path=o.out/'field.npz';np.savez(path,c=coef,base=parent.physical,name=parent.identity['original'],
                        metric=parent.original.metric_id,start=o.start,width=o.width,spans=o.spans,modes=o.modes)
                    print(json.dumps(dict(ring=j,step=step,alpha=a,before=before.tolist(),after=s.tolist(),
                        coefficient=hashlib.sha256(coef.tobytes()).hexdigest(),archive=C.F.sha(path),**info)),flush=True);break
            if not ok:
                print(json.dumps(dict(ring=j,rejected=step,before=before.tolist(),**info)),flush=True);break
    print(json.dumps(dict(accepted=count,coefficient=hashlib.sha256(coef.tobytes()).hexdigest(),
        rows=C.observe(field,o.rad+27,o.angles+46,9))),flush=True)


if __name__=='__main__':main()
