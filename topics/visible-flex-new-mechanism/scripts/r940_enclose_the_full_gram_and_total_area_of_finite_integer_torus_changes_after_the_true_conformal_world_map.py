"""Convex finite windows for the Gram tensor after a true rational conformal map and global area normalization."""
import numpy as np


class AreaWindow:
    def __init__(self,F,modes,b):
        self.X=F[:,0];self.T=F[:,1:3];self.Xbasis=modes[:,0];self.Tbasis=modes[:,1:3]
        self.b=b;self.b2=b@b
        self.w=1-2*self.X@b+self.b2*np.sum(self.X*self.X,axis=1)
        self.dw=2*(self.b2*self.X-b)
        self.area=np.linalg.norm(np.cross(self.T[:,0],self.T[:,1]),axis=1)
        if np.min(self.area)<=0 or np.min(self.w)<=0:raise ArithmeticError('singular original area or conformal map')
        L=np.linalg.inv(np.linalg.cholesky(self.T@self.T.swapaxes(1,2)))
        self.frame=L@self.T;self.D=L@self.Tbasis
        self.u=self.area/self.w**2;self.mean=self.u.mean()

    def gradients(self,dframe,dposition,weight):
        return (np.einsum('n,nia,nik->ak',weight,self.D,dframe)+
                np.einsum('n,na,nk->ak',weight,self.Xbasis,dposition)).ravel()/len(weight)

    def rows(self,coeff,delta):
        c=coeff.reshape(-1,3);disp=self.Xbasis@c
        B=self.D@c;A=B@self.frame.swapaxes(1,2)
        anti=np.stack(((A[:,0,0]-A[:,1,1])/2,(A[:,0,1]+A[:,1,0])/2),axis=1)
        small=self.area*(1+np.trace(A,axis1=1,axis2=2)-np.sum(anti**2,axis=1))
        large=.5*self.area*np.sum((self.frame+B)**2,axis=(1,2))
        v=self.w+np.einsum('ni,ni->n',self.dw,disp);w=v+self.b2*np.sum(disp*disp,axis=1)
        smallrel=small/self.area;vrel=v/self.w;bad=[]
        if min(smallrel.min(),vrel.min())<=1.e-7:
            for i in np.argsort(vrel)[:8]:
                bad.append((-(self.Xbasis[i,:,None]*self.dw[i]).ravel()/self.w[i],1.e-7-vrel[i],None))
            for i in np.argsort(smallrel)[:8]:
                p,q=anti[i];mat=np.array([[1-p,-q],[-q,1+p]])@self.frame[i]
                bad.append((-(self.D[i].T@mat).ravel(),1.e-7-smallrel[i],None))
            return bad,None
        e=self.u
        lower=2*e-e**2*w*w/small
        upper=.5*((large/v)**2/self.area+self.area/v**2)
        mix=np.zeros_like(A)
        mix[:,0,0]=1-anti[:,0];mix[:,1,1]=1+anti[:,0]
        mix[:,0,1]=-anti[:,1];mix[:,1,0]=-anti[:,1]
        frame= (self.area*e**2*(w/small)**2)[:,None,None]*(mix@self.frame)
        position=(-2*e**2*w/small)[:,None]*(self.dw+2*self.b2*disp)
        dl=self.gradients(frame,position,np.ones(len(w)))
        frame=(large/v**2)[:,None,None]*(self.frame+B)
        position=(-(large**2/self.area+self.area)/v**3)[:,None]*self.dw
        du=self.gradients(frame,position,np.ones(len(w)))
        actualT=self.T+self.Tbasis@c
        actual=np.mean(np.linalg.norm(np.cross(actualT[:,0],actualT[:,1]),axis=1)/w**2)
        bounds=np.array([lower.mean(),actual,upper.mean()])
        rows=[(-dl/self.mean,(1-delta)-bounds[0]/self.mean,None),
              (du/self.mean,bounds[2]/self.mean-(1+delta),None)]
        return rows,bounds


class NormalizedPhysicalWindow:
    def __init__(self,section,astar,epsilon,area_tolerance):
        self.area=AreaWindow(section.parts[1],section.shapes[1],section.pole)
        self.delta=area_tolerance;n=section.n;self.pole=section.pole;self.b2=self.pole@self.pole
        Z=section.parts[0][:n];M=section.shapes[0][:n]
        self.Xbasis=M[:,0];self.Z=section.L@section.J[:n]@Z[:,1:3]
        self.B=section.L@section.J[:n]@M[:,1:3]
        self.w=1-2*Z[:,0]@self.pole+self.b2*np.sum(Z[:,0]**2,axis=1)
        self.dw=2*(self.b2*Z[:,0]-self.pole)
        left,_,right=np.linalg.svd(self.Z,full_matrices=False)
        self.polar=right.swapaxes(-1,-2)@left.swapaxes(-1,-2)
        self.upper=np.sqrt((1+epsilon)*(1-area_tolerance)*self.area.mean/astar)
        self.lower=np.sqrt((1-epsilon)*(1+area_tolerance)*self.area.mean/astar)

    def rows(self,coeff):
        rows,area=self.area.rows(coeff,self.delta)
        if area is None:return rows
        c=coeff.reshape(-1,3);X=self.Xbasis@c;raw=self.Z+self.B@c
        v=self.w+np.einsum('ni,ni->n',self.dw,X);w=v+self.b2*np.sum(X*X,axis=1)
        left,s,right=np.linalg.svd(raw,full_matrices=False)
        ev,U=np.linalg.eigh(.5*(raw@self.polar+(raw@self.polar).swapaxes(1,2)))
        violations=(s[:,0]-self.upper*v,self.lower*w-ev[:,0])
        for side,value in enumerate(violations):
            for k in np.argsort(value)[-16:]:
                if side==0:
                    cov=(left[k,:,0]@self.B[k])[:,None]*right[k,0]
                    cov-=self.upper*self.Xbasis[k,:,None]*self.dw[k]
                else:
                    e=U[k,:,0];cov=self.lower*self.Xbasis[k,:,None]*(self.dw[k]+2*self.b2*X[k])
                    cov-=(e@self.B[k])[:,None]*(self.polar[k]@e)
                rows.append((cov.ravel()/self.w[k],value[k]/self.w[k],None))
        return rows

    def check(self,coeff):
        c=coeff.ravel();d=np.cos(np.arange(len(c))*.73)*.013
        zero,bounds=self.area.rows(c,self.delta);step=2.**-15
        p=self.area.rows(c+step*d,self.delta)[0];m=self.area.rows(c-step*d,self.delta)[0]
        if bounds is None:raise ArithmeticError('area finite-difference direction outside branch')
        error=max(abs((pp[1]-mm[1])/(2*step)-z[0]@d) for z,pp,mm in zip(zero,p,m))
        slack=min(bounds[1]-bounds[0],bounds[2]-bounds[1])
        if error>2.e-7 or slack< -3.e-10*self.area.mean:raise ArithmeticError(('finite conformal window check',error,slack))
        return [float(error),float(slack),bounds.tolist()]
