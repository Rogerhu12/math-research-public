"""Pull the actual failed contact tests back by material identity and differentiate their world two-jets on the current parent."""
import numpy as np


class MaterialContactRays:
    def __init__(self,selected,W,cap):
        self.r=selected.r;self.cap=cap
        ncur=len(selected.ix);nc=len(selected.i)
        # A local covector of the world two-jet at each end of each test.
        refs=np.r_[selected.ix,selected.i,selected.j,selected.far.ravel()]
        self.sites=np.unique(refs)
        local=lambda a:np.searchsorted(self.sites,a)
        ix=local(selected.ix);i=local(selected.i);j=local(selected.j);far=local(selected.far)
        P=W[self.sites];T=P[:,1:3];G=T@T.swapaxes(1,2);iG=np.linalg.inv(G)
        N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        hess=P[:,[3,4,4,5]].reshape(-1,2,2,3)
        rows=ncur+nc+len(far);self.first=np.empty(rows,int);self.second=np.empty(rows,int)
        self.LA=np.zeros((rows,6,3));self.LB=np.zeros_like(self.LA)
        self.val=np.empty(rows)
        for k,(v,u,sgn) in enumerate(zip(selected.v,ix,np.sign(selected.curvature))):
            v=v/np.sqrt(v@G[u]@v);hv=np.einsum('a,b,abc->c',v,v,hess[u])
            kap=N[u]@hv;mult=self.r*sgn;self.val[k]=mult*kap
            self.first[k]=self.second[k]=u
            self.LA[k,1:3]=mult*(-(iG[u]@T[u]@hv)[:,None]*N[u]-2*kap*v[:,None]*(v@T[u]))
            self.LA[k,3:6]=mult*np.array([v[0]**2,2*v[0]*v[1],v[1]**2])[:,None]*N[u]
        for k,(u,q,sgn) in enumerate(zip(i,j,np.sign(selected.signed_chord)),start=ncur):
            d=P[q,0]-P[u,0];l2=d@d;c=2*self.r*(N[u]@d)/l2
            self.val[k]=sgn*c;self.first[k]=u;self.second[k]=q
            pos=2*sgn*(self.r*N[u]-c*d)/l2
            self.LA[k,0]=-pos;self.LB[k,0]=pos
            self.LA[k,1:3]=-2*sgn*self.r/l2*(iG[u]@T[u]@d)[:,None]*N[u]
        for k,(u,q) in enumerate(far,start=ncur+nc):
            d=P[q,0]-P[u,0];norm=np.linalg.norm(d)
            self.val[k]=norm/cap;self.first[k]=u;self.second[k]=q;self.LA[k,0]=-d/(norm*cap);self.LB[k,0]=-self.LA[k,0]
        self.proposed=selected.values.copy()
        if max(abs(selected.price_selected(W)-self.val))>2e-9:
            raise ArithmeticError('parent constraint value at the transported material tests disagrees')

    def action(self,V):
        return np.einsum('pij,pij->p',self.LA,V[self.first])+np.einsum('pij,pij->p',self.LB,V[self.second])
