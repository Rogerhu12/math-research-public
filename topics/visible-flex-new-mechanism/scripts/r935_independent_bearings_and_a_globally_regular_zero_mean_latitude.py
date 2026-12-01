"""Bearing phases of each finite unit-tangent rotation and a globally regular closing rotation."""
import numpy as np
from numpy.polynomial.legendre import Legendre
from r935_the_two_polar_regular_unit_tangent_generators_on_a_closed_quartic import prod,compose,polyval
from r935_free_proper_pose_and_translation_of_each_actual_unit_tangent_latitude import Carrier,Posed
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary,labels
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import rotations
from r935_recover_the_returned_body_and_continue_the_whole_quartic_spin_coefficients import polar_target


def const(a,v):
    b=np.zeros_like(a);b[0]=v;return b


def cross(a,b):
    return np.stack((np.cross(a[0],b[0]),np.cross(a[1],b[0])+np.cross(a[0],b[1]),
        np.cross(a[2],b[0])+2*np.cross(a[1],b[1])+np.cross(a[0],b[2])))


def reciprocal(a):
    t=a[0];return compose(a,1/t,-1/t**2,2/t**3)


def sincos(a):
    co=np.cos(a[0]);si=np.sin(a[0])
    return compose(a,co,-si,-co),compose(a,si,co,-si)


def cutoff(x):
    t=(64*x-const(x,1))/3;y=t[0]
    u=np.where(y.real<=0,0,np.where(y.real>=1,1,y))
    return compose(t,u**4*(35-84*u+70*u**2-20*u**3),140*u**3*(1-u)**3,420*u**2*(1-u)**2*(1-2*u))


