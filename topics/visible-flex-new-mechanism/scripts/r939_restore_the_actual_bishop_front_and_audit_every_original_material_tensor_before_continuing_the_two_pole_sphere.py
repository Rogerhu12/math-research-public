"""Restore the true curvature front, the two hard spherical caps and all original target grids."""
import numpy as np
from scipy.interpolate import CubicSpline
import r939_define_one_periodic_positive_material_tensor_and_compose_two_capped_positive_labels_on_the_moving_sphere as charts


class Pooled(charts.Reference):
    def __init__(self,nets,S,pc):
        self.S=S;self.pole=pc;na=101;self.h=charts.TAU/na;self.u0=0.;self.ang=np.arange(na)*self.h
        rr=[];zz=[];priority=[]
        for dat in nets:
            s=dat['s'];u=dat['u'];g=dat['one_reference'];rad=np.unique(s);ang=np.unique(u)
            P=np.stack([np.ones(len(s)),self.radius(s)[0]],-1)
            c=np.linalg.cholesky(g/P[:,:,None]/P[:,None,:])
            z=np.stack([np.log(c[:,0,0]),c[:,1,0],np.log(c[:,1,1])],-1).reshape(len(rad),len(ang),3)
            spl=CubicSpline(np.r_[ang,ang[0]+charts.TAU],np.concatenate([z,z[:,:1]],axis=1),axis=1,bc_type='periodic')
            zz.extend(spl(self.ang));rr.extend(rad);priority.extend([len(ang)]*len(rad))
        rr=np.array(rr);zz=np.array(zz);priority=np.array(priority);ix=np.argsort(rr)
        groups=np.split(ix,np.flatnonzero(np.diff(rr[ix])>.00008)+1)
        ix=np.array([g[np.argmax(priority[g])] for g in groups]);self.rad=rr[ix];z=zz[ix]
        a=CubicSpline(np.r_[self.ang,charts.TAU],np.concatenate([z,z[:,:1]],axis=1),axis=1,bc_type='periodic')
        self.C=a.c.transpose(2,0,1,3)

    def jets(self,s,u):
        j=np.clip(np.searchsorted(self.rad,s,side='right')-1,0,len(self.rad)-2)
        delta=self.rad[j+1]-self.rad[j];v=(s-self.rad[j])/delta
        w,wp=charts.gate(v);wp/=delta
        a=(u%charts.TAU)/self.h;k=np.floor(a).astype(int)%len(self.ang);d=(a-np.floor(a))*self.h
        W=np.stack([d**3,d*d,d,np.ones_like(d)],-1);Wu=np.stack([3*d*d,2*d,np.ones_like(d),0*d],-1)
        C=self.C[j,:,k,:];D=self.C[j+1,:,k,:]-C;value=C+w[:,None,None]*D
        z=np.einsum('nkj,nk->nj',value,W);zs=wp[:,None]*np.einsum('nkj,nk->nj',D,W)
        zu=np.einsum('nkj,nk->nj',value,Wu)
        phase=(self.pole-abs(s))/self.S;w,wp=charts.gate((phase-.666)/.018);wp*=(-np.sign(s)/(.018*self.S))
        zs=w[:,None]*zs+wp[:,None]*z;zu*=w[:,None];z*=w[:,None]
        p,dp=self.radius(s)
        a,m,c=np.exp(z[:,0]),z[:,1],np.exp(z[:,2]);L=np.zeros((len(s),2,2))
        L[:,0,0]=a;L[:,1,0]=p*m;L[:,1,1]=p*c
        def der(h,d):
            U=np.zeros_like(L);U[:,0,0]=a*h[:,0];U[:,1,0]=p*h[:,1]+d*m;U[:,1,1]=(p*h[:,2]+d)*c
            A=U@L.swapaxes(-1,-2);return A+A.swapaxes(-1,-2)
        return L@L.swapaxes(-1,-2),der(zs,dp),der(zu,0.)


def check(ref,nets,mod):
    r=[]
    for i,dat in enumerate(nets):
        s,u=dat['s'],dat['u'];G=ref.jets(s,u)[0]
        old=dat['one_reference'];inv=np.linalg.inv(np.linalg.cholesky(old))
        drift=abs(np.linalg.eigvalsh(inv@G@inv.swapaxes(-1,-2))-1)
        rel=(ref.pole-abs(s))/ref.S;cap=rel<.65
        P=ref.S*np.sin(rel[cap]);gg=np.zeros((sum(cap),2,2));gg[:,0,0]=1;gg[:,1,1]=P**2
        I=mod.metrics(dat['world'][:,:,cap,:]);e=float(abs(I-gg).max());f=float(abs(G[cap]-gg).max())
        r.append(dict(mesh=i,sites=len(s),hard_sites=int(sum(cap)),target_drift=float(drift.max()),hard_empirical=e,hard_reference=f,
                      worst_s=float(s[np.unravel_index(np.argmax(drift),drift.shape)[0]])))
    return r
