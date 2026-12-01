"""Closed-sphere motion with affine real and dual quaternion controls at every restored local pose."""
import numpy as np
from r940b_change_every_local_pose_rotation_and_translation_in_one_global_dual_quaternion_sphere import product,conjugate
from r940b_material_local_proper_poses_and_common_hemisphere_spatial_dual_quaternions import hamilton,pure
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import prod,chain,clock


class HomogeneousBank:
    def __init__(self,changing,original,D):
        self.changing=changing;self.bank=changing.bank;self.count=changing.count;self.D=float(D)
        self.old=np.asarray(original).reshape(2,self.count,2,3)
        self.pose_columns=14*self.count
        if self.D<=0:raise ValueError('physical coefficient scaling requires positive diameter')

    def original_quaternions(self,t):
        z=clock(float(t));psi=np.array((z,4*z*(1.-z)))
        b=self.bank
        r,u=np.einsum('k,kmjd->jmd',psi,self.old)
        angle=.5*z*b.angle;real=np.cos(angle)
        v=np.sin(angle)[:,None]*b.direction+real[:,None]*r
        q=np.column_stack((real,v));sq=np.einsum('ij,ij->i',q,q)
        vv=np.cross(v,b.x)
        shift=2*(real[:,None]*vv+np.cross(v,vv))/sq[:,None]
        trans=z*(b.translation_gain*(b.y-b.x)+self.changing.offset)+self.changing.D*u-shift
        d=.5*product(np.column_stack((np.zeros(self.count),trans)),q)
        return q,d,psi

    def packets(self,t,c):
        q,d,psi=self.original_quaternions(t)
        par=np.asarray(c).reshape(2,self.count,7)
        correction=np.einsum('i,imc->mc',psi,par)
        q[:,1:]+=q[:,:1]*correction[:,:3]
        d+=.5*self.D*correction[:,3:]
        return q,d,psi

    def geometry(self,Y,W,t,c,columns=False,with_denominator=False):
        if t==0.:
            if columns:return Y.copy(),np.zeros((*Y.shape,self.pose_columns))
            return (Y.copy(),np.ones(len(Y))) if with_denominator else Y.copy()
        q,d,psi=self.packets(t,c);Q=W@q;V=W@d
        qc=conjugate(Q);sq=prod(Q,Q).sum(axis=2)
        if np.min(sq[:,0])<=0.:raise ArithmeticError('invalid common open hemisphere')
        inv=chain(sq,lambda x:1./x,lambda x:-1./x**2,lambda x:2./x**3)
        yq=pure(Y);left=hamilton(Q,yq)+2*V
        actual=prod(hamilton(left,qc)[:,:,1:],inv[:,:,None])
        if not columns:return (actual,sq[:,0]) if with_denominator else actual
        J=np.empty((*Y.shape,2,self.count,7))
        for j in range(self.count):
            for i,v in enumerate(np.eye(3)):
                dq=W[:,:,j,None]*np.r_[0.,q[j,0]*v]
                ds=2*prod(Q,dq).sum(axis=2)
                dn=hamilton(hamilton(dq,yq),qc)[:,:,1:]+hamilton(left,conjugate(dq))[:,:,1:]
                dy=prod(dn-prod(actual,ds[:,:,None]),inv[:,:,None])
                for k,f in enumerate(psi):J[:,:,:,k,j,i]=f*dy
            for i,v in enumerate(np.eye(4)):
                dd=W[:,:,j,None]*(self.D*v)
                dy=prod(hamilton(dd,qc)[:,:,1:],inv[:,:,None])
                for k,f in enumerate(psi):J[:,:,:,k,j,i+3]=f*dy
        return actual,J.reshape(*Y.shape,self.pose_columns)


def combined(bank,global_model,Y,W,F,t,c,old_cartesian,columns=False,with_denominator=False):
    q=np.asarray(c);cut=bank.pose_columns
    xyz=np.asarray(old_cartesian).reshape(global_model.count,3)+q[cut:].reshape(global_model.count,3)
    p=bank.geometry(Y,W,t,q[:cut],columns,with_denominator)
    if columns:
        b,J=p;v,H=global_model.apply(b,F,t,xyz,True)
        return v,np.concatenate((J,H),axis=-1)
    if with_denominator:
        v,B=p
        return global_model.apply(v,F,t,xyz),B
    return global_model.apply(p,F,t,xyz)
