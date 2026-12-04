"""Fixed-center entropy support and convex physical plane roots; moments reuse ad1cba8d/11fd20c7."""
import numpy as np
from r938_continuous_rim_support_and_actual_height_coordinates_for_a_complete_small_core_world import Model,vals
import r938_true_transverse_rim_coordinates_for_the_saved_small_support as F
import r938_tangent_plane_foot_algebra_for_the_saved_small_support as J

dot=lambda a,b:np.einsum('ni,ni->n',a,b)
class FixedSupport(Model):
    def __init__(self,rims,centers,radius,temperature,batch=32):
        self.rims=rims;self.centers=np.asarray(centers);self.r=radius;self.temp=temperature;self.batch=batch
        self.stats={};self.info=dict(center_count=len(centers),radius=radius,temperature=temperature)
    def weights(self,n):
        C=self.centers;t=self.temp;scores=n@C.T;shift=scores.max(axis=1)
        z=(scores-shift[:,None])/t;p=np.exp(z);total=p.sum(axis=1);p/=total[:,None]
        m=p@C;entropy=np.log(total)-np.sum(p*z,axis=1);f=self.r+t*entropy
        return p,m,f
    def normal_position(self,n,radius=False):
        p,m,f=self.weights(n);X=m+f[:,None]*n
        if not radius:return X
        D=self.centers[None]-m[:,None];cov=np.einsum('nk,nki,nkj->nij',p,D,D)
        P=np.eye(3)[None]-n[:,:,None]*n[:,None,:]
        A=f[:,None,None]*P+np.einsum('nij,njk,nkl->nil',P,cov,P)/self.temp
        return X,A
    def from_normal_jets(self,Q):
        n,nx,nu,nxx,nxu,nuu=Q;p,m,f=self.weights(n);C=self.centers;t=self.temp
        def column(v):return (v@C.T-dot(m,v)[:,None])/t
        def centered(j):return j@C-j.sum(axis=1)[:,None]*m
        wx,wu=column(nx),column(nu);mx=centered(p*wx);mu=centered(p*wu)
        fx,fu=-dot(n,mx),-dot(n,mu)
        out=[m+f[:,None]*n,mx+fx[:,None]*n+f[:,None]*nx,mu+fu[:,None]*n+f[:,None]*nu]
        for va,vb,vab,wa,wb,ma,fa,fb in ((nx,nx,nxx,wx,wx,mx,fx,fx),(nx,nu,nxu,wx,wu,mx,fx,fu),(nu,nu,nuu,wu,wu,mu,fu,fu)):
            mab=centered(p*(wa*wb+column(vab)));fab=-dot(mab,n)-dot(ma,vb)
            out.append(mab+fab[:,None]*n+fa[:,None]*vb+fb[:,None]*va+f[:,None]*vab)
        return np.stack(out)
    def geometry(self,x,u,c=None,full=True):
        x,u=np.broadcast_arrays(np.atleast_1d(x),np.atleast_1d(u));parts=[]
        for k in range(0,len(x),self.batch):
            N,_=self.normal(x[k:k+self.batch],u[k:k+self.batch])
            Q=np.stack([vals(N,i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
            parts.append(self.from_normal_jets(Q))
        return None,None,np.concatenate(parts,axis=1)
    def plane_coordinates(self,plane,target,phi_seed,report):
        E=plane[0];n0=np.cross(E[:,0],E[:,1]);n0/=np.linalg.norm(n0,axis=1)[:,None]
        t=np.zeros((len(n0),2));X0=self.normal_position(n0)
        e=np.linalg.norm(J.apply(E,X0-target[0]),axis=1)
        if np.any(e>=self.r):raise ValueError('The convex plane-foot existence bound has no radius margin')
        bound=1.1*e/np.sqrt(self.r**2-e**2)+.002
        report['maximum_convex_initial_plane_error']=max(report.get('maximum_convex_initial_plane_error',0.),float(e.max()))
        rejected=0
        def evaluate(v):
            V=n0+np.einsum('nk,nki->ni',v,E);length=np.linalg.norm(V,axis=1);n=V/length[:,None]
            X,A=self.normal_position(n,True);res=J.apply(E,X-target[0])
            jac=np.einsum('nki,nij,nlj->nkl',E,A,E)/length[:,None,None]
            return n,res,jac
        n,res,jac=evaluate(t)
        for it in range(36):
            err=np.linalg.norm(res,axis=1)
            if err.max()<2e-13:break
            step=np.linalg.solve(jac,res[...,None])[...,0];fraction=np.ones(len(t));pending=err>2e-13
            for search in range(24):
                trial=t-fraction[:,None]*step
                inside=np.linalg.norm(trial,axis=1)<bound
                # Evaluate all lanes to keep their fixed plane frames together.
                nn,rr,jj=evaluate(trial);newerr=np.linalg.norm(rr,axis=1)
                take=pending&inside&((newerr<err*(1-1e-4*fraction))|(newerr<2e-12))
                t[take]=trial[take];n[take]=nn[take];res[take]=rr[take];jac[take]=jj[take]
                pending[take]=False
                if not pending.any():break
                fraction[pending]*=.5;rejected+=int(pending.sum())
            if pending.any():raise ValueError('A fixed-support convex plane Newton step failed to descend')
        if np.linalg.norm(res,axis=1).max()>4e-11:raise ValueError('Fixed-support convex plane residual remains')
        phi=np.arctan2(n[:,1],n[:,0]);phi+=2*np.pi*np.rint((phi_seed-phi)/(2*np.pi))
        theta=np.arctan2(n[:,2],np.linalg.norm(n[:,:2],axis=1))
        lo,hi=[np.arctan(r.data(phi)[:,0]) for r in self.rims]
        a=(theta-lo)/(hi-lo)
        report['maximum_convex_foot_iterations']=max(report.get('maximum_convex_foot_iterations',0),it+1)
        report['convex_foot_rejected_trials']=report.get('convex_foot_rejected_trials',0)+rejected
        report['maximum_convex_normal_coordinate']=max(report.get('maximum_convex_normal_coordinate',0.),float(np.linalg.norm(t,axis=1).max()))
        return a,phi

class PhysicalRim(F.PhysicalRim):
    def charts(self,y,q,donor):
        if donor:return super().charts(y,q,True)
        g,e,E,N=self.frame(q)
        target=np.stack((g[0]+y[:,None]*E[0],E[0],g[1]+y[:,None]*E[1],np.zeros_like(g[0]),E[1],g[2]+y[:,None]*E[2]))
        plane=[np.stack((a,b),axis=1) for a,b in zip(e,E)]
        a,u=self.raw.plane_coordinates(plane,target,self.raw.rims[self.side].lift(q),self.report)
        fun=lambda aa,uu:self.raw.geometry(aa,uu)[2]
        return J.plane_foot(fun,plane,target,a,u,-2.,3.,self.report)
