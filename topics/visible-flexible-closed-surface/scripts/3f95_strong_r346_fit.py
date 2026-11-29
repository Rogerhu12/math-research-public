"""Design one R346/M15 bridge, freeze its rotational metric, refine all XYZ components."""
import json
import math
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import solveh_banded, LinAlgError

ROOT = Path(__file__).resolve().parent


def module(name):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name,ROOT/(name+".py"))
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


physical = module("3f95_strong_r346_fields")
L = physical.LENGTH
H = physical.HEIGHT


def axis(P):
    W = P.copy()
    s = np.maximum(abs(P[...,2])-.78,0.)
    W[...,2] = np.sign(P[...,2])*np.where(s<.02,s*s/.04,s-.01)
    return W


def axis_diagonal(P):
    D = np.ones_like(P)
    D[...,2] = np.clip((abs(P[...,2])-.78)/.02,0.,1.)
    return D


def banded_operator():
    path = ROOT/"3f95_short_banded_bridge.py"
    src = path.read_text()
    def change(a,b):
        nonlocal src
        if src.count(a) != 1:
            raise ValueError(f"Unexpected source for {a}")
        src = src.replace(a,b)
    change("support=-(normal*P).sum(axis=2)", "support=-(normal*axis(P)).sum(axis=2)")
    change("tang=-(P[i]-n[i]*(P[i]*n[i]).sum(axis=1)[:,None])/area[i,:,None]",
           "W=axis(P[i]);tang=-(W-n[i]*(W*n[i]).sum(axis=1)[:,None])/area[i,:,None]")
    change("j=dot(-n[i],(0,0))", "j=dot(-n[i]*axis_diagonal(P[i]),(0,0))")
    mark="        J=[j*w[i,:,None] for j in blocks]"
    change(mark,"""        if opts.dynamic:
            # Differentiate both denominators of the rotational design objective.
            ebar=blocks[0].mean(axis=0)
            gbar=blocks[2].mean(axis=0)
            blocks[0]-=(1+met[i,:,0,None])*ebar
            blocks[2]-=(1+met[i,:,2,None])*gbar
            blocks[1]-=.5*met[i,:,1,None]*(ebar+gbar)
""" + mark)
    ns = dict(__name__="R346_banded_XYZ",__file__=str(path),axis=axis,axis_diagonal=axis_diagonal)
    exec(compile(src,str(path),"exec"),ns)
    return SimpleNamespace(**{k:ns[k] for k in ("normal_system","arrays","objective")})


def means(model,x):
    e,_,g = model.metric(x)
    return np.stack([v.reshape(model.shape).mean(axis=1) for v in (e,g)],axis=1)


def smoother(x):
    z = np.clip(x,0.,1.)
    return z**3*(10+z*(-15+6*z))


class Target:
    def __init__(self,path):
        with np.load(path) as z:
            self.knots,self.pva = z["knots"].copy(),z["pva"].copy()
            self.identity = str(z["seedSHA"])
        self.path = path
        self.sha = physical.digest(path)
        self.seam = .0001

    def evaluate(self,t):
        t = np.asarray(t)
        j = np.clip(np.searchsorted(self.knots,t,side="right")-1,0,len(self.knots)-2)
        h = self.knots[j+1]-self.knots[j]
        z = (t-self.knots[j])/h
        # The literal endpoint scalar triples specify one C2 piecewise quintic.
        q = np.stack([1-10*z**3+15*z**4-6*z**5,z-6*z**3+8*z**4-3*z**5,
                      .5*z**2-1.5*z**3+1.5*z**4-.5*z**5,
                      10*z**3-15*z**4+6*z**5,-4*z**3+7*z**4-3*z**5,
                      .5*z**3-z**4+.5*z**5],axis=1)
        values = np.concatenate((self.pva[j],self.pva[j+1]),axis=1)
        raw = np.einsum("ir,irc,ir->ic",q,values,h[:,None]**np.array([0,1,2,0,1,2]))
        left = 1-smoother((3*t/self.seam-1)/2)
        right = 1-smoother((3*(1-t)/self.seam-1)/2)
        R = .675+L*(1-t)
        w = .000055*(R/.5)**(-17)
        f,_,_ = physical.warp(physical.COAST+L*t)
        return ((1-left-right)[:,None]*raw + left[:,None]*np.column_stack((np.ones(len(t)),f*f))
                + right[:,None]*np.column_stack((1+w*w,R*R)))


def freeze(folder,b,ends,seed):
    x,n,m = seed
    t = np.linspace(0,1,513)
    # This 181-angle symmetric quadrature only selects the metric knots.
    # The resulting literal positive quintic target is never fitted again.
    u = (np.arange(181)+.5)*np.pi/(3*181)
    vals = []
    for group in np.array_split(t,17):
        model = b.Field(ends,group,u,n,m,L,operator=False)
        vals.extend(means(model,x))
    curve = CubicSpline(t,np.asarray(vals),axis=0)
    z = np.stack([curve(t,nu=d) for d in range(3)],axis=1)
    dest = folder/"frozen-target.npz"
    np.savez_compressed(dest,knots=t,pva=z,seedSHA=physical.digest(folder/"design.npz"),
                        length=L,portSHA=ends.port_sha,collarSHA=ends.state_sha)
    target=Target(dest)
    tcheck=np.linspace(0,1,8193)
    if np.min(target.evaluate(tcheck))<=.08:
        raise ValueError("Proposed scalar target loses its positive margin")
    return target


