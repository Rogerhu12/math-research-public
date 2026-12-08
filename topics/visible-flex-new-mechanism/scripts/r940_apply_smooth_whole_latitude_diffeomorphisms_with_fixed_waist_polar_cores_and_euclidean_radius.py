"""Latitude changes of complete Euclidean spheres, applied to the physical carrier before its other admitted maps."""
import numpy as np
from angular_section_actions import SectionAngles
from mirrored_contact_homotheties import DilationAndHeight


class LatitudeChanges:
    def __init__(self,sites):
        self.base=SectionAngles(sites)
        self.rings=self.base.base
        self.n=self.base.n+len(self.rings.profiles)
        self.slopes=self.rings.slopes;self.sites=sites
    packed=DilationAndHeight.packed
    level=DilationAndHeight.level

    def gradient(self,X,loads):
        old=self.base.gradient(X,loads)
        new=np.zeros((len(old),self.n-self.base.n))
        for start in range(0,len(X),12000):
            x=X[start:start+12000];L=loads[start:start+12000];y=x[:,1];s=np.sum(x*x,axis=1)
            inv=np.divide(1.,s,out=np.zeros_like(s),where=s>1e-20)
            w=y*y*inv;dw=-2*(w*inv)[:,None]*x;dw[:,1]+=2*y*inv
            v=-w[:,None]*x;v[:,1]+=y
            t=L[:,:,1,1]-w[:,None]*np.trace(L,axis1=2,axis2=3)-np.einsum('ni,npij,nj->np',dw,L,x)
            for j,(f,r,fy,*_) in enumerate(self.rings.basis(x)):
                df=np.column_stack((2*x[:,0]*r,fy,2*x[:,2]*r))
                new[:,j]+=f@t+np.einsum('ni,npij,nj->p',df,L,v)
        return np.column_stack((old,new))

    def field(self,X,D,c,S=None):
        extra=c[self.base.n:]
        if not np.any(extra):return self.base.field(X,D,c[:self.base.n],S)
        y=X[:,1];s=np.sum(X*X,axis=1);inv=np.divide(1.,s,out=np.zeros_like(s),where=s>1e-20)
        w=y*y*inv;ds=2*np.einsum('ni,nji->nj',X,D);dy=D[:,:,1]
        dw=(2*y[:,None]*dy-w[:,None]*ds)*inv[:,None]
        hor=X[:,[0,2]];dh=D[:,:,[0,2]];dq=2*np.einsum('ni,nji->nj',hor,dh)
        v=sum(k*np.array(b) for k,b in zip(extra,self.rings.basis(X)) if k)
        f,fq,fy,fqq,fqy,fyy=v
        di=fq[:,None]*dq+fy[:,None]*dy
        E=np.exp(2*f);mi=(E-1)[:,None]*dw+(2*w*E)[:,None]*di;m=1+w*(E-1)
        ell=-.5*np.log(m);li=-.5*mi/m[:,None]
        scale=np.exp(np.column_stack((ell,ell+f,ell)))
        li3=np.repeat(li[:,:,None],3,axis=2);li3[:,:,1]+=di
        xx=X*scale;ee=scale[:,None,:]*(D+li3*X[:,None,:])
        ss=None if S is None else S.copy()
        if S is not None:
            for i,j,k in ((0,0,0),(0,1,1),(1,1,2)):
                sx=S[:,k];yy=sx[:,1]
                dds=2*np.sum(X*sx+D[:,i]*D[:,j],axis=1)
                ddw=(2*y*yy+2*dy[:,i]*dy[:,j]-w*dds-dw[:,i]*ds[:,j]-dw[:,j]*ds[:,i])*inv
                ddq=2*np.sum(hor*sx[:,[0,2]]+dh[:,i]*dh[:,j],axis=1)
                ddf=fq*ddq+fy*yy+fqq*dq[:,i]*dq[:,j]+fyy*dy[:,i]*dy[:,j]+fqy*(dq[:,i]*dy[:,j]+dq[:,j]*dy[:,i])
                ddm=(E-1)*ddw+2*E*(dw[:,i]*di[:,j]+dw[:,j]*di[:,i]+w*(ddf+2*di[:,i]*di[:,j]))
                ddl=-.5*(ddm/m-mi[:,i]*mi[:,j]/m**2)
                ddl3=np.column_stack((ddl,ddl+ddf,ddl))
                ss[:,k]=scale*(sx+li3[:,i]*D[:,j]+li3[:,j]*D[:,i]+(ddl3+li3[:,i]*li3[:,j])*X)
        return self.base.field(xx,ee,c[:self.base.n],ss)

    def minimum_invertibility(self,c):
        # At fixed Euclidean radius the tangent of latitude changes by exp(f).
        # Its signed derivative stays positive when 1+sin(theta)cos(theta) f_theta>0.
        bounds=np.array([1.875*hi/(hi-lo)+3.75*r*r/(r*r-.065**2) for r,lo,hi in self.rings.profiles])
        return np.r_[self.base.minimum_invertibility(c[:self.base.n]),1.-bounds@abs(c[self.base.n:])]
