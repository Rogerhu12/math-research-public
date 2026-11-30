"""Finite Cartesian Gram and normal-curvature bounds in each actual parent tangent plane."""
import numpy as np
from scipy.optimize import linprog
from scipy import sparse
from r935_two_measured_gauss_fields_and_their_affine_spatial_blend import Mesh,multiply


def sym(a):
    return (a+a.swapaxes(-1,-2))*.5


def hessian(six):
    return six[..., [3,4,4,5],:].reshape(*six.shape[:-2],2,2,3)


def extreme(A,high):
    values,vectors=np.linalg.eigh(A)
    index=-1 if high else 0
    return values[:,index],vectors[:,:,index]


class Section:
    def __init__(self,S,grid,phase):
        self.C=Mesh(S,grid,phase)
        self.ids=np.r_[self.C.upper,self.C.lower];self.half=len(self.C.upper)
        self.Y=self.C.Y[self.ids]
        T=self.Y[:,1:3]
        self.L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        self.e=self.L@T
        self.n=np.cross(self.e[:,0],self.e[:,1])
        ref=np.linalg.inv(np.linalg.cholesky(S.base.reference(grid.y)['M']))
        self.M=np.tile(np.repeat(ref,len(grid.p),axis=0),(2,1,1))
        U,_,V=np.linalg.svd(self.M@T,full_matrices=False)
        self.U=U@V
        projected=np.einsum('nia,nabz,njb->nijz',self.L,hessian(self.Y),self.L)
        self.gamma=np.einsum('nijz,nkz->nijk',projected,self.e)
        self.fields=[(S.basis.jets(self.C.y[self.ids[s]],self.C.p[self.ids[s]],'mode'),
                      S.basis.jets(self.C.y[self.ids[s]],self.C.p[self.ids[s]],'xyz_mode'))
                     for s in (slice(None,self.half),slice(self.half,None))]
        self.design=S.basis

    def delta(self,dx):
        Y=np.empty_like(self.Y)
        for j,(bc,xyz) in enumerate(self.fields):
            ind=slice(j*self.half,(j+1)*self.half)
            d=dx.reshape(2,-1)[j]
            f=np.einsum('nki,k->ni',bc,d[:self.design.n])
            Y[ind]=multiply(f,self.C.delta[self.ids[ind]])+np.einsum('nki,kz->niz',xyz,d[self.design.n:].reshape(-1,3))
        return Y

    def supports(self,dx,cfg,K,keep):
        Y=self.Y+self.delta(dx);T=Y[:,1:3];old=self.L@T;target=self.M@T
        E=old@self.e.swapaxes(1,2);z=np.einsum('niz,nz->ni',old,self.n)
        G=2*sym(E)-np.eye(2)
        H=np.einsum('nia,nabz,njb->nijz',self.L,hessian(Y),self.L)-np.einsum('nijk,nkz->nijz',self.gamma,old)
        opts=cfg['angles'];t=cfg['tan_theta'];rho=cfg['projected_tangent_lower']
        s=t/np.sqrt(1+t*t)/np.cos(np.pi/opts)
        hi=np.sqrt(1+cfg['relative_target']);lo=np.sqrt(1-cfg['relative_target'])
        cuts=[];peaks={}
        def pick(kind,res):
            peaks[kind]=float(np.max(res))
            count=min(keep,self.half)
            return np.r_[np.argsort(res[:self.half])[-count:],self.half+np.argsort(res[self.half:])[-count:]]
        def tangent(kind,res,v,A,L,k):
            i=pick(kind,res)
            cov=np.zeros((len(i),6,3))
            cov[:,1:3]=(np.einsum('ni,nij->nj',v[i],L[i])[:,:,None]*A[i,None,:])*k
            cuts.append((kind,i,res[i],cov))
        sv,u=extreme(target@target.swapaxes(1,2),True);sv=np.sqrt(np.maximum(0.,sv))
        direction=np.einsum('ni,niz->nz',u,target)/np.maximum(sv,1e-300)[:,None]
        tangent('gram_upper',sv/hi-1,u,direction,self.M,1/hi)
        ls,u=extreme(sym(target@self.U.swapaxes(1,2)),False)
        tangent('gram_lower',1-ls/lo,u,np.einsum('ni,niz->nz',u,self.U),self.M,-1/lo)
        ls,u=extreme(sym(E),False)
        tangent('plane_lower',rho-ls,u,np.einsum('ni,niz->nz',u,self.e),self.L,-1.)
        nz=np.linalg.norm(z,axis=1)
        tangent('tilt',nz-rho*t,z/np.maximum(nz,1e-300)[:,None],self.n,self.L,1.)
        worst=np.full(len(Y),-np.inf);eig=np.zeros((len(Y),2));vec=np.zeros((len(Y),3))
        for sign in (-1,1):
            for j in range(opts):
                angle=2*np.pi*j/opts
                w=sign*self.n+s*(np.cos(angle)*self.e[:,0]+np.sin(angle)*self.e[:,1])
                M=np.einsum('nijz,nz->nij',H,w)/K-G
                val,v=extreme(M,True);take=val>worst
                worst[take]=val[take];eig[take]=v[take];vec[take]=w[take]
        ids=pick('curvature_cone',worst);v=eig[ids];w=vec[ids]
        b=np.einsum('ni,nij->nj',v,self.L[ids]);uv=np.einsum('ni,niz->nz',v,self.e[ids])
        gam=np.einsum('ni,nijk,nj->nk',v,self.gamma[ids],v)
        coeff=np.einsum('ni,nij->nj',gam,self.L[ids])
        cov=np.zeros((len(ids),6,3))
        cov[:,1:3]=-coeff[:,:,None]*w[:,None,:]/K-2*b[:,:,None]*uv[:,None,:]
        second=np.stack((b[:,0]**2,2*b[:,0]*b[:,1],b[:,1]**2),axis=1)
        cov[:,3:]=second[:,:,None]*w[:,None,:]/K
        cuts.append(('curvature_cone',ids,worst[ids],cov))
        rows=[]
        for kind,i,val,co in cuts:
            J=self.C.columns(self.ids[i])
            grad=np.einsum('niz,njiz->nj',co,J)
            rows.extend((kind,float(a-d@dx),d) for a,d in zip(val,grad))
        return rows,peaks


