"""Finite convex metric, principal-curvature and ordered normal-ball constraints for three physical world stretches."""
import numpy as np
from scipy.optimize import linprog
from full_normal_chord_prices import chords


def outer(T):
    return T[:,:,None,:]*T[:,None,:,:]


class MatrixConstraint:
    def __init__(self,base,linear,tensor):
        self.base=base;self.linear=linear;self.tensor=tensor

    def cuts(self,z):
        M=self.base+np.einsum('nijk,k->nij',self.linear,z[:-1],optimize=False)
        w,V=np.linalg.eigh(M);res=w[:,1]-(z[-1] if self.tensor else 0.)
        ix=np.argsort(res)[-min(6,len(res)):]
        v=V[ix,:,1]
        a=np.einsum('ni,nijk,nj->nk',v,self.linear[ix],v)
        a=np.column_stack((a,np.full(len(a),-1. if self.tensor else 0.)))
        return a,a@z-res[ix],float(res[ix].max())


class Fit:
    def __init__(self,atlas,raw,H,r,trust):
        self.atlas=atlas;self.r=r;self.trust=trust;d=atlas.total;self.d=d
        X,T,n,N=raw;m=len(X);I=np.broadcast_to(np.eye(2),(m,2,2)).copy()
        theta=4*trust+.65*(4*trust)**2
        if theta>=.09:raise ArithmeticError('unbounded coordinate stretch')
        design=[np.zeros((m,3,d)) for _ in range(4)]
        for i,axis in enumerate(atlas.axes):
            a=0 if not i else atlas.sizes[i-1];b=atlas.sizes[i]
            for K,temp in zip(design,axis.linearization(X[:,i],trust)):K[:,i,a:b]=temp
        L,B,C,DB=design
        def expand(Q,W):return np.einsum('nijd,ndk->nijk',Q,W,optimize=False)
        hT=np.linalg.solve(np.linalg.cholesky(H),T);Q=outer(hT)
        self.constraints=[]
        self.constraints.append(MatrixConstraint(hT@hT.swapaxes(1,2)-I,np.concatenate((expand(Q,L),expand(Q,C)),axis=-1),True))
        self.constraints.append(MatrixConstraint(I-hT@hT.swapaxes(1,2),np.concatenate((-expand(Q,L),np.zeros((m,2,2,d))),axis=-1),True))
        # Normalize the two true focal matrices by the original material Gram.
        U=np.linalg.cholesky(T@T.swapaxes(1,2))
        Uf=np.linalg.solve(U,T);Q=outer(Uf);W=np.linalg.solve(U,N)
        b=-(Uf@W.swapaxes(1,2)+W@Uf.swapaxes(1,2))/2
        tau=np.einsum('ni,nik->nk',n*n,L)
        tauerr=np.einsum('ni,nik->nk',n*n,(1+theta)*C+theta*abs(L))
        G=expand(Q,L)-.5*I[:,:,:,None]*tau[:,None,None,:]
        qerr=.5*I[:,:,:,None]*tauerr[:,None,None,:]
        bb=.5*expand(Q,n[:,:,None]*B)
        berr=.5*expand(Q,abs(n[:,:,None])*(DB+theta*abs(B))/(1-theta))
        for sign in (-1.,1.):
            self.constraints.append(MatrixConstraint(-I-sign*r*b,np.concatenate((-G-sign*r*bb,qerr+r*berr),axis=-1),False))
        # The array ordered feet are genuine at this slice; both directions of each pair are constrained.
        _,pairs=chords(X,n,r)
        rows=[];rhs=[]
        for i,j in np.vstack((pairs,pairs[:,::-1])):
            diff=X[j]-X[i];di2=diff**2;l2=di2.sum()
            gar=np.zeros(d);ger=np.zeros(d);bar=np.zeros(d);ber=np.zeros(d)
            for k,axis in enumerate(atlas.axes):
                left=0 if not k else atlas.sizes[k-1];sl=slice(left,atlas.sizes[k])
                f,fp,af,ap,uc,up=axis.chord(X[i,k],X[j,k],trust)
                gar[sl]+=di2[k]*f;ger[sl]+=di2[k]*theta/(4*(1-theta))*(af+uc)
                bar[sl]+=.5*n[i,k]*di2[k]*fp
                ber[sl]+=.5*abs(n[i,k])*di2[k]*(up+theta*ap)/(1-theta)
            gar-=.5*tau[i]*l2;ger+=.5*tauerr[i]*l2
            for sign in (-1.,1.):
                rows.append(np.r_[-gar+sign*2*r*bar,ger+2*r*ber,0.]/l2)
                rhs.append(1.-sign*2*r*(n[i]@diff)/l2)
        self.feet=np.array(rows),np.array(rhs)

    def solve(self,mass=None):
        d=self.d
        # Second variables are absolute coefficient envelopes. Every true linear spectrum fits at a=0.
        A=[self.feet[0],np.column_stack((np.eye(d),-np.eye(d),np.zeros(d))),
           np.column_stack((-np.eye(d),-np.eye(d),np.zeros(d)))]
        b=[self.feet[1],np.zeros(d),np.zeros(d)]
        if mass is not None:
            rows,rhs=mass
            A.append(np.column_stack((rows,np.zeros((len(rows),d)),-np.ones(len(rows)))));b.append(rhs)
        box=[(-self.trust,self.trust)]*d+[(0.,self.trust)]*d+[(0.,5.)]
        objective=np.r_[np.zeros(d),np.full(d,1.e-8),1.]
        z=np.zeros(2*d+1);log=[]
        for it in range(21):
            worst=0.
            for family in self.constraints:
                aa,bb,err=family.cuts(z);A.append(aa);b.append(bb);worst=max(worst,err)
            if it and worst<=3e-7:break
            lp=linprog(objective,A_ub=np.vstack(A),b_ub=np.concatenate(b),bounds=box,method='highs')
            if not lp.success:return np.zeros(d),dict(status=int(lp.status),iterations=it+1)
            z=lp.x;log.append([it+1,float(z[-1]),worst])
        return z[:d],dict(status=0,final=log[-1],last_violation=worst)
