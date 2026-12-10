"""Evaluate the literal cap and physical spline controls at arbitrary native material points."""
import numpy as np
from r940_freeze_one_quintic_fourier_position_over_the_complete_attained_cap_movie_and_change_its_actual_spatial_control_net import (
    gate,bern,boundary,time_row,local_basis,TN,TAU,ETA,raw,normalized)
from r940_register_the_new_convex_hull_initial_metric_to_the_actual_complete_macro_cap_by_two_positive_time_dependent_disk_shears import basis as map_basis
from r940_move_the_actual_initial_cap_inside_its_original_convex_hull_and_corotate_the_same_integrable_displacement_through_the_entire_movie import anchors,axrot,R
from r940_release_the_whole_polar_patch_and_both_spatial_jets_through_the_registered_analytic_cap_movie_in_regular_cartesian_coordinates import (
    Points,basis,screen,mul,M,CENTERS,tensor,at)
class Oracle:
    def __init__(self,W,rim,table,phi,ac,rule):
        self.W=W;self.rim=rim;self.table=table;self.phi=phi;self.c=ac;self.rule=rule
        self.q=np.einsum('mj,mjk->mk',ac,anchors(W));self.rows=ac.sum(axis=1);self.fixed={}
    def points(self,t,y,v):
        u=np.asarray(v)%1*TAU;key=(float(t),y.tobytes(),u.tobytes())
        if key in self.fixed:return self.fixed[key]
        W=self.W;z,_,w=W.world(y,u);base=raw(w,z);h=base.copy();i,s=time_row(t,self.table['time']);out=y>=ETA
        if t:
            tau=(1-s)*self.table['pole'][i]+s*self.table['pole'][i+1]
            a,b,d=gate(y);rr=boundary(self.rim.rim(u,t)-self.rim.rim(u,0.))
            h[:,0]+=(1-a[:,None])*rr[:,0]+a[:,None]*tau
            h[:,1]+=b[:,None]*(tau-rr[:,0]);h[:,2]+=(1-a[:,None])*rr[:,1]
            h[:,3]+=d[:,None]*(tau-rr[:,0]);h[:,4]-=b[:,None]*rr[:,1];h[:,5]+=(1-a[:,None])*rr[:,2]
            ys=self.table['y'];j=np.clip(np.searchsorted(ys,y,'right')-1,0,len(ys)-2);dy=np.diff(ys)[j]
            g=np.clip((y-ys[j])/dy,0.,1.);cc=(1-s)*self.table['c'][i,j]+s*self.table['c'][i+1,j]
            m=np.arange(cc.shape[2]);ep=np.exp(1j*u[:,None]*m);ep[:,1:]*=2;on=(y>0)&(~out)
            tr=[ep,1j*m*ep,-m*m*ep]
            for k,cols in enumerate(((0,2,5),(1,4),(3,))):
                val=np.einsum('ni,nimk->nmk',bern(5-k,g),cc)
                for l,col in enumerate(cols):h[on,col]+=np.einsum('nmk,nm->nk',val[on],tr[l][on]).real
                if k<2:cc=(5-k)*np.diff(cc,axis=1)/dy[:,None,None,None]
            j,b=time_row(t,TN)
            for layer in self.phi.layers:
                for k,f in ((j,1-b),(j+1,b)):
                    if k and f:
                        centers,values=layer[k-1];h+=f*(local_basis(y,u,centers)@values)
            h[out]=base[out];h[out,0]+=tau
        if np.any(self.c):
            B=map_basis(y,v,True);q=np.array([1.,1.,1/TAU,1.,1/TAU,1/TAU**2])
            A=np.stack([b@self.rows for b in B],axis=1)*q[None]
            Z=np.stack([b@self.q for b in B],axis=1)*q[None,:,None]-A[:,:,None]*base[:,0,None,:]
            Z[:,1:]-=A[:,0,None,None]*base[:,1:];Z[:,3]-=2*A[:,1,None]*base[:,1]
            Z[:,4]-=A[:,1,None]*base[:,2]+A[:,2,None]*base[:,1];Z[:,5]-=2*A[:,2,None]*base[:,2]
            h+=Z@axrot(t,self.rule).T
        P=Points(W.p,y,u);B=mul(screen(P),basis(P,W.pair.d,slice(None),M,CENTERS))
        result=(normalized(w,h),B)
        if len(self.fixed)>400:self.fixed.clear()
        self.fixed[key]=result
        return result
    def rates(self,t,xy,c):
        a,b=self.points(t,xy[:,0],xy[:,1]);z=a+b@c;G,I,n,k,V=tensor(z)
        return np.max(abs(k),axis=1)*R
    def search(self,t,c,seed,iters=5):
        seed=np.unique(np.asarray(seed).reshape(-1,2),axis=0)
        dirs=np.array([[0,0],[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]])
        cand=seed.copy();rate=self.rates(t,c,cand)
        for i in range(iters):
            # The axial candidates deliberately retain fixed-y paths across radial material knots.
            z=cand[:,None,:]+dirs[None]*np.array([.0068,.0036])*(.53**i)
            z[:,:,0]=np.clip(z[:,:,0],.0001,.9999993);z[:,:,1]%=1
            rr=self.rates(t,c,z.reshape(-1,2)).reshape(len(cand),-1)
            j=rr.argmax(axis=1);cand=z[np.arange(len(cand)),j];rate=rr[np.arange(len(cand)),j]
        return [[float(a),float(b),float(k)] for (a,b),k in zip(cand,rate)]
    def restrictions(self,t,c,points):
        xy=np.unique(np.asarray(points).reshape(-1,2),axis=0);P,B=self.points(t,xy[:,0],xy[:,1]);z=P+B@c
        G,_,n,k,V=tensor(z);T=z[:,1:3];inv=np.linalg.inv(G);J=[];values=[]
        for j in (0,1):
            v=V[:,:,j];sq=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
            w=np.einsum('ni,nik->nk',v,T);h=np.einsum('ni,nik->nk',sq,z[:,3:])
            beta=(inv@T@h[:,:,None])[:,:,0];dw=np.einsum('ni,nim->nm',v,B[:,1:3]);db=np.einsum('ni,nim->nm',sq,B[:,3:])-np.einsum('ni,nim->nm',beta,B[:,1:3])
            d=R*(db[:,:,None]*n[:,None,:]-2*k[:,j,None,None]*dw[:,:,None]*w[:,None,:])
            for sign in (-1.,1.):J.extend(sign*d);values.extend(-sign*R*k[:,j])
        return np.array(J),np.array(values)
