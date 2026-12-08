"""Complete anisotropic graph changes with a single frozen metric and already solved Green adjoints."""
import numpy as np
from scipy.sparse.linalg import splu
from curvature_radial_weight import CurvatureMetric
from frozen_shape_step import ScalarFields, rows_for
from frozen_registered_metric import green_load, samples, report, power_parts
from curved_material_quadratic import stiffness, solve
from curved_green_stress import cov, independent_adjoint
from complete_soft_height import missing_fields
from ray_graph_world import Functions, A, spectrum, geodesic
from tilted_height_world import pack

B=np.array([0.,1.,0.])

class Shape:
    def __init__(self,span):
        self.span=np.asarray(span)
        self.scalar=ScalarFields(span)
        self.vertical=Functions(span,3)
        self.n=self.scalar.n+self.vertical.n
        self.scales=np.r_[np.ones(self.scalar.bank[0].n),np.full(self.scalar.bank[1].n,.045),
                          np.full(self.vertical.n,.16)]
    def exponent(self,X,c,order):
        a=self.scalar.jets(X,c[:self.scalar.n],order);b=self.vertical.jets(X,c[self.scalar.n:],order)
        # output indices are sample, differential coordinate(s), world component
        return tuple(x[...,None]*A+y[...,None]*B for x,y in zip(a,b))
    def map(self,x,D,c,second=None):
        E=self.exponent(x,c,2 if second is not None else 1)
        factor=np.exp(E[0]);u=D@E[1]
        tangent=factor[:,None,:]*(D+x[:,None,:]*u)
        if second is None:return x*factor,tangent
        S=second;ss=np.empty_like(S)
        for i,j,k in ((0,0,0),(0,1,1),(1,1,2)):
            ff=np.einsum('ni,nijq,nj->nq',D[:,i],E[2],D[:,j])+np.einsum('ni,niq->nq',S[:,k],E[1])
            ss[:,k]=factor*(S[:,k]+D[:,i]*u[:,j]+D[:,j]*u[:,i]+x*(ff+u[:,i]*u[:,j]))
        return np.concatenate(((x*factor)[:,None],tangent,ss),axis=1)
    def packed(self,P,c):
        W=geodesic(P)
        return pack(self.map(W[:,0],W[:,1:3],c,W[:,3:]))
    def physical(self,P,c,d):
        return spectrum(self.packed(P,c),d)


def second_direction_load(rows,u,eta,table,target,X,D):
    rec,residual=report(table,target);total=table[2].sum()
    work=np.empty((len(X),2,4));start=0
    for ids,V,Bt,w,metric,area in rows:
        a=area.ravel();sl=slice(start,start+len(a))
        inv=metric.reshape(-1,2,2)/a[:,None,None]
        du=cov(Bt,u,ids).reshape(-1,2)
        g=(inv@du[:,:,None])[:,:,0];t=np.sum(g*du,axis=1);tang=D[sl]
        direct=(tang*B)@tang.transpose(0,2,1)
        beta=np.einsum('nji,ni->nj',tang,X[sl]*B)
        for j,p in enumerate((2,6)):
            de=cov(Bt,eta[:,j],ids).reshape(-1,2);ell=(inv@de[:,:,None])[:,:,0]
            phi,prime=power_parts(residual[sl],p,True)
            ten=(phi-rec['I'][j])[:,None,None]*inv/(2*total)
            ten-=(prime/(total*t))[:,None,None]*g[:,:,None]*g[:,None,:]
            ten+=.5*(g[:,:,None]*ell[:,None,:]+ell[:,:,None]*g[:,None,:])
            ten-=.5*np.sum(g*de,axis=1)[:,None,None]*inv
            ten*=(w.ravel()*a)[:,None,None]
            work[sl,j,0]=2*np.einsum('nij,nij->n',ten,direct)
            work[sl,j,1:]=2*np.einsum('nki,nkl,nl->ni',tang,ten,beta)
        start+=len(a)
    if start!=len(X):raise ArithmeticError('short full hemisphere load')
    return work


def all_columns(lv,target,model):
    rows,n,waist,tail=rows_for(lv,lv['area'],lv['A']);tab=samples(rows,lv['green'])
    vertical=second_direction_load(rows,lv['green'],lv['radial_adjoints'],tab,target,lv['X'],lv['D'])
    packs=[]
    for basis,work in ((model.scalar,lv['radial_work']),(model.vertical,vertical)):
        cols=np.zeros((2,basis.n))
        for j,e in enumerate(np.eye(basis.n)):
            for lo in range(0,len(work),14000):
                sl=slice(lo,lo+14000)
                h,dh=basis.jets(lv['X'][sl],e,1)
                cols[:,j]+=np.sum(work[sl,:,0]*h[:,None],axis=0)+np.einsum('npi,ni->p',work[sl,:,1:],dh)
        packs.append(cols)
    return report(tab,target)[0],np.hstack(packs)


def evaluate(lv,target,model,c,retain=False):
    X,D=model.map(lv['X'],lv['D'],c)
    area=np.linalg.norm(np.cross(D[:,0],D[:,1]),axis=1)
    if np.min(area)<=0:raise ArithmeticError('loss of world rank')
    tensor=area[:,None,None]*np.linalg.inv(D@D.transpose(0,2,1))
    out=dict(lv,X=X,D=D,A=tensor,area=area)
    rows,n,waist,tail=rows_for(out,area,tensor)
    if retain:
        u,p=missing_fields(rows,n,waist,tail,lv['green'],lv['test'])
        adj,legacy=independent_adjoint(rows,n,waist,u,p)
        out.update(green=u,test=p,adjoint=adj,J=legacy)
    else:
        K=stiffness(rows,n);src=np.zeros(n);src[tail]=2*np.pi
        u=lv['green']+solve(K,src-K@lv['green'],waist)
    table=samples(rows,u)
    if not retain:return report(table,target)[0]
    rec,eta,work,err=green_load(rows,n,waist,u,table,target,D,X)
    out.update(radial_work=work,radial_adjoints=eta,frozen_prices=np.asarray(rec['I']))
    rec.update(adjoint_equation=err,legacy_energy=legacy)
    return out,rec
