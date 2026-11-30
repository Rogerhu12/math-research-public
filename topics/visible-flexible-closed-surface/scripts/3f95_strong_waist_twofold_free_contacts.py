"""Three-grid physical contact exchange on both complete D2 return bands."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import linprog
from scipy.sparse.linalg import LinearOperator, lsmr

spec=importlib.util.spec_from_file_location('crossband',Path(__file__).with_name('3f95_strong_waist_twofold_free_equator.py'))
W=importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)
B=W.B
M=W.M


def rows(grid,c):
    res,sp,peak,info=grid.state(c)
    V,U,A,Bb,C,n,e,f,g,l,m,k=info
    X,Y=V/np.sqrt(grid.e)[...,None],U/np.sqrt(grid.g)[...,None]
    ang=.5*np.arctan2(np.sqrt(2)*res[...,1],res[...,0]-res[...,2])
    signed=[]
    for parity in (0,1):
        a=np.cos(ang+parity*np.pi/2);b=np.sin(ang+parity*np.pi/2)
        T=a[...,None]*X+b[...,None]*Y
        value=(a*a*res[...,0]+np.sqrt(2)*a*b*res[...,1]+b*b*res[...,2])
        direction=np.stack([2*(a/np.sqrt(grid.e))[...,None]*T,2*(b/np.sqrt(grid.g))[...,None]*T])
        signed.append((abs(value),np.sign(value)[None,...,None]*direction))
    c0=np.sqrt(e);z=np.sqrt(g-f*f/e);s=f/e
    ah=.5*np.arctan2(2*(m-s*l)/(z*c0),l/e-(k-2*s*m+s*s*l)/(z*z))
    cur=[]
    for parity in (0,1):
        a=np.cos(ah+parity*np.pi/2);b=np.sin(ah+parity*np.pi/2)
        p=a/c0-s*b/z;q=b/z
        T=p[...,None]*V+q[...,None]*U
        Q=p[...,None]**2*A+(2*p*q)[...,None]*Bb+q[...,None]**2*C
        h=B.dot(n,Q);va,ua=B.dot(V,Q),B.dot(U,Q)
        den=e*g-f*f
        x,y=(g*va-f*ua)/den,(e*ua-f*va)/den
        d=np.stack([-x[...,None]*n-2*(h*p)[...,None]*T,-y[...,None]*n-2*(h*q)[...,None]*T,
                    (p*p)[...,None]*n,(2*p*q)[...,None]*n,(q*q)[...,None]*n])
        cur.append((abs(h),np.sign(h)[None,...,None]*d))
    return signed,cur


def select(grid,fields,count,peaks):
    # Both eigendirections and every physical angular coordinate are retained
    # as possible contacts. Only the selection buffer merges nearby sites.
    out=[]
    for typ,parts in enumerate(fields):
        taken=set();rank=[]
        for branch,(value,d) in enumerate(parts):
            for ix in np.argpartition(value.ravel(),-min(value.size,8*count))[-8*count:]:
                i,j=np.unravel_index(ix,value.shape)
                rank.append((value[i,j]/peaks[typ],i,j,branch))
        for v,i,j,branch in sorted(rank,reverse=True):
            key=(int(grid.v[i]*90),int((grid.u[j]%np.pi)*26),branch)
            if key in taken:continue
            taken.add(key);d=parts[branch][1][:,i,j]/peaks[typ]
            mats=[]
            for a,r in zip(grid.a,grid.r):
                l=sum(r[x][i,:,None]*(a[y][j]@f)[None,:] for (x,y),f in zip(W.ORD[1:],d))
                mats.append(l.ravel())
            out.append((typ,v,np.concatenate(mats)))
            if len(taken)==count:break
    return out


class Sobolev:
    def __init__(self,b,smooth):
        from numpy.polynomial.legendre import leggauss
        xx,ww=leggauss(6)
        q=((np.arange(b.n)[:,None]+(xx[None,:]+1)/2)/b.n).ravel()
        weights=np.tile(ww/(2*b.n),b.n)
        p,dp,dd=(b.B[0](q,j) for j in range(3))
        mass,one,two=[t.T@(weights[:,None]*t) for t in (p,dp,dd)]
        self.b=b;self.solves=[]
        for k in np.r_[0,2*np.arange(1,b.m+1),2*np.arange(1,b.m+1)]:
            H=(1+k*k+smooth*k**4)*mass+(1+2*smooth*k*k)*one+smooth*two
            self.solves.append(cho_factor((H+H.T)/2,lower=True))

    def inverse(self,A):
        d=len(self.solves);n=self.b.B[0].c.shape[1]
        z=A.reshape(len(A),3,n,d)
        out=np.empty_like(z)
        for j,fac in enumerate(self.solves):
            rhs=z[:,:,:,j].reshape(-1,n)
            out[:,:,:,j]=cho_solve(fac,rhs.T).T.reshape(len(A),3,n)
        return out.reshape(A.shape)


def peaks(tables):
    return np.array([max(np.max(row) for tab in tables for row,_ in tab[j]) for j in (0,1)])


def fit(p,outer,o,out):
    b=W.Basis(o.spans,o.modes);c=np.zeros(b.ends[-1])
    grids=[W.Grid(p,b,outer,o.rad+n,o.angles+m,d) for n,m,d in ((0,0,.18),(7,12,.71),(11,18,.43))]
    green=[Sobolev(b,h) for h in (.0002,.002)]
    pre=W.regularizer(b)
    for step in range(o.steps):
        tables=[rows(g,c) for g in grids]
        pk=peaks(tables);old=[g.report(c) for g in grids]
        print(json.dumps(dict(stage='D2-full-contact-parent',outer=outer,step=step,actual=p.physical_id,
                      peaks=pk.tolist(),sites=old)),flush=True)
        a=sum((select(g,tab,o.contacts,pk) for g,tab in zip(grids,tables)),[])
        vals=np.array([x[1] for x in a]);A=np.stack([x[2] for x in a])
        htest=np.random.default_rng(543).normal(size=len(c))
        # Explicit physical rows equal the weighted backward accumulation,
        # including meridional and mixed derivatives on both halves.
        if step==0:
            g=grids[0];i,j=4,8;t=tables[0][1][0][1][:,i,j]
            F=np.zeros((5,len(g.v),len(g.u),3));F[:,i,j]=t
            full=g.back(F,W.ORD[1:])
            lhs=full@htest
            rhs=np.sum(g.apply(htest,W.ORD[1:])[:,i,j]*t)
            if abs(lhs-rhs)>2e-9*(1+abs(lhs)+abs(rhs)):raise ArithmeticError('full band curvature transpose')
        best=None
        for H in green:
            inv=H.inverse(A)
            scales=np.sqrt(np.maximum(np.sum(A*inv,axis=1),1e-18))
            dirs=-inv/scales[:,None]
            # Put broad real Gauss-Newton displacements beside signed local
            # Riesz representatives. linprog may use either direction of each.
            proposals=[]
            for g in (grids[step%3],):
                for kw in (.012,.07,.22):
                    op,rhs,_=g.op(c,o,kw)
                    sop=LinearOperator(op.shape,matvec=lambda x:op.matvec(pre*x),rmatvec=lambda x:pre*op.rmatvec(x))
                    ls=lsmr(sop,rhs,maxiter=o.iterations,damp=.0005,atol=1e-9,btol=1e-9)
                    proposals.append(pre*ls[0])
            dirs=np.vstack([dirs,proposals])
            gains=A@dirs.T
            scale=np.maximum(np.max(abs(gains),axis=0),1e-12)
            dirs/=scale[:,None];gains/=scale[None,:]
            for trust in (.20,.65,1.6):
                # Nonnegative amounts on the oriented Riesz rays and signed
                # Gauss-Newton proposals, all with a common normalized budget.
                gd=np.column_stack([gains,-gains[:,-len(proposals):]])
                dd=np.vstack([dirs,-dirs[-len(proposals):]])
                K=np.block([[gd,-np.ones((len(A),1))],[np.ones((1,len(dd))),np.zeros((1,1))]])
                lp=linprog(np.r_[np.zeros(len(dd)),1.],A_ub=K,b_ub=np.r_[-vals,trust],
                           bounds=[(0,None)]*len(dd)+[(None,None)],method='highs')
                if not lp.success:continue
                dx=lp.x[:-1]@dd
                for alpha in (1.,.7,.4,.2,.08,.03,.01,.003):
                    v=c+alpha*dx
                    rr=[g.report(v) for g in grids]
                    pp=np.array([max(g[key][0] for g in rr) for key in ('gram','curvature')])
                    ratio=pp/pk;score=max(ratio)
                    if score<1-2e-7 and (best is None or score<best[0]):
                        best=(score,v,rr,H,alpha,trust,float(lp.fun))
        if best is None:
            print(json.dumps(dict(stage='D2-full-contact-stop',step=step,outer=outer,peaks=pk.tolist())),flush=True)
            break
        _,c,rr,_,alpha,trust,pred=best
        np.savez_compressed(out,reference=p.physical_id,outer=outer,spans=b.n,modes=b.m,c=c,
                            metric='R395-original-angular-mean')
        print(json.dumps(dict(stage='D2-full-contact-accepted',outer=outer,step=step+1,alpha=alpha,
                     trust=trust,prediction=pred,rows=rr,field=hashlib.sha256(c.tobytes()).hexdigest())),flush=True)


def main():
    a=argparse.ArgumentParser()
    for key in ('shoulder','old','yaw','out'):a.add_argument(key,type=Path)
    a.add_argument('--spans',type=int,default=36);a.add_argument('--modes',type=int,default=10)
    a.add_argument('--contacts',type=int,default=23);a.add_argument('--steps',type=int,default=9)
    a.add_argument('--iterations',type=int,default=110);a.add_argument('--rad',type=int,default=38)
    a.add_argument('--angles',type=int,default=78);a.add_argument('--curvature-target',type=float,default=2.63)
    o=a.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    pair=lambda dr:[f if f.exists() else None for f in [dr/'outer.npz',dr/'inner.npz']]
    f=W.Field(o.shoulder,*pair(o.old),overlays=[pair(o.yaw)])
    data=pair(o.yaw)
    if all(x is None for x in data):raise ValueError('missing actual yawed physical parent')
    for outer,name in ((True,'outer.npz'),(False,'inner.npz')):
        fit(f,outer,o,o.out/name)
    f.append(*pair(o.out))
    se=B.seams(f)
    if max(se)>5e-11:raise ArithmeticError('nonmatching final six jets')
    print(json.dumps(dict(stage='independent-complete-contact-field',seams=se,**M.observe(f,57,111,5))),flush=True)


if __name__=='__main__':main()
