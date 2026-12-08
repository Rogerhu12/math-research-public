"""Sparse physical six-jet rows on a periodic torus, with three explicit period/area return unknowns."""
import numpy as np
from scipy.sparse import hstack,vstack,csr_matrix
import geometry as E
from return_jets import PeriodAreaReturn,Retract


class SiteRows:
    def __init__(self,sites,W,shape,return_operator,b,scale):
        self.sites=sites;self.W=W;self.shape=shape
        self.basis=E.Basis(sites,*shape,2).b
        _,delta=Retract(W,b,scale).apply(np.zeros(6),return_operator.R)
        self.affine=np.asarray(delta)
        self.n=np.prod(shape)

    @classmethod
    def restore(cls,sites,W,shape,affine):
        result=cls.__new__(cls)
        result.sites=sites;result.W=W;result.shape=shape
        result.basis=E.Basis(sites,*shape,2).b
        result.affine=np.asarray(affine);result.n=np.prod(shape)
        if result.affine.shape!=(3,*W.shape):raise ValueError('three saved return directions are required')
        return result

    def rows(self,ids,weights):
        # weights[measurement,slot,xyz] contracts the physical world six-jet.
        ids=np.asarray(ids,int)
        if len(ids)!=len(weights):raise ValueError('different measurement counts')
        pieces=[]
        for d in range(3):
            block=csr_matrix((len(ids),self.n))
            for slot in range(6):
                q=weights[:,slot,d]
                if np.any(q):block+=self.basis[slot][ids].multiply(q[:,None])
            pieces.append(block)
        affine=np.einsum('rjk,arjk->ra',weights,self.affine[:,ids])
        return hstack([*pieces,affine],format='csr')

    def sum_rows(self,weights):
        # A small number of integrated covectors at every site, for example
        # H00, H01, log area, or one endpoint's physical Fourier coefficients.
        cols=[]
        for d in range(3):
            matrix=sum(self.basis[slot].T@weights[:,:,slot,d].T for slot in range(6))
            cols.append(np.asarray(matrix.T))
        return np.hstack([*cols,np.einsum('hrjk,arjk->ha',weights,self.affine)])

    def metric(self,ids,material_covector):
        # material_covector already includes the registered chart and common
        # tensor whitening, and is expressed in the source's tangent basis.
        ids=np.asarray(ids,int);v=material_covector;T=self.W[ids,1:3]
        tv=np.einsum('ri,rij->rj',v,T)
        w=np.zeros((len(ids),6,3))
        w[:,1:3]=2*v[:,:,None]*tv[:,None,:]
        return self.rows(ids,w)

    def geometry(self,geo):
        # The realized ordering matches GeometryConstraints.values even for
        # the additional Rayleigh directions near a repeated principal value.
        p=geo.ix;v=geo.v;k=geo.curvature
        Tv=np.einsum('pi,pij->pj',v,geo.T[p])
        Hvv=np.einsum('pi,pj,pijd->pd',v,v,geo.H[p])
        c=np.einsum('pij,pjd,pd->pi',geo.iG[p],geo.T[p],Hvv)
        w=np.zeros((len(p),6,3))
        w[:,1:3]=-c[:,:,None]*geo.N[p,None,:]-2*k[:,None,None]*v[:,:,None]*Tv[:,None,:]
        w[:,3:]=np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2][:,:,None]*geo.N[p,None,:]
        w*=geo.r*np.sign(k)[:,None,None]
        blocks=[self.rows(p,w)]
        i,j=geo.i,geo.j
        if len(i):
            chord=self.W[j,0]-self.W[i,0];d2=np.einsum('pd,pd->p',chord,chord)
            c=np.einsum('pij,pjd,pd->pi',geo.iG[i],geo.T[i],chord)
            w=np.zeros((len(i),6,3));w2=np.zeros_like(w)
            position=(2*geo.r*geo.N[i]-2*geo.signed_chord[:,None]*chord)/d2[:,None]
            w[:,0]=-position;w2[:,0]=position
            w[:,1:3]=(-2*geo.r*c/d2[:,None])[:,:,None]*geo.N[i,None,:]
            w*=np.sign(geo.signed_chord)[:,None,None];w2*=np.sign(geo.signed_chord)[:,None,None]
            blocks.append(self.rows(i,w)+self.rows(j,w2))
        if len(geo.far):
            i,j=geo.far.T;w=np.zeros((len(i),6,3))
            w[:,0]=(self.W[j,0]-self.W[i,0])/(geo.cap**2*geo.diameter[:,None])
            blocks.append(self.rows(j,w)-self.rows(i,w))
        return vstack(blocks,format='csr')

    def eval_coeff(self,c):
        c=np.asarray(c);P=c[:3*self.n].reshape(3,self.n).T
        raw=np.stack([b@P for b in self.basis],axis=1)
        return raw+np.einsum('a,apjk->pjk',c[-3:],self.affine)

    def check(self,geometry):
        w=np.cos(np.arange(3*self.n+3)*.19);w/=np.linalg.norm(w)
        d=self.eval_coeff(w);oracle=geometry.column(d)
        g=self.geometry(geometry)@w
        error=float(np.max(abs(oracle-g))/(1+np.max(abs(oracle))))
        if error>2e-9:raise ArithmeticError(('sparse focal, signed chord, or diameter row',error))
        return error


def invariant_tensor_loads(o):
    rho=o.density;iG=o.inverse;T=o.T;D=o.D;n=rho.size
    loads=np.zeros((3,n,6,3))
    for col,(a,b) in enumerate(((0,0),(0,1))):
        a0=D[...,a];b0=D[...,b]
        xa=np.einsum('...ij,...j->...i',iG,a0)
        xb=np.einsum('...ij,...j->...i',iG,b0)
        product=np.sum(a0*xb,axis=-1)
        tensor=.5*rho[...,None,None]*(product[...,None,None]*iG
                   -xa[...,None]*xb[...,None,:]-xb[...,None]*xa[...,None,:])
        loads[col,:,1:3]=(2*tensor@T/n).reshape(n,2,3)
    loads[2,:,1:3]=(rho[...,None,None]*(iG@T)/(n*rho.mean())).reshape(n,2,3)
    return loads
