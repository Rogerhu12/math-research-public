"""Polar-regular finite Fourier unit tangents and their true space and load derivatives on a whole quartic."""
from collections import OrderedDict
import numpy as np
from numpy.polynomial.legendre import Legendre
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import rotations


def prod(a,b):
    return np.stack((a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]))


def compose(a,v,d,dd):
    return np.stack((v,d*a[1],dd*a[1]**2+d*a[2]))


def polyval(f,z):
    return compose(z,f(z[0]),f.deriv()(z[0]),f.deriv(2)(z[0]))


def pointwise_power(x,n):
    a=x*0;a[0]=1
    for _ in range(n):a=prod(a,x)
    return a


class Spins:
    def __init__(self,reference,model,stages,degree):
        self.labels=reference.labels;self.weights=reference.weights;self.L=reference.L;self.X=reference.X
        self.ell=ell=model['aspect'];self.m=m=model['m'];self.stages=stages;self.degree=degree
        self.qdim=1+len(stages)*(degree+1)+degree+1
        # The established physical-row evaluator accepts independent XYZ coefficients. A diagonal
        # contraction below recovers one common control's derivatives in all three world coordinates.
        self.dim=1+9*(self.qdim-1);self.linear=False;self.last=None;self.remember=OrderedDict()
        n=self.labels;self.inside=ix=np.flatnonzero(abs(n[:,2])<1);self.poles=px=np.flatnonzero(abs(n[:,2])==1)
        z0,rev=np.unique(n[ix,2],return_inverse=True);self.rev=rev;s0=np.sqrt((1-z0)*(1+z0))
        z=np.stack((z0,-s0,-z0));s=np.stack((s0,z0,-s0));S=prod(s,s);one=z*0;one[0]=1
        U=one-(1-model['b'])*S;rr=np.sqrt(U[0]);R=compose(U,rr,.5/rr,-.25/rr**3)
        ri=compose(R,1/rr,-1/rr**2,2/rr**3);A=Legendre(model['A']);av=polyval(A,z);ap=polyval(A.deriv(),z)
        cc=(m*(m+1)*prod(prod(z,R),av)-prod(S,prod(R,ap)+(m*m-1)*(1-model['b'])*prod(prod(z,ri),av)))/m**2
        self.r=ell*prod(s,R);self.base=z
        self.polez=n[px,2];self.polebeta=-(m+1)*self.polez*A(self.polez)
        L=[Legendre.basis(j) for j in range(degree+2)];tabs=[polyval(f,z) for f in L]
        self.mean=np.stack(tabs[1:degree+2]);self.meanpole=np.array([f(self.polez) for f in L[1:degree+2]])
        self.dmeanpole=np.array([f.deriv()(self.polez) for f in L[1:degree+2]])
        self.polecontrols=np.array([f(self.polez) for f in L[:degree+1]])
        self.blocks=[];self.axes=[]
        self.K=1+2*sum(k*m for k,axis in stages);self.N=2*self.K+1
        angles=2*np.pi*np.arange(self.N)/self.N
        for j,(order,axis) in enumerate(stages):
            k=order*m;e=k if axis=='z' else k-1;sp=pointwise_power(s,e)
            fixed=z*0
            if j==0:fixed=(m-1/m)/ell*prod(sp,prod(av,ri))
            if j==1:fixed=-m*prod(sp,prod(cc,ri))
            self.blocks.append((fixed,np.stack([prod(sp,f) for f in tabs[:degree+1]])))
            ax=np.zeros((self.N,3));ax[:,1]=np.cos(k*angles);ax[:,2 if axis=='z' else 0]=np.sin(k*angles)
            self.axes.append(ax)
        self.cosphi=np.cos(angles);self.sinphi=np.sin(angles)
        theta=np.arctan2(n[ix,1],n[ix,0]);delta=theta[:,None]-angles[None,:]
        self.integral=np.zeros_like(delta);self.evaluate=np.zeros_like(delta);self.dangle=np.zeros_like(delta)
        for k in range(1,self.K+1):
            self.integral+=2*np.sin(k*delta)/(self.N*k)
            self.evaluate+=2*np.cos(k*delta)/self.N
            self.dangle-=2*k*np.sin(k*delta)/self.N
        # All three world tangent components have zero constant coefficient.
        self.sin=s0[rev];self.cos=z0[rev]
        u=np.eye(3)[np.argmin(abs(n),axis=1)];u-=n*(n*u).sum(axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
        e=np.stack((u[ix],np.cross(n,u)[ix]),axis=1)
        et=np.column_stack((self.cos*np.cos(theta),self.cos*np.sin(theta),-self.sin))
        ep=np.column_stack((-np.sin(theta),np.cos(theta),np.zeros(len(theta))))
        self.frame=e@np.stack((et,ep),axis=-1)

    def shape(self,q):
        dtype=np.result_type(q,float);nr=len(self.base[0]);T=np.zeros((3,nr,self.N,3),dtype=dtype);T[0,:,:,1]=1
        cap=np.zeros(len(self.poles),dtype=dtype);start=1;d=self.degree+1
        for j,((fixed,table),axis) in enumerate(zip(self.blocks,self.axes)):
            control=q[start:start+d];a=q[0]*fixed+np.tensordot(control,table,axes=(0,0));start+=d
            co=np.cos(a[0]);si=np.sin(a[0]);one_minus=2*np.sin(a[0]/2)**2
            s=compose(a,si,co,-si)[:,:,None,None];w=compose(a,one_minus,si,co)[:,:,None,None]
            cross=np.cross(axis,T)
            T=T+prod(s,cross)+prod(w,np.cross(axis,cross))
            if self.m==2 and self.stages[j][0]==1 and self.stages[j][1]=='r':
                cap+=control@self.polecontrols
                if j==1:cap+=q[0]*self.polebeta
        tr=T[:,:,:,0].copy();tp=T[:,:,:,1].copy()
        T[:,:,:,0]=tr*self.cosphi-tp*self.sinphi;T[:,:,:,1]=tr*self.sinphi+tp*self.cosphi
        f=prod(self.r[:,:,None,None],T)
        zc=self.base+np.tensordot(q[start:],self.mean,axes=(0,0))
        ix=self.inside;rev=self.rev;n=len(self.labels)
        out=np.zeros((n,6,3),dtype=dtype)
        def apply(M,row):return np.einsum('ij,ijc->ic',M,f[row,rev])
        p=apply(self.integral,0);p[:,2]+=zc[0,rev]
        y=apply(self.integral,1);y[:,2]+=zc[1,rev]
        yy=apply(self.integral,2);yy[:,2]+=zc[2,rev]
        v=apply(self.evaluate,0);yv=apply(self.evaluate,1);vv=apply(self.dangle,0)
        s=self.sin[:,None];c=self.cos[:,None]
        real=np.stack((y,v/s),axis=1);cross=yv/s-c*v/s**2
        H=np.stack((yy,cross,cross,vv/s**2+c*y/s),axis=1).reshape(-1,2,2,3)
        out[ix,0]=p;out[ix,1:3]=self.frame@real
        E=np.einsum('nai,nbj,nijd->nabd',self.frame,self.frame,H)
        out[ix,3]=E[:,0,0];out[ix,4]=E[:,0,1];out[ix,5]=E[:,1,1]
        px=self.poles;out[px]=self.X[px]
        out[px,0,2]=self.polez+q[start:]@self.meanpole
        hess=-self.polez*(1+q[start:]@self.dmeanpole)
        out[px,3,2]=hess-self.ell*cap;out[px,5,2]=hess+self.ell*cap
        return out

    def six(self,q):
        q=np.ascontiguousarray(q,dtype=float);key=q.tobytes()
        if key not in self.remember:
            self.remember[key]=self.shape(q)
            if len(self.remember)>14:self.remember.popitem(last=False)
        if self.linear and self.last!=key:
            eps=1e-20;jets=[]
            for i in range(self.qdim):
                b=q.astype(complex);b[i]+=1j*eps;jets.append(self.shape(b).imag/eps)
            J=np.stack(jets,axis=-1)
            self.V=J[:,:,:,0]
            self.P=J[:,:,:,1:].swapaxes(2,3).reshape(len(self.labels),6,-1)
            self.last=key
        return self.remember[key]

    def compress(self,J):
        shape=J.shape[:-1]+(self.qdim-1,3,3)
        return np.concatenate((J[...,:1],np.trace(J[...,1:].reshape(shape),axis1=-2,axis2=-1)),axis=-1)

    def pure_G(self,q):
        v=self.six(q);n=self.labels;ix=self.inside
        qphi=self.frame[:,:,1]*self.sin[:,None]
        d=np.einsum('ni,nid->nd',qphi,v[ix,1:3]);r=self.r[0,self.rev]
        return float(np.max(abs(np.einsum('ni,ni->n',d,d)/r**2-1)))

    def source_fit(self,q,target,linear=False):
        self.linear=linear
        try:
            body=self.six(q);tw=self.L@(body[:,1:3]-target[:,1:3])
            wt=np.sqrt(np.maximum(self.weights,0.)/(4*np.pi))
            delta=np.concatenate((.35*(body[:,:1]-target[:,:1]),tw),axis=1)*wt[:,None,None]
            if not linear:return float(np.linalg.norm(delta))
            j=np.concatenate((self.V[:,:,:,None],self.P.reshape(len(body),6,self.qdim-1,3).swapaxes(2,3)),axis=-1)
            tang=np.einsum('nij,njdk->nidk',self.L,j[:,1:3])
            jac=np.concatenate((.35*j[:,:1],tang),axis=1)*wt[:,None,None,None]
            return delta.ravel(),jac.reshape(-1,self.qdim)
        finally:self.linear=False
