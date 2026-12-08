"""World and registration adjoints of an unsmoothed material tensor or position load."""
import numpy as np
import anchored
import graph
import density
import mass

TAU=2*np.pi


class Material:
    def __init__(self,surf,y):
        p=surf.P
        a=anchored.HarmonicChart.__new__(anchored.HarmonicChart)
        a.P=p;a.n,a.m=p.shape
        raw=np.stack(np.meshgrid(np.arange(a.n)/a.n+1/8,np.arange(a.m)/a.m,indexing='ij'),-1)
        a.potential=p.U-raw;a.anchor=a.potential[0,0]
        x,e=a.invert(y)
        _,J,H,tabs=a.values(x,2,True)
        w=graph.point_values(surf.X,TAU*x,graph.ORDERS)
        tangent=TAU*w[:,1:3];g=tangent@tangent.swapaxes(-1,-2);inv=np.linalg.inv(J)
        self.S=surf;self.P=p;self.x=x;self.w=w;self.T=tangent;self.inv=inv
        self.G=inv.swapaxes(-1,-2)@g@inv;self.packed=mass.pack(self.G)
        self.J=J;self.H=H;self.tabs=tabs;self.error=e
        self.master=[[graph.weights(graph.MASTER[k],TAU*x[:,k],d) for d in (0,1)] for k in (0,1)]

    def reverse(self,ids,packed=None,position=None):
        ids=np.asarray(ids,int);n=len(ids)
        if packed is None:packed=np.zeros((n,3))
        if position is None:position=np.zeros((n,3))
        M=packed[:,[0,1,1,2]].reshape(-1,2,2).copy()
        M[:,0,1]*=.5;M[:,1,0]*=.5
        I=self.inv[ids];T=self.T[ids];S=self.S
        lT=2*(I@M@I.swapaxes(-1,-2))@T
        lJ=-2*(self.G[ids]@M@I.swapaxes(-1,-2))
        second=TAU**2*self.w[ids][:,[3,4,4,5]].reshape(-1,2,2,3)
        gx=np.einsum('pid,pijd->pj',lT,second)
        gx+=np.einsum('pki,pkij->pj',lJ,self.H[ids])
        gx+=np.einsum('pd,pjd->pj',position,T)
        v=np.einsum('pji,pj->pi',I,gx)
        a,b=self.tabs;A,B=self.master
        def dep(e,f,w):return e.T@(w[:,None]*f)
        rr=[]
        for comp in range(2):
            r=dep(a[0][ids],b[0][ids],-v[:,comp])
            r+=dep(a[1][ids],b[0][ids],lJ[:,comp,0])+dep(a[0][ids],b[1][ids],lJ[:,comp,1])
            r[0,0]+=v[:,comp].sum()
            rr.append(r)
        p=self.P
        fields=np.stack([density.adj.gradient(p.solve(q),p.k,p.l) for q in rr],axis=-1)
        q=fields@p.D.swapaxes(-1,-2);K=-(q+q.swapaxes(-1,-2))/2
        tr=np.sum(K*p.C,axis=(-1,-2))
        stress=.5*tr[...,None,None]*p.inverse-p.density[...,None,None]*(p.inverse@K@p.inverse)
        d=S.tangent_load(2*stress@p.T)
        loads=np.stack([dep(A[0][ids],B[0][ids],position[:,i])
                        +TAU*(dep(A[1][ids],B[0][ids],lT[:,0,i])
                              +dep(A[0][ids],B[1][ids],lT[:,1,i])) for i in range(3)],axis=-1)
        d+=S.scale*S.seed.coeff(loads)+(np.sum(position*self.w[ids,0])+np.sum(lT*T))*S.dlogscale
        return d,v.sum(axis=0)