class PhaseBody(Posed):
    def __init__(self,ref,model,stages,degree,radial,ph):
        super().__init__(ref,model,stages,degree,radial);self.old_count=self.qdim;self.ph=ph
        self.qdim+=len(stages)*(ph+1);self.dim=1+9*(self.qdim-1)
        self.phi_basis=np.stack([polyval(Legendre.basis(i),self.base) for i in range(ph+1)])
        self.phi_pole=np.stack([Legendre.basis(i)(self.polez) for i in range(ph+1)])

    def pose(self,out,control):
        a=np.einsum('ij,jnk->ink',control.reshape(6,self.radial),self.pose_basis)
        X=out.transpose(2,0,1).copy()
        for axis in range(3):
            v=a[axis];t=v[:,0];c=unary(v,np.cos(t),-np.sin(t),-np.cos(t));s=unary(v,np.sin(t),np.cos(t),-np.sin(t))
            j=(axis+1)%3;k=(axis+2)%3;x=X[j].copy();y=X[k].copy()
            X[j]=jd(c,x)-jd(s,y);X[k]=jd(s,x)+jd(c,y)
        return (X+a[3:]).transpose(1,2,0)

    def shape(self,q):
        dtype=np.result_type(q,float);nr=len(self.base[0]);T0=np.zeros((3,nr,self.N,3),dtype=dtype);T0[0,:,:,1]=1
        init=T0.copy();start=1;d=self.degree+1;ph=q[self.old_count:].reshape(len(self.stages),self.ph+1)
        ccap=np.zeros(len(self.poles),dtype=dtype);scap=ccap.copy();layers=[];charge=np.zeros_like(self.base,dtype=dtype)
        for j,((fixed,table),oldaxis) in enumerate(zip(self.blocks,self.axes)):
            co=q[start:start+d];a=q[0]*fixed+np.tensordot(co,table,axes=(0,0));start+=d
            c,s=sincos(a);om=const(a,1)-c
            # The exact real Rodrigues width squared, 4 sin^2(a/2).
            w2=2*om;v=np.tensordot(ph[j],self.phi_basis,axes=(0,0));charge+=prod(w2,prod(v,v))
            S=s[:,:,None,None];W=om[:,:,None,None];K=np.cross(oldaxis,T0)
            T0=T0+prod(S,K)+prod(W,np.cross(oldaxis,K))
            layers.append((S,W,v,oldaxis))
            if self.m==2 and self.stages[j]==(1,'r'):
                cap=co@self.polecontrols
                if j==1:cap+=q[0]*self.polebeta
                dp=(ph[j]@self.phi_pole)/(1+2**-16)
                ccap+=cap*np.cos(dp);scap+=cap*np.sin(dp)
        a0=T0[:,:,:,1].mean(axis=2);x=prod(a0,a0)
        fac=prod(prod(cutoff(x),x),reciprocal(x+len(layers)*charge+const(x,2**-16)))
        T=init
        for (S,W,v,base),(_,axis) in zip(layers,self.stages):
            u=2 if axis=='z' else 0;c,s=sincos(prod(fac,v))
            co=base[:,1];si=base[:,u]
            an=np.zeros_like(T);an[:,:,:,1]=c[:,:,None]*co-s[:,:,None]*si;an[:,:,:,u]=s[:,:,None]*co+c[:,:,None]*si
            K=cross(an,T);T=T+prod(S,K)+prod(W,cross(an,K))
        a=T[:,:,:,1].mean(axis=2);b=T[:,:,:,2].mean(axis=2)
        t=const(x,1)-64*x;v=t[0];w=np.where(v.real>0,v,0)
        u=prod(a0,a)+compose(t,w**4,4*w**3,12*w**2)/64
        v=prod(a0,b);h2=prod(u,u)+prod(v,v);h=h2[0]
        inverse=compose(h2,h**(-.5),-.5*h**(-1.5),.75*h**(-2.5))
        c=prod(u,inverse)[:,:,None];s=prod(v,inverse)[:,:,None]
        radial_phi=T[:,:,:,1].copy();vertical=T[:,:,:,2].copy()
        T[:,:,:,1]=prod(c,radial_phi)+prod(s,vertical);T[:,:,:,2]=prod(c,vertical)-prod(s,radial_phi)
        tr=T[:,:,:,0].copy();tp=T[:,:,:,1].copy()
        T[:,:,:,0]=tr*self.cosphi-tp*self.sinphi;T[:,:,:,1]=tr*self.sinphi+tp*self.cosphi
        f=prod(self.r[:,:,None,None],T)
        zc=self.base+np.tensordot(q[start:start+d],self.mean,axes=(0,0))
        ix=self.inside;rev=self.rev;n=len(self.labels)
        out=np.zeros((n,6,3),dtype=dtype)
        def apply(M,row):return np.einsum('ij,ijc->ic',M,f[row,rev])
        p=apply(self.integral,0);p[:,2]+=zc[0,rev]
        y=apply(self.integral,1);y[:,2]+=zc[1,rev]
        yy=apply(self.integral,2);yy[:,2]+=zc[2,rev]
        v=apply(self.evaluate,0);yv=apply(self.evaluate,1);vv=apply(self.dangle,0)
        s=self.sin[:,None];c=self.cos[:,None]
        real=np.stack((y,v/s),axis=1);mixed=yv/s-c*v/s**2
        H=np.stack((yy,mixed,mixed,vv/s**2+c*y/s),axis=1).reshape(-1,2,2,3)
        out[ix,0]=p;out[ix,1:3]=self.frame@real
        E=np.einsum('nai,nbj,nijd->nabd',self.frame,self.frame,H)
        out[ix,3]=E[:,0,0];out[ix,4]=E[:,0,1];out[ix,5]=E[:,1,1]
        px=self.poles;out[px]=self.X[px]
        out[px,0,2]=self.polez+q[start:start+d]@self.meanpole
        hess=-self.polez*(1+q[start:start+d]@self.dmeanpole)
        out[px,3,2]=hess-self.ell*ccap;out[px,5,2]=hess+self.ell*ccap
        out[px,4,2]=self.polez*self.ell*scap
        return self.pose(out,q[self.spin_count:self.old_count])


def charts(model,grid,stages,degree,radial,ph,mid,turn):
    n,w=labels(*grid);Q=rotations(float(turn))
    def one(n):
        c=PhaseBody(Carrier(n,w,model),model,stages,degree,radial,ph)
        if np.any(mid):polar_target(c,mid)
        return c
    return one(n),one(n@Q),Q
