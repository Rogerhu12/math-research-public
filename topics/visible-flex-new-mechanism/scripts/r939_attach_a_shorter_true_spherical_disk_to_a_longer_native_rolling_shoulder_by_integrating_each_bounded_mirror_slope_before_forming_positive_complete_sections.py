"""Join a newly cut true spherical disk to a longer original rolling shoulder.

Each mirror uses the actual primitive of the selected Bernstein vertical normal
component. Its position is never interpolated through sampled quintic jets.
"""
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BPoly
from numpy.polynomial.legendre import leggauss
import r939_close_the_whole_widening_polar_receiver_by_a_constant_meridian_radius_and_use_its_real_parallel_in_every_mirror_normalized_section as polar
import r939_normalize_two_true_rounded_center_sections_by_their_mirror_widths_and_close_both_meridians_before_taking_the_outer_parallel as prior
old=prior.old;op=prior.op;Jet=prior.Jet

class MirrorPrimitive:
    def __init__(self,p,n,B,C,limit):
        u=np.array([0.,np.pi/2]);z0,z1=p.lo,p.hi;self.length=z1-z0;self.lo=z0
        A,B1,l,h=prior.controls(p,u,n,B,C,limit,.000035);self.start=A[0];self.end=B1[0]
        if np.min(h-l)<-1e-10:raise ArithmeticError('Ordered normal-component controls conflict')
        t,wt=prior.gauss(96,13);e=prior.bern(n,t);ql=e@l;dr=e@(h-l);target=(self.end-self.start)/self.length
        lower=target-wt@prior.speed(ql);upper=wt@prior.speed(ql+dr)
        self.room=self.length*np.stack((lower,upper))
        if min(lower.min(),upper.min())<=0:raise ValueError('Signed two-mirror displacement is outside these envelopes '+str(self.room.tolist()))
        a=np.zeros(2);b=np.ones(2)
        for _ in range(52):
            c=(a+b)/2;test=wt@prior.speed(ql+dr*c)<target
            a=np.where(test,c,a);b=np.where(test,b,c)
        self.theta=(a+b)/2;self.co=l+(h-l)*self.theta
        self.Q=BPoly(self.co[:,None,:],np.array([0.,1.]));self.dQ=self.Q.derivative()
        self.nodes,self.weights=leggauss(18);self.cells=96
        j=np.arange(self.cells)
        T=(j[:,None]+.5*(1+self.nodes))/self.cells
        val=prior.speed(self.Q(T))
        inc=np.einsum('j,ijk->ik',self.weights,val)*self.length/(2*self.cells)
        self.prefix=np.vstack((np.zeros(2),np.cumsum(inc,axis=0)))
        self.closure=self.end-self.start-self.prefix[-1]
        if max(abs(self.closure))>3e-10:raise ArithmeticError('Two independent Gauss orders disagree on the total mirror displacement')
    @classmethod
    def from_archive(cls,p,archive):
        # All controls and cell integrals come from the formally recorded mirror file.
        self=cls.__new__(cls)
        lo,hi=archive['z']
        if max(abs(np.array([p.lo-lo,p.hi-hi])))>2e-13:
            raise ValueError('Archived physical mirror cuts do not belong to these two donors')
        self.lo=lo;self.length=hi-lo;self.co=archive['q'];self.theta=archive['t']
        self.prefix=archive['moment'];self.closure=archive['correction'];self.cells=len(self.prefix)-1
        if self.prefix.shape!=(97,2) or self.co.shape[1]!=2:raise ValueError('Invalid mirror coefficient archive')
        u=np.array([0.,np.pi/2]);self.start=p.left.section(np.full(2,lo),u)[0]
        self.end=p.right.section(np.full(2,hi),u)[0]
        if np.max(abs(self.start+self.prefix[-1]+self.closure-self.end))>2e-12:
            raise ValueError('Reconstructed displacement does not reach the archived true upper rim')
        self.Q=BPoly(self.co[:,None,:],np.array([0.,1.]));self.dQ=self.Q.derivative()
        self.nodes,self.weights=leggauss(18)
        return self
    def eval(self,z):
        x=np.clip((z-self.lo)/self.length,0.,1.);i=np.minimum((x*self.cells).astype(int),self.cells-1)
        start=i/self.cells;span=x-start;T=start[:,None]+(.5*span[:,None])*(1+self.nodes)
        integral=self.prefix[i]+.5*self.length*span[:,None]*np.einsum('i,nij->nj',self.weights,prior.speed(self.Q(T)))
        q=self.Q(x);p=prior.speed(q);k=self.dQ(x)/(self.length*(1-q*q)**1.5)
        f=x**3*(10-15*x+6*x*x);fp=30*x*x*(1-x)**2/self.length
        fpp=60*x*(1-x)*(1-2*x)/self.length**2
        return self.start+integral+f[:,None]*self.closure,p+fp[:,None]*self.closure,k+fpp[:,None]*self.closure