def transfer(b, previous, n, m):
    x,n0,m0 = previous
    ng = 7*max(n,n0)+1
    ts = np.linspace(0,1,ng)
    old = b.radial(ts,n0,0)@x.reshape(n0-1,3*m0+2)
    nc = min(old.shape[1],3*m+2)
    c = np.zeros((n-1,3*m+2))
    c[:,:nc] = np.linalg.lstsq(b.radial(ts,n,0),old[:,:nc],rcond=None)[0]
    return c.ravel()


def summary(kernel,model,x,target):
    obs,_,op,support,dirs=kernel.arrays(model,x,target)
    P = obs[0]
    return dict(gram=float(op.max()),rms=float(np.sqrt((op*op).mean())),
                maxK=float(max(abs(d[-1]).max() for d in dirs)),minW=float(support.min()),
                minArea=float(obs[-1].min()),maxNorm=float(np.linalg.norm(P,axis=2).max()),
                maxMixed=float(np.hypot(np.linalg.norm(P[:,:,:2],axis=2)+2.197,P[:,:,2]+.233).max()))


def admissible(row):
    return (row["minW"]>.125 and row["maxK"]<8.80 and row["minArea"]>.15
            and row["maxNorm"]<1.873 and row["maxMixed"]<3.747)


def save(path,x,n,m,ends,target):
    np.savez_compressed(path,x=x,spans=n,modes=m,length=L,collarSHA=ends.state_sha,
                        portSHA=ends.port_sha,frozenSHA=target.sha if target else "design")


def level(folder,b,ends,kernel,prior,n,m,count,target,tag):
    dynamic=target is None
    x = transfer(b,prior,n,m)
    # The observation and fit use different material samples, including both rims.
    def grid(check):
        nr=(4 if check else 3)*n+11
        na=(7 if check else 4)*m+(43 if check else 23)
        shift=.363 if check else .5
        t=np.unique(np.r_[0,.095,1,(np.arange(nr)+shift)/nr])
        u=(np.arange(na)+(.271 if check else .5))*np.pi/(3*na)
        if check:u=np.unique(np.r_[0,u,np.pi/3])
        return b.Field(ends,t,u,n,m,L,operator=False)
    train,check=grid(False),grid(True)
    opt=SimpleNamespace(dynamic=dynamic,peak_weight=4.,kw=.009,sw=.09,kappa=8.08,support=.17)
    tf=target.evaluate(train.t) if target else None
    cf=target.evaluate(check.t) if target else None
    def measured(model,v,fixed):
        return summary(kernel,model,v,means(model,v) if dynamic else fixed)
    start=measured(check,x,cf);best=start;bestx=x.copy()
    hist=[];mu=1e-4;dest=folder/(tag+".npz")
    for step in range(count):
        current=means(train,x) if dynamic else tf
        Hs,g,w=kernel.normal_system(train,x,current,opt)
        loss,_=kernel.objective(train,x,current,w,opt)
        sc=1/np.sqrt(np.maximum(Hs[0],1e-12))
        for d in range(len(Hs)):
            Hs[d,:len(x)-d] *= sc[d:]*sc[:len(x)-d]
        diag=Hs[0].copy()
        took=False
        for trial in range(8):
            Hs[0]=diag+mu
            try:dx=sc*solveh_banded(Hs,-g*sc,lower=True,check_finite=False)
            except LinAlgError:
                mu*=6
                continue
            for alpha in [1.,.5,.25,.125,.0625,.03125,.015625]:
                y=x+alpha*dx
                tg=means(train,y) if dynamic else tf
                value,_=kernel.objective(train,y,tg,w,opt)
                if value>=loss:continue
                chk=measured(check,y,cf)
                if not admissible(chk):continue
                if chk["gram"]<best["gram"] or not admissible(best):
                    best=chk;bestx=y.copy()
                x=y;mu=max(1e-9,mu*.65);took=True
                break
            if took:break
            mu*=6
        if not took:break
        hist.append([step+1,chk["gram"],chk["rms"],chk["minW"],chk["maxK"]])
        if (step+1)%8==0:
            print(json.dumps(dict(stage=tag,step=step+1,observed=chk,best=best["gram"])),flush=True)
    save(dest,bestx,n,m,ends,target)
    log=dict(stage=tag,spans=n,modes=m,variables=len(x),design=dynamic,
             metricSHA=target.sha if target else None,stateSHA=physical.digest(dest),start=start,best=best,trajectory=hist)
    print(json.dumps({k:v for k,v in log.items() if k!="trajectory"}),flush=True)
    return (bestx,n,m),log


def optimize(folder,port,pilot=False):
    b,ends = physical.endpoints(folder,port)
    kernel = banded_operator()
    x = (np.zeros(4),3,0)
    first=[(8,4,12),(16,7,16)] if pilot else [(8,5,24),(16,8,38),(32,12,42)]
    records=[]
    for n,m,steps in first:
        x,row=level(folder,b,ends,kernel,x,n,m,steps,None,f"design-{n}-{m}")
        records.append(row)
    save(folder/"design.npz",*x,ends,None)
    g=freeze(folder,b,ends,x)
    ladder=[(16,7,8),(32,12,12)] if pilot else [(32,12,28),(64,18,40),(96,24,46)]
    for n,m,steps in ladder:
        x,row=level(folder,b,ends,kernel,x,n,m,steps,g,f"fixed-{n}-{m}")
        records.append(row)
    (folder/"bridge-search.json").write_text(json.dumps(records,indent=2)+"\n")
    return records,g
