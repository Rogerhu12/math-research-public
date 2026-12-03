"""Linear response of a stored complete Green solution at a fixed material metric.

The radius controls vanish to order two at the two donor circles. The entire
previous regular Green vector is supplied by the caller, including its common
polar degree of freedom. Assembly checks its residual without solving for it.
"""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

import r938_measure_the_global_Green_uniformization_of_four_frozen_plateau_radius_metrics as green


def variation(mat,r,u,ids,it,iu):
    """One partial derivative of every requested scalar radius-control column."""
    out=np.zeros((len(r),len(u),len(ids)))
    time=mat.total*(1-r)
    active=(time>mat.tl)&(time<mat.tr)
    if not np.any(active):
        return out
    x=(time[active]-mat.tl)/mat.L
    km=mat.cfg['cosine_modes']; kr=mat.cfg['radial_modes']
    radial=green.base.interior(x,kr,it)[:,ids//km]/mat.L**it
    k=2*(ids%km)
    waves=np.real(np.exp(1j*u[:,None]*k[None,:])*(1j*k[None,:])**iu)
    out[active]=radial[:,None,:]*waves[None,:,:]
    return out


def tensor_variation(mat,r,u,f,ids):
    """Return d(A,B,C), d log(vol) for the polar Green energy and h measure."""
    R=np.sqrt(2*f['w']);pt,pu=f['wt']/R,f['wu']/R
    p=f['p'];T=mat.total
    (A,B,C),vol,_=green.metric(f,T)
    dR=variation(mat,r,u,ids,0,0)/R[...,None]
    dt=(variation(mat,r,u,ids,1,0)-pt[...,None]*dR)/R[...,None]
    du=(variation(mat,r,u,ids,0,1)-pu[...,None]*dR)/R[...,None]
    det=vol*R**2
    dlogdet=-(pt[...,None]*dt+(pu/p**2)[...,None]*du)/(1-pt**2-(pu/p)**2)[...,None]
    da=(-2*pu/det)[...,None]*du-A[...,None]*dlogdet
    db=(-T/det)[...,None]*(pu[...,None]*dt+pt[...,None]*du)-B[...,None]*dlogdet
    dc=(-2*T**2*pt/det)[...,None]*dt-C[...,None]*dlogdet
    return da,db,dc,dlogdet-2*dR/R[...,None]


class FixedGreen:
    def __init__(self,mat,r,reg):
        self.mat=mat;self.r=np.asarray(r);self.reg=np.asarray(reg)
        nt=len(r)-1;nu=reg.shape[1];du=2*np.pi/nu
        if reg.shape!=(nt+1,nu) or np.ptp(reg[0]) or np.any(reg[-1]):
            raise ValueError('saved common polar node or zero waist invalid')
        ds=np.diff(r);ix,j=np.meshgrid(np.arange(nt),np.arange(nu),indexing='ij')
        ids=np.stack((green.node_ids(ix,j,nu),green.node_ids(ix,j+1,nu),
                      green.node_ids(ix+1,j,nu),green.node_ids(ix+1,j+1,nu)),axis=-1)
        self.id=ids;self.nall=1+nt*nu;self.last=1+(nt-1)*nu
        local=np.zeros((nt,nu,4,4));force=np.zeros((nt,nu,4))
        g00=reg[:-1];g01=np.roll(g00,-1,axis=1)
        g10=reg[1:];g11=np.roll(g10,-1,axis=1)
        self.quad=[]
        xi,w=np.polynomial.legendre.leggauss(2);xi=(xi+1)/2;w=w/2
        for z,wz in zip(xi,w,strict=True):
            rv=r[:-1]+z*ds
            for eta,we in zip(xi,w,strict=True):
                u=(np.arange(nu)+eta)*du
                f=mat.material(rv,u);(A,B,C),_,_=green.metric(f,mat.total)
                vr=np.array([eta-1,-eta,1-eta,eta])[None,None,:]/ds[:,None,None]
                vu=np.array([z-1,1-z,-z,z])[None,None,:]/du
                measure=wz*we*ds[:,None,None]*du
                local+=measure[...,None]*(A[...,None,None]*vr[...,None]*vr[...,None,:]
                    +B[...,None,None]*(vr[...,None]*vu[...,None,:]+vu[...,None]*vr[...,None,:])
                    +C[...,None,None]*vu[...,None]*vu[...,None,:])
                force-=measure*((A/rv[:,None]-1)[...,None]*vr+(B/rv[:,None])[...,None]*vu)
                hr=1/rv[:,None]+((1-eta)*(g10-g00)+eta*(g11-g01))/ds[:,None]
                hu=((1-z)*(g01-g00)+z*(g11-g10))/du
                self.quad.append((rv,u,f,vr,vu,measure,hr,hu))
        ii=np.broadcast_to(ids[...,None],local.shape);jj=np.broadcast_to(ids[...,None,:],local.shape)
        m=coo_matrix((local.ravel(),(ii.ravel(),jj.ravel())),shape=(self.nall,self.nall)).tocsc()
        m=m[:self.last,:self.last]
        rhs=np.zeros(self.nall);np.add.at(rhs,ids.ravel(),force.ravel())
        keep=np.r_[reg[0,0],reg[1:-1].ravel()]
        residual=m@keep-rhs[:self.last]
        self.saved_residual=np.linalg.norm(residual)/max(np.linalg.norm(rhs[:self.last]),1e-30)
        if self.saved_residual>1e-8 or not np.isfinite(self.saved_residual):
            raise ValueError('the stored field does not solve this assembled material problem')
        self.factor=splu(m)

    def fields(self,columns):
        cols=np.asarray(columns,dtype=int)
        if len(cols)==0 or len(np.unique(cols))!=len(cols):
            raise ValueError('a nonempty list of distinct controls is required')
        if min(cols)<0 or max(cols)>=self.mat.cfg['cosine_modes']*self.mat.cfg['radial_modes']:
            raise ValueError('only fixed-metric scalar controls enter this derivative')
        rhs=np.zeros((self.nall,len(cols)))
        for rv,u,f,vr,vu,measure,hr,hu in self.quad:
            da,db,dc,_=tensor_variation(self.mat,rv,u,f,cols)
            jr=da*hr[...,None]+db*hu[...,None]
            ju=db*hr[...,None]+dc*hu[...,None]
            # No term from the flat log(r) reference, whose metric is fixed.
            for j in range(4):
                work=-measure*(jr*vr[...,j,None]+ju*vu[...,j,None])
                np.add.at(rhs,self.id[...,j].ravel(),work.reshape(-1,len(cols)))
        d=self.factor.solve(rhs[:self.last])
        nr=len(self.r);nu=self.reg.shape[1]
        out=np.zeros((nr,nu,len(cols)));out[0]=d[:1];out[1:-1]=d[1:].reshape(nr-2,nu,len(cols))
        return out

    def factor_response(self,r,u,cols):
        """The off-grid q and its differential in registered polar coordinates."""
        mat=self.mat
        f=mat.material(r,u);Hfun=green.trig_spline(self.r,self.reg,0.,(2,1.))
        Gj=Hfun(r,u)
        fac,_,_,hr,H,_=green.ang_metric(f,mat.total,r,Gj);hu=Gj[2]
        if np.any(fac<=0) or not np.all(np.isfinite(fac)):
            raise ValueError('nonpositive off-grid squared Green gradient')
        (A,B,C),_,_=green.metric(f,mat.total)
        vr=A*hr+B*hu;vu=B*hr+C*hu
        energy=hr*vr+hu*vu
        field=self.fields(cols)
        da,db,dc,dlogvol=tensor_variation(mat,r,u,f,np.asarray(cols))
        deriv=(da*hr[...,None]**2+2*db*(hr*hu)[...,None]+dc*hu[...,None]**2)/(2*energy[...,None])-dlogvol/2
        for i in range(len(cols)):
            h=green.trig_spline(self.r,field[:,:,i],0.,(2,0.))(r,u)
            deriv[:,:,i]+=-np.tanh(H)*h[0]+(vr*h[1]+vu*h[2])/energy
        return .5*np.log(fac),deriv,field
