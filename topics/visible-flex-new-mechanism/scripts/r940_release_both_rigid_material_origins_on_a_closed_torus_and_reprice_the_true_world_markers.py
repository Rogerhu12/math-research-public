"""Every time-dependent translation of a flat parameter torus is a diffeomorphism."""
import numpy as np
from scipy.optimize import linprog


class Origin:
    def __init__(self,shape,nodes,U,basis):
        self.shape=shape;self.nodes=nodes;self.U=U;self.basis=basis

    def six(self,t,x):
        u=(self.basis(self.nodes,np.asarray([t]))@self.U)[0]
        return self.shape.six(t,(x+u)%1)


def spectral(W,H):
    inv=np.linalg.inv(np.linalg.cholesky(H))
    T=inv[None]@W[:,:,1:3]
    G=T@T.swapaxes(-1,-2)
    e,V=np.linalg.eigh(G)
    return e,V,inv,T


def run(shape,H,old,chart,END,support,weights,price,D0,basis):
    x=chart.grid(73,35)
    x=np.vstack([x,[[.12293985,.44726230],[.19548062,.36210169],[.50757851,.55123529],
                    [.18470992,.75333898],[.69727481,.37255556]]])
    knots=np.linspace(0,END,13);t=np.unique(np.r_[np.linspace(0,END,39),knots])
    B=basis(knots,t);target=H(x);U=np.zeros((len(knots),2))
    W=old.sample(shape,x,t);tries=[]
    for step in range(3):
        e,v,Z,T=spectral(W,target);abs_error=abs(e-1);start=float(abs_error.max())
        nt,n=e.shape[:2]
        ids=set(np.argpartition(abs_error.ravel(),-900)[-900:].tolist())
        for j in range(nt):
            for k,sign in ((0,-1.),(1,1.)):
                a=np.argpartition(sign*(e[j,:,k]-1),-10)[-10:]
                ids.update(((j*n+a)*2+k).tolist())
        ti,xi,ki=np.unravel_index(sorted(ids),e.shape)
        vec=v[ti,xi,:,ki]
        cross=np.einsum('pi,pij->pj',vec,Z[xi])
        tangent=np.einsum('pi,pid->pd',cross,W[ti,xi,1:3])
        DD=W[ti,xi][:,[3,4,4,5]].reshape(-1,2,2,3)
        jac=2*np.einsum('pa,pajd,pd->pj',cross,DD,tangent)
        sg=np.sign(e[ti,xi,ki]-1)
        J=(sg[:,None,None]*B[ti,1:,None]*jac[:,None,:]).reshape(len(ti),-1)
        dim=2*(len(knots)-1)
        lp=linprog(np.r_[np.zeros(dim),1.],A_ub=np.c_[J,-np.ones(len(J))],
            b_ub=-abs(e[ti,xi,ki]-1),bounds=[(-.0035,.0035)]*dim+[(0,None)],method='highs')
        if not lp.success:break
        du=np.vstack([np.zeros(2),lp.x[:-1].reshape(-1,2)])
        chosen=None
        for scale in (1.,.5,.25,.125,.0625,.03125):
            candidate=Origin(shape,knots,U+scale*du,basis)
            mm=old.sample(candidate,support,[0,END])[:,:,0]
            m=float(price(mm[0],mm[1],weights,True)[0])
            rec=dict(step=step,scale=scale,macroscopic=m,linear=float(lp.x[-1]),before=start,active=len(ti))
            tries.append(rec)
            if m<.3*D0+.004:continue
            trial=old.sample(candidate,x,t);ec=spectral(trial,target)[0]
            p=float(abs(ec-1).max());rms=float(np.sqrt(np.mean(np.log(ec)**2)))
            rec.update(actual=p,rms=rms)
            if p<start-4e-6 and rms<=1.003*np.sqrt(np.mean(np.log(e)**2)):
                chosen=trial,U+scale*du;break
        if chosen is None:break
        W,U=chosen
    result=Origin(shape,knots,U,basis)
    return result,dict(knots=knots.tolist(),directions=U.tolist(),trials=tries,
        nonzero=bool(np.max(abs(U))>0),max_abs=float(abs(U).max()))
