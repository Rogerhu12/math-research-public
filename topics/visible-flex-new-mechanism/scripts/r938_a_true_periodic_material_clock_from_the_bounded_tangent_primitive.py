"""One degree-one tangent-primitive clock and its actual inverse spatial two-jet."""
import numpy as np
from scipy.interpolate import make_interp_spline
import r938_true_transverse_rim_coordinates_for_the_saved_small_support as F

TAU=2*np.pi
def tangent_jet(W,B):
    er=np.column_stack((np.cos(B[0]),np.sin(B[0]),np.zeros_like(B[0])))
    ep=np.column_stack((-np.sin(B[0]),np.cos(B[0]),np.zeros_like(B[0])))
    G=F.dot(W[0],er);T=F.dot(W[0],ep)
    out=[T,F.dot(W[1],ep)-G*B[1],F.dot(W[2],ep)-G*B[2]]
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        out.append(F.dot(W[k],ep)-F.dot(W[i],er)*B[j]-F.dot(W[j],er)*B[i]-T*B[i]*B[j]-G*B[k])
    return np.stack(out),er,ep,G
def divided(A,q,qx,qxx):
    return np.stack((A[0]/q,A[1]/q-A[0]*qx/q**2,A[2]/q,
        A[3]/q-2*A[1]*qx/q**2+A[0]*(2*qx*qx/q**3-qxx/q**2),
        A[4]/q-A[2]*qx/q**2,A[5]/q))
def cutoff(x,a,b):
    l=F.smooth((x-a)/(b-a));r=F.smooth((1-x-a)/(b-a))
    l[1]/=b-a;l[2]/=(b-a)**2;r[1]/=-(b-a);r[2]/=(b-a)**2
    v=l[0]*r[0];d=l[1]*r[0]+l[0]*r[1];dd=l[2]*r[0]+2*l[1]*r[1]+l[0]*r[2]
    z=np.zeros_like(x);return np.stack((v,d,z,dd,z,z))

