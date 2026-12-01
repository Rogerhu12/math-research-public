"""Simultaneously move all rotation vectors and translations of a positive real-part dual-quaternion surface."""
import numpy as np
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import prod,chain,clock
from r940b_material_local_proper_poses_and_common_hemisphere_spatial_dual_quaternions import Bank,hamilton,pure


def product(a,b):
    a=np.asarray(a);b=np.asarray(b)
    v=a[...,0,None]*b[...,1:]+b[...,0,None]*a[...,1:]+np.cross(a[...,1:],b[...,1:])
    return np.concatenate(((a[...,0]*b[...,0]-np.sum(a[...,1:]*b[...,1:],axis=-1))[...,None],v),axis=-1)


def conjugate(q):
    p=q.copy();p[...,1:]*=-1.;return p


class ChangingBank:
    def __init__(self,bank,D,initial_translations=None):
        self.bank=bank;self.D=float(D);self.count=len(bank.axes)
        self.offset=np.zeros_like(bank.x) if initial_translations is None else np.asarray(initial_translations,float).reshape(self.count,3)
        if self.D<=0:raise ValueError('positive reference diameter required')

    def at(self,Y,W,t,parameters,derivative=False):
        z=clock(float(t));m=self.count;q=np.asarray(parameters,float).reshape(2,m,2,3)
        if not z:
            return (Y.copy(),np.zeros((*Y.shape,12*m))) if derivative else Y.copy()
        # The first profile changes the endpoint; the second has zero at both endpoints.
        psi=np.array([z,4*z*(1.-z)]);r,u=np.einsum('k,kmjd->jmd',psi,q)
        b=self.bank;angle=.5*z*b.angle;cos=np.cos(angle);v=np.sin(angle)[:,None]*b.direction+cos[:,None]*r
        a=np.column_stack((cos,v));den=np.sum(a*a,axis=1);vx=np.cross(v,b.x)
        displacement=2*(cos[:,None]*vx+np.cross(v,vx))/den[:,None]
        trans=-displacement+z*(b.translation_gain*(b.y-b.x)+self.offset)+self.D*u
        tquat=np.column_stack((np.zeros(m),trans))
        dual=.5*product(tquat,a)
        Q=W@a;Qc=conjugate(Q);Qnorm=prod(Q,Q).sum(axis=2)
        if np.any(Qnorm[:,0]<=0.):raise ArithmeticError('empty blended quaternion norm')
        inv=chain(Qnorm,lambda x:1/x,lambda x:-1/x**2,lambda x:2/x**3)
        DQ=W@dual;Yq=pure(Y);left=hamilton(Q,Yq)+2*DQ
        observed=prod(hamilton(left,Qc)[:,:,1:],inv[:,:,None])
        if not derivative:return observed
        J=np.empty((*Y.shape,2,m,2,3))
        for j in range(m):
            for k,e in enumerate(np.eye(3)):
                da=np.r_[0.,cos[j]*e];dvec=da[1:];dvx=np.cross(dvec,b.x[j])
                ddisp=(2*(cos[j]*dvx+np.cross(dvec,vx[j])+np.cross(v[j],dvx))
                            -2*(v[j]@dvec)*displacement[j])/den[j]
                dd=.5*(product(np.r_[0.,-ddisp],a[j])+product(tquat[j],da))
                dQ=W[:,:,j,None]*da;dD=W[:,:,j,None]*dd
                dleft=hamilton(dQ,Yq)+2*dD
                num=hamilton(dleft,Qc)[:,:,1:]+hamilton(left,conjugate(dQ))[:,:,1:]
                normgrad=2*prod(Q,dQ).sum(axis=2)
                dw=prod(num-prod(observed,normgrad[:,:,None]),inv[:,:,None])
                shift=product(np.r_[0.,self.D*e],a[j])
                dt=prod(hamilton(W[:,:,j,None]*shift,Qc)[:,:,1:],inv[:,:,None])
                for l,s in enumerate(psi):
                    J[:,:,:,l,j,0,k]=s*dw
                    J[:,:,:,l,j,1,k]=s*dt
        return observed,J.reshape(*Y.shape,12*m)


def apply(bank,global_model,Y,W,spatial,t,q,derivative=False):
    cut=12*bank.count;v=np.asarray(q,float)
    body=bank.at(Y,W,t,v[:cut],derivative)
    if derivative:
        z,J=body
        ans,F=global_model.apply(z,spatial,t,v[cut:].reshape(global_model.count,3),True)
        return ans,np.concatenate((J,F),axis=-1)
    return global_model.apply(body,spatial,t,v[cut:].reshape(global_model.count,3))
