"""A compact ambient map matches new initial tangent data while placing every initial surface point in the old convex hull."""
import numpy as np

from initial_material_disk_graph import InitialDisk,polar


class GraphFields:
    def __init__(self,F,T,n,N,origin,E,axis,reference,radius,matrices):
        self.raw=(F,T,n,N);self.m=len(matrices);count=len(F)
        self.V=np.zeros((self.m,count,3));self.dV=np.zeros((self.m,count,3,3))
        self.ddV=np.zeros((self.m,count,3,3,3))
        X=F-origin;rho=(X*X).sum(1)/radius**2;sel=rho<1.
        if not sel.any():return
        x=X[sel];a=1.-rho[sel];chi=a**4
        dchi=(-8*a**3/radius**2)[:,None]*x
        Hchi=48*(a**2/radius**4)[:,None,None]*x[:,:,None]*x[:,None,:]-8*(a**3/radius**2)[:,None,None]*np.eye(3)
        z=x@E.T
        for i,M in enumerate(matrices):
            w=z@M
            _,h,grad,B,_=reference.chart(w)
            desired=w@E+h[:,None]*axis
            diff=desired-x
            D=E.T@M
            Dw=D@E+(D@grad[:,:,None])*axis
            Ddiff=Dw-np.eye(3)
            Hw=(D@B@D.T)[:,:,:,None]*axis
            self.V[i,sel]=chi[:,None]*diff
            self.dV[i,sel]=dchi[:,:,None]*diff[:,None,:]+chi[:,None,None]*Ddiff
            cross=dchi[:,:,None,None]*Ddiff[:,None,:,:]
            self.ddV[i,sel]=Hchi[:,:,:,None]*diff[:,None,None,:]+cross+cross.swapaxes(1,2)+chi[:,None,None,None]*Hw

    def tangent_inputs(self):
        return np.einsum('nia,knab->knib',self.raw[1],self.dV)

    def shape(self,coef):
        X,T,n,N=self.raw
        y=X+np.einsum('k,kna->na',coef,self.V)
        J=np.eye(3)+np.einsum('k,knab->nab',coef,self.dV)
        DD=np.einsum('k,knabc->nabc',coef,self.ddV)
        u=T@J;orientation=np.sign(np.sum(np.cross(T[:,0],T[:,1])*n,axis=1))
        v=np.cross(u[:,0],u[:,1]);length=np.linalg.norm(v,axis=1)
        if min(length)<=0:raise ArithmeticError('world surface lost rank')
        m=orientation[:,None]*v/length[:,None]
        b=-(T@N.swapaxes(1,2)+N@T.swapaxes(1,2))/2
        first=np.einsum('na,nab,nb->n',n,J,m)
        second=np.einsum('nia,nabc,njb,nc->nij',T,DD,T,m)
        B=first[:,None,None]*b+second
        Z=-B@np.linalg.solve(u@u.swapaxes(1,2),u)
        return y,u,m,Z
