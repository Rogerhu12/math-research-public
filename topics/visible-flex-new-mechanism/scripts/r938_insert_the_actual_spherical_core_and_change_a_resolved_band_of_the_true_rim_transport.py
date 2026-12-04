"""Reconstruct the accepted Cartesian polar state, change its genuine high-frequency rim transport, and insert one exact core."""
import numpy as np
from scipy.interpolate import BPoly,BSpline
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import ORD,TAU,physical_parts


class RimTransport:
    """An explicit finite band correction to the old full donor function. The discarded complement is never removed."""
    def __init__(self,w,cfg):
        self.w=w;self.n=cfg['rim_transform_angles'];self.maximum=cfg['rim_max_mode']
        self.cache={};self.old_cache={}
        if 2*self.maximum>=self.n:raise ValueError('The explicit band reaches Nyquist')
        u=np.arange(self.n)*TAU/self.n
        pieces=[w.collar_delta(us)[:,0] for us in np.array_split(u,cfg['rim_evaluation_batches'])]
        v=np.concatenate(pieces,axis=1)
        self.coeff=np.fft.rfft(v,axis=1)[:,:self.maximum+1]/self.n
        self.coeff[:,1:]*=2
        self.taper=BPoly.from_derivatives([0.,w.width],[[1.,0.,0.],[0.,0.,0.]])
    def delta(self,r,u,lower,scale):
        out=np.zeros((3,3,len(r),len(u),3))
        if scale==0:return physical_parts(out,self.w.g,r)
        rows=np.flatnonzero(r>1-self.w.width)
        if not len(rows):return physical_parts(out,self.w.g,r)
        t=1-r[rows];k=np.arange(lower,self.maximum+1)
        lam=scale*k[None,:,None];T=t[:,None,None]
        a,b,c=self.coeff[:,lower:];f0=a;f1=lam*a-b;f2=.5*(c-2*lam*b+lam**2*a)
        poly=f0+T*(f1+T*f2);dp=f1+2*T*f2;ddp=2*f2
        G=np.exp(-lam*T)
        V=(G*poly,G*(dp-lam*poly),G*(ddp-2*lam*dp+lam**2*poly))
        win=[self.taper(t,nu=i)[:,None,None] for i in range(3)]
        new=(win[0]*V[0],-(win[1]*V[0]+win[0]*V[1]),win[2]*V[0]+2*win[1]*V[1]+win[0]*V[2])
        e=np.exp(1j*k[:,None]*u)
        for i in range(3):
            old=np.einsum('ri,ikc->rkc',self.w.hw(r[rows],nu=i),self.coeff[:,lower:])
            change=new[i]-old
            # Both exact radial Taylor jets agree. Avoid subtracting large equal λ² terms at t=0.
            change[t==0]=0.
            for j in range(3):out[i,j,rows]=np.einsum('rkc,ku->ruc',change,(1j*k[:,None])**j*e,optimize=True).real
        return physical_parts(out,self.w.g,r)


def blend(outer,inner,C):
    w,ws,wss=[v[:,None,None] for v in C];diff=inner-outer
    Z=outer+w[None]*diff
    Z[1]+=ws*diff[0];Z[3]+=2*ws*diff[1]+wss*diff[0];Z[4]+=ws*diff[2]
    return Z