class TangentClock:
    def __init__(self,world,x,u,W,cfg):
        self.base=world;self.cfg=cfg;self.base_angle=float(u[0]);self.base_cache={}
        self.report=dict(minimum_clock_derivative=1e30,maximum_clock_derivative=0.,
            maximum_primitive_remainder_relative_error=0.,maximum_inverse_residual=0.,
            maximum_inverse_iterations=0,minimum_remainder_mean=1e30,failed_clocks=[])
        rows=[];hmin=1e30
        for i,value in enumerate(x):
            xx=np.full(len(u),value);_,B,_=world.outer.coordinates(xx,u)
            _,er,ep,G=tangent_jet(W[:,i],B)
            speed=np.linalg.norm(W[2,i],axis=1);h=F.dot(W[2,i],ep)
            den=speed+h;diff=np.where(den>.1*speed,(F.dot(W[2,i],er)**2+W[2,i,:,2]**2)/np.maximum(den,1e-30),speed-h)
            rows.append(G*B[2]+diff);hmin=min(hmin,float(np.min(h/np.maximum(speed,1e-30))))
        Q=np.array(rows);coeff=np.fft.rfft(Q,axis=1)/len(u)
        k=np.arange(coeff.shape[1]);coeff*=np.exp(-1j*k*u[0])[None]
        nr=cfg['source_regular_radial_points']
        regular=(np.arange(nr)+.293)/nr
        ids=np.unique(np.r_[0,[int(np.argmin(abs(x-v))) for v in regular],len(x)-1])
        self.nodes=x[ids];self.coefficients=coeff[ids];self.curve=make_interp_spline(self.nodes,self.coefficients,k=5)
        self.modes=k[1:];self.report['retained_clock_nodes']=len(ids)
        self.report['retained_angular_modes']=len(self.modes)
        self.report['minimum_projected_tangent_ratio_in_saved_field']=hmin
        self.report['largest_high_remainder_coefficient']=float(np.max(abs(coeff[:,max(1,len(k)*3//4):])))
        self.report['saved_remainder_range']=[float(Q.min()),float(Q.max())]
    def save(self,path):
        np.savez_compressed(path,nodes=self.nodes,coefficients=self.coefficients,base_angle=self.base_angle,
            identity_width=self.cfg['clock_identity_width'],full_width=self.cfg['clock_full_width'])
    def primitive(self,x,u):
        c,cx,cxx=[self.curve(x,nu=j) for j in range(3)];e=np.exp(1j*u[:,None]*self.modes[None]);ik=1j*self.modes
        total=lambda a:2*np.real(np.sum(a*e,axis=1))
        R=np.stack((total(c[:,1:]/ik),total(cx[:,1:]/ik),total(c[:,1:]),
            total(cxx[:,1:]/ik),total(cx[:,1:]),total(c[:,1:]*ik)))
        q=np.real(c[:,0]);qx=np.real(cx[:,0]);qxx=np.real(cxx[:,0])
        return R,q,qx,qxx,q+total(c[:,1:])
    def base_tangent(self,x):
        missing=sorted(set(map(float,x))-self.base_cache.keys())
        for a in missing:
            xx=np.array([a]);u=np.array([self.base_angle]);W=self.base.evaluate(xx,u)
            _,B,_=self.base.outer.coordinates(xx,u);T,*_=tangent_jet(W,B)
            self.base_cache[a]=T[:,0]
        v=np.stack([self.base_cache[float(a)] for a in x],axis=1);v[[2,4,5]]=0
        return v
    def forward(self,x,u):
        W=self.base.evaluate(x,u);_,B,_=self.base.outer.coordinates(x,u);T,er,ep,G=tangent_jet(W,B)
        R,q,qx,qxx,Q=self.primitive(x,u)
        R0,*_=self.primitive(x,np.full(len(x),self.base_angle));R0[[2,4,5]]=0
        C=T-self.base_tangent(x)+R-R0
        if min(q)<=0:raise ValueError('The tangent primitive has a nonpositive period mean')
        D=divided(C,q,qx,qxx)
        eta=cutoff(x,self.cfg['clock_identity_width'],self.cfg['clock_full_width'])
        V=F.product(eta,D[:,:,None])[:,:,0];V[0]+=u;V[2]+=1
        speed=np.linalg.norm(W[2],axis=1);h=F.dot(W[2],ep);den=speed+h
        delta=np.where(den>.1*speed,(F.dot(W[2],er)**2+W[2,:,2]**2)/np.maximum(den,1e-30),speed-h)
        actualQ=G*B[2]+delta
        self.report['maximum_primitive_remainder_relative_error']=max(self.report['maximum_primitive_remainder_relative_error'],float(np.max(abs(Q-actualQ)/speed)))
        self.report['minimum_remainder_mean']=min(self.report['minimum_remainder_mean'],float(q.min()))
        self.report['minimum_clock_derivative']=min(self.report['minimum_clock_derivative'],float(V[2].min()))
        self.report['maximum_clock_derivative']=max(self.report['maximum_clock_derivative'],float(V[2].max()))
        if min(V[2])<=1e-8:
            k=int(np.argmin(V[2]));self.report['failed_clocks'].append(dict(x=float(x[k]),u=float(u[k]),derivative=float(V[2,k]),relative_remainder_error=float((Q[k]-actualQ[k])/speed[k])))
            raise ValueError('The actual periodic tangent clock reversed: '+str(self.report['failed_clocks'][-1]))
        return V,W
    def evaluate(self,x,v):
        x,v=np.broadcast_arrays(np.atleast_1d(x),np.atleast_1d(v))
        near=(x<=self.cfg['clock_identity_width'])|(x>=1-self.cfg['clock_identity_width'])
        out=np.empty((6,len(x),3))
        if near.any():out[:,near]=self.base.evaluate(x[near],v[near])
        take=~near
        if not take.any():return out
        xx=x[take];target=v[take];u=target.copy();V,W=self.forward(xx,u)
        for it in range(35):
            residual=V[0]-target;pending=abs(residual)>4e-12
            if not pending.any():break
            ids=np.flatnonzero(pending);u[ids]-=np.clip(residual[ids]/V[2,ids],-.35,.35)
            V[:,ids],W[:,ids]=self.forward(xx[ids],u[ids])
        err=float(np.max(abs(V[0]-target)))
        self.report['maximum_inverse_residual']=max(self.report['maximum_inverse_residual'],err)
        self.report['maximum_inverse_iterations']=max(self.report['maximum_inverse_iterations'],it+1)
        if err>3e-10:raise ValueError('The true periodic inverse remains unresolved: '+str(err))
        us=-V[1]/V[2];uv=1/V[2]
        U=np.stack((u,us,uv,-(V[3]+2*V[4]*us+V[5]*us*us)/V[2],
            -(V[4]+V[5]*us)*uv/V[2],-V[5]*uv*uv/V[2]))
        z=np.zeros(len(xx));X=np.stack((xx,np.ones(len(xx)),z,z,z,z))
        out[:,take]=F.compose(W,X,U)
        return out