def actual_disk(body,q):
    # h,S,H stay those of this actual time. Only the retained material cut changes.
    body.q=q;body.cap.cut=q
    donor=op.physical.transport.old.w.previous.donor
    body.cap.cp=donor.source.Cap([body.S,body.H,q,body.h,0,1],[0.,0.,0.],[0.,0.,0.,0.],donor.Identity(),0.,0.,0.)
    return body

class Body(prior.Body):
    def __init__(self,truebody,opts,time,setting,left,cached=None):
        r=setting['r'];self.r=r;self.time=time;self.settings=setting;self.body=truebody;self.left=left
        self.receiver=polar.Uniform(truebody.S,truebody.h,truebody.H,.83)
        self.right=polar.Uniform(truebody.S,truebody.h,truebody.H,.83,rolling=r)
        self.zl=setting['lower'];self.zr=self.receiver.O+(truebody.S*truebody.h-r)*np.cos(truebody.q/truebody.h+.006)-.003
        self.stop=[setting['left_stop'],min(setting['right_stop'],.52*(self.zr-self.right.O))]
        if self.zl+self.stop[0]/2>.211:raise ArithmeticError('Native donor would leave its certified inner-height interval')
        problem=SimpleNamespace(lo=self.zl,hi=self.zr,left=self.left,right=self.right)
        self.axes_curve=(MirrorPrimitive(problem,setting['degree'],setting['rate']/(2*r),setting['negative'],setting['limit'])
                         if cached is None else MirrorPrimitive.from_archive(problem,cached))
        self.disk=prior.Disk()
    def axes(self,z):
        zs,ind=np.unique(z,return_inverse=True);h,p,k=self.axes_curve.eval(zs)
        return [Jet(h[ind,j],p[ind,j],0.,k[ind,j]) for j in range(2)]
    def donor(self,j,Z,T,axes):
        sg=1 if j==0 else -1;edge=self.zl if j==0 else self.zr;d=self.left if j==0 else self.right
        local=edge+sg*old.join.stopped(sg*(Z-edge),self.stop[j]);z,idx=np.unique(local.a[0],return_inverse=True)
        width=[prior.lift(d.section(z,np.full_like(z,u))[:,idx],local,Jet(0.*idx)) for u in (0.,np.pi/2)]
        return prior.pull(d,local,T,axes[0]/width[0],axes[1]/width[1])
    def center(self,z,u):
        z,u=np.broadcast_arrays(z,u);z=z.ravel();u=u.ravel()
        lo=z<=self.zl;hi=z>=self.zr;mid=~(lo|hi);out=np.empty((6,len(z)))
        if lo.any():out[:,lo]=self.left.section(z[lo],u[lo])
        if hi.any():out[:,hi]=self.right.section(z[hi],u[hi])
        if mid.any():
            Z=Jet(z[mid],1.,0.);T=Jet(u[mid],0.,1.);ax=self.axes(Z.a[0])
            start=self.zl+old.join.stopped(Z-self.zl,self.stop[0]);end=self.zr-old.join.stopped(self.zr-Z,self.stop[1])
            xx=(Z-start)/(end-start);w=old.join.cutoff(xx);shapes=[self.donor(i,Z,T,ax) for i in (0,1)]
            E,re=prior.pull(self.disk,Z,T,*ax);v=self.settings['ellipse']*16*(w*(1-w))*(w*(1-w))
            H=((1-w)*shapes[0][0]+w*shapes[1][0])*(1-v)+v*E
            rho=((1-w.a[0])*shapes[0][1]+w.a[0]*shapes[1][1])*(1-v.a[0])+v.a[0]*re
            # Central symmetry before this shift is kept; two nonparallel actual translations
            # remove a vertical mirror without altering the horizontal curvature radius.
            y=(Z-self.zl)/(self.zr-self.zl);g=(y*(1-y))*(y*(1-y))*(y*(1-y))
            H=H+64*self.time*g*((1-y)*self.settings['cx']*T.cos()+y*self.settings['cy']*T.sin())
            out[:,mid]=prior.pack(H,rho)
        return out