class HardCoreAnnulus:
    """A single C2 world map on the whole material hemisphere and one fixed g."""
    def __init__(self,parent,zparent,kernel,core,r0,blend_width,lower,scale,cfg):
        self.parent=parent;self.zparent=zparent;self.kernel=kernel;self.core=core
        self.w=parent.w;self.g=self.w.g;self.sh=self.w.sh;self.height=self.w.height
        self.r0=r0;self.width=blend_width;self.lower=lower;self.scale=scale
        self.polar=None;self.traces=None
        self.beta=min(.23,.56-r0)
        if self.beta<=0 or self.width<=0 or self.r0+self.width>=1.:raise ValueError('Invalid exact-core sleeve')
        self.blender=BPoly.from_derivatives([r0,r0+blend_width],[[1.,0.,0.],[0.,0.,0.]])
        xi=r0+(1-r0)*np.asarray(cfg['annulus_radial_breaks'])
        knots=np.r_[[r0]*4,xi,[1.]*4]
        self.sp=BSpline(knots,np.eye(len(knots)-4),3);self.nr=self.sp.c.shape[1]-6
        self.m=cfg['annulus_angular_pairs'];self.nm=2*self.m;self.n=3*self.nm*self.nr
    def base(self,r,u):
        r=np.asarray(r);u=np.asarray(u)
        key=(r.tobytes(),u.tobytes())
        if key not in self.kernel.old_cache:
            if len(self.kernel.old_cache)>8:self.kernel.old_cache.clear()
            self.kernel.old_cache[key]=self.parent.jets(r,u,self.zparent)
        k=(key,self.lower,self.scale)
        if k not in self.kernel.cache:
            if len(self.kernel.cache)>14:self.kernel.cache.clear()
            self.kernel.cache[k]=self.kernel.delta(r,u,self.lower,self.scale)
        out=self.kernel.old_cache[key]+self.kernel.cache[k]
        idx=np.flatnonzero(r<self.r0+self.width)
        if not len(idx):return out
        a=r[idx];v=np.maximum(0.,(a-self.r0)/self.beta);t=np.tanh(v)
        arg=np.where(a<=self.r0,a,self.r0+self.beta*t)
        dg=1-t*t;dd=-2*t*dg/self.beta
        RR=self.core.raw(arg,u)
        RR[3]=RR[3]*dg[:,None,None]**2+RR[1]*dd[:,None,None]
        RR[4]*=dg[:,None,None];RR[1]*=dg[:,None,None]
        q,qx,_=self.g.jet(a*a);q=q[:,None,None];dq=(2*a*qx)[:,None,None]
        inner=np.array([RR[0],-q*RR[1],RR[2],q*q*RR[3]+q*dq*RR[1],-q*RR[4],RR[5]])
        C=np.zeros((3,len(a)));mask=a>self.r0
        C[0]=1.
        for j in range(3):C[j,mask]=self.blender(a[mask],nu=j)
        C[2]=q[:,0,0]**2*C[2]+q[:,0,0]*dq[:,0,0]*C[1]
        C[1]=-q[:,0,0]*C[1]
        vout=blend(out[:,idx],inner,C);vout[:,~mask]=inner[:,~mask]
        out[:,idx]=vout
        return out
    def factors(self,r,u):
        # All freedoms vanish through order two at both true hard boundaries.
        q,qx,_=self.g.jet(r*r);rd=[np.zeros((len(r),self.nr)) for i in range(3)]
        take=r>self.r0
        for j in range(3):rd[j][take]=self.sp(r[take],nu=j)[:,3:-3]
        R=[rd[0],-q[:,None]*rd[1],q[:,None]**2*rd[2]+(2*r*q*qx)[:,None]*rd[1]]
        A=[]
        for d in range(3):
            k=np.repeat(2*np.arange(self.m)+(d<2),2)
            phase=np.tile([1.,-1j],self.m)
            if d==2:
                # Real DC and cos/sin(2u),..., cos(2mu). No inactive sin(0u) column.
                k=np.r_[0,np.repeat(2*np.arange(1,self.m),2),2*self.m]
                phase=np.r_[1.,np.tile([1.,-1j],self.m-1),1.]
            wave=phase[:,None]*np.exp(1j*k[:,None]*u)
            A.append([((1j*k[:,None])**j*wave).real for j in range(3)])
        return R,A
    def apply(self,base,fac,z):
        R,A=fac;out=base.copy()
        for j,(i,a) in enumerate(ORD):
            for d,Z in enumerate(z.reshape(3,self.nr,self.nm)):out[j,:,:,d]+=R[i]@Z@A[d][a]
        return out
    def jets(self,r,u,z):
        return self.apply(self.base(r,u),self.factors(r,u),z)