def proposal(S,grids,phases,c,physical,diameter,warm):
    fields=[Section(S,g,float(b)) for g in grids for b in phases]
    n=S.basis.count;cfg=c['tangent_cone'];K=cfg['curvature_ratio']/(.1*diameter)
    kinds=['gram_upper','gram_lower','plane_lower','tilt','curvature_cone','curvature','ball',
           'inner_diameter','material_motion','material_chord']
    weights=np.array(cfg['weights'])
    slots={name:i for i,name in enumerate(kinds)}
    system=[];rhs=[];trace=[]
    def add(kind,offset,g):
        if kind not in slots or not np.all(np.isfinite(g)) or not np.isfinite(offset):return
        row=np.zeros(n+len(kinds));row[:n]=g;row[n+slots[kind]]=-1.
        system.append(row);rhs.append(-offset)
    for batch in physical:
        for kind,v,d in batch:
            if kind!='metric':add(kind,v,d)
    def oracle(dx,keep):
        allpeaks={}
        for sec in fields:
            cuts,peaks=sec.supports(dx,cfg,K,keep)
            for key,value in peaks.items():allpeaks[key]=max(value,allpeaks.get(key,-np.inf))
            for k,v,g in cuts:add(k,v,g)
        for batch in physical:
            for k,v,d in batch:
                if k in slots:allpeaks[k]=max(allpeaks.get(k,-np.inf),float(v+d@dx))
        sums=sum(weights[slots[k]]*max(0.,v) for k,v in allpeaks.items())
        return sums,allpeaks
    zero=np.zeros(n);f0,p0=oracle(zero,cfg['cuts_per_half'])
    for w in warm:oracle(w,1)
    bounds=[(-cfg['control_box'],cfg['control_box'])]*n+[(0,None)]*len(kinds)
    scale=np.tile(np.r_[np.full(S.basis.n,cfg['blend_unit']),np.full(S.basis.side_count-S.basis.n,cfg['xyz_unit'])],2)
    abscone=sparse.vstack((sparse.eye(n),-sparse.eye(n)))
    absrows=sparse.hstack((abscone,sparse.csr_matrix((2*n,len(kinds))),-sparse.vstack((sparse.eye(n),sparse.eye(n)))))
    budget=sparse.hstack((sparse.csr_matrix((1,n+len(kinds))),sparse.csr_matrix((1/scale)[None,:])))
    fixed=sparse.vstack((absrows,budget),format='csr')
    bounds+= [(0,None)]*n
    obj=np.r_[np.zeros(n),weights,cfg['l1_cost']/scale];best=None;fbest=np.inf
    for it in range(cfg['exchange_rounds']):
        cuts=sparse.hstack((sparse.csr_matrix(np.asarray(system)),sparse.csr_matrix((len(rhs),n))))
        matrix=sparse.vstack((cuts,fixed),format='csr')
        lp=linprog(obj,A_ub=matrix,b_ub=np.r_[rhs,np.zeros(2*n),cfg['l1_budget']],bounds=bounds,method='highs',
                   options={'time_limit':cfg['lp_seconds']})
        if lp.x is None:
            trace.append(dict(round=it,status=int(lp.status),message=lp.message));break
        dx=lp.x[:n];score,peaks=oracle(dx,cfg['cuts_per_half'])
        score+=cfg['l1_cost']*float(np.sum(abs(dx)/scale))
        trace.append(dict(round=it,relaxed_lower=float(lp.fun),full_model=score,full_peaks=peaks,
                          solver_status=int(lp.status),max_control=float(np.max(abs(dx))),cuts=len(rhs)))
        if score<fbest:fbest,best=score,dx.copy()
        if lp.success and score<=lp.fun+cfg['exchange_tolerance']:break
    info=dict(center_score=f0,center_peaks=p0,model_score=None if best is None else fbest,
              target_curvature=K,diameter_at_center=diameter,visited=len(fields),
              all_tangent_directions_at_these_nodes=True,records=trace,continuous_surface_certified=False)
    return best,info
