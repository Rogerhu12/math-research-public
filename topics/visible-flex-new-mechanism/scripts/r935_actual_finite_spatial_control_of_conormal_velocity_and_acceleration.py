"""True finite Cartesian combinations of ring position, conormal velocity and radial acceleration."""
import numpy as np
from scipy.optimize import lsq_linear


def weighted_coefficients(field,co,weights):
    rows=np.asarray(co).reshape(len(field.rings),3,field.count,3,3)
    return (rows*np.asarray(weights).reshape(len(field.rings),3,1,1,1)).reshape(field.size,3)


def responses(field,co,y,p):
    n=3*len(field.rings)
    return np.stack([field.value(y,p,weighted_coefficients(field,co,row)) for row in np.eye(n)],axis=1)


class TrainingRows:
    def __init__(self,S,d,chart,field,co,D):
        y=d.grid.y;p=d.grid.p
        fwd=chart.forward(y,p);z=chart.F.reference(fwd[:,0,0])['M']
        J=fwd[:,1:3];self.L=np.linalg.cholesky(J@z@J.swapaxes(1,2))
        self.six=d.six;self.units=responses(field,co,y,p);self.tau=.03*D
        self.y=y;self.p=p

    def rows(self,x,near,cap,need):
        z=self.six+np.einsum('ndij,d->nij',self.units,x)
        T=z[:,1:3];B=np.linalg.solve(self.L,T)
        G=B@B.swapaxes(1,2)
        eig,Q=np.linalg.eigh(G);dev=np.abs(eig-1.)
        at=np.unravel_index(np.argmax(dev),dev.shape)
        I=T@T.swapaxes(1,2);inv=np.linalg.inv(np.linalg.cholesky(I))
        N=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(N,axis=1);N/=area[:,None]
        H=z[:,3:];II=np.einsum('niv,nv->ni',H,N)[:,[0,1,1,2]].reshape(-1,2,2)
        principal,V=np.linalg.eigh(inv@II@inv.swapaxes(1,2))
        kx=np.unravel_index(np.argmax(abs(principal)),principal.shape)
        out=dict(eta=float(dev[at]),peak_at=[float(self.y[at[0]]),float(self.p[at[0]])],
                 curvature=float(np.max(abs(principal))*self.tau),
                 curvature_at=[float(self.y[kx[0]]),float(self.p[kx[0]])],
                 relative_sixth=float(np.mean(dev**6)**(1./6.)),minimum_area=float(np.min(area)),
                 diameter_model='fixed parent phase-zero D for this precursor')
        if not np.isfinite([out['eta'],out['curvature'],out['relative_sixth'],out['minimum_area']]).all():
            raise ArithmeticError('nonfinite ring Cartesian fit')
        if not need:return out
        w=np.sqrt(.06+(dev.max(axis=1)/max(.001,out['eta']))**4)
        H0=self.units[:,:,1:3];Hn=np.einsum('nij,ndjv->ndiv',np.linalg.inv(self.L),H0)
        raw=np.einsum('niv,ndjv->ndij',B,Hn)
        dG=raw+raw.swapaxes(-1,-2)
        residual=G-np.eye(2);mats=[];rhs=[]
        def add(a,b,weight):
            if len(b):
                mats.append(weight*a/np.sqrt(len(b)));rhs.append(-weight*b/np.sqrt(len(b)))
        for i,j,fac in ((0,0,1.),(0,1,np.sqrt(2.)),(1,1,1.)):
            add(dG[:,:,i,j]*w[:,None],residual[:,i,j]*w,fac)
        for k,side in ((0,-1.),(1,1.)):
            excess=side*(eig[:,k]-1.)-cap
            ix=np.flatnonzero(excess>0.)
            if len(ix)>32:ix=ix[np.argsort(excess[ix])[-32:]]
            if len(ix):
                q=Q[ix,:,k];row=side*np.einsum('ni,ndij,nj->nd',q,dG[ix],q)
                add(row,excess[ix],2.)
        for k in (0,1):
            kk=principal[:,k];ix=np.flatnonzero(abs(kk)*self.tau>near)
            if len(ix)>64:ix=ix[np.argsort(abs(kk[ix]))[-64:]]
            if not len(ix):continue
            v=np.einsum('ni,nij->nj',V[ix,:,k],inv[ix])
            c=v[:,[0,0,1]]*v[:,[0,1,1]]*np.array([1.,2.,1.])
            Hv=np.einsum('ni,niv->nv',c,H[ix])
            gamma=np.linalg.solve(I[ix],np.einsum('niv,nv->ni',T[ix],Hv)[:,:,None])[:,:,0]
            dHv=np.einsum('ni,ndiv->ndv',c,self.units[ix,:,3:])-np.einsum('ni,ndiv->ndv',gamma,H0[ix])
            Tv=np.einsum('ni,niv->nv',v,T[ix])
            dTv=np.einsum('ni,ndiv->ndv',v,H0[ix])
            row=(np.einsum('nv,ndv->nd',N[ix],dHv)-2*kk[ix,None]*np.einsum('nv,ndv->nd',Tv,dTv))
            add(self.tau*np.sign(kk[ix,None])*row,abs(kk[ix])*self.tau-near,3.)
        return out,np.vstack(mats),np.concatenate(rhs)


def fit(S,diffs,diameters,chart,field,co,rules):
    models=[TrainingRows(S,d,chart,field,co,D) for d,D in zip(diffs,diameters,strict=True)]
    n=3*len(field.rings);x=np.zeros(n)
    initial=[m.rows(x,.98,.5,False) for m in models]
    def objective(vals):
        return max(t['eta'] for t in vals)+.45*max(t['relative_sixth'] for t in vals)+3*max(0.,max(t['curvature'] for t in vals)-1.)
    base=initial;steps=[]
    for k in range(rules['cartesian_inner_steps']):
        cap=.88*max(v['eta'] for v in base)
        ans=[m.rows(x,rules['curvature_target'],cap,True) for m in models]
        J=np.vstack([v[1] for v in ans]+[.01*np.eye(n)])
        rhs=np.concatenate([v[2] for v in ans]+[-.01*x])
        dx=lsq_linear(J,rhs,bounds=(-.55-x,1.15-x),tol=5.e-8,max_iter=80)
        line=[];best=None
        for t in (1.,.4,.16,.064,.0256):
            zz=x+t*dx.x
            try:v=[m.rows(zz,.98,cap,False) for m in models]
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                line.append(dict(t=t,error=str(exc)));continue
            eligible=all(u['curvature']<=max(1.,w['curvature'])+.0003 for u,w in zip(v,initial,strict=True))
            val=objective(v);line.append(dict(t=t,eligible=eligible,values=v,score=val))
            if eligible and val<objective(base)-1.e-9 and (best is None or val<best[0]):best=val,zz,v
        steps.append(dict(iteration=k,ls_status=int(dx.status),ls_optimality=float(dx.optimality),line=line))
        if best is None:break
        _,x,base=best
    return x,dict(initial=initial,final=base,history=steps,weights=x.tolist(),
                  fixed_chart=chart.degrees,global_normal_ball_or_curvature_certificate=False)
