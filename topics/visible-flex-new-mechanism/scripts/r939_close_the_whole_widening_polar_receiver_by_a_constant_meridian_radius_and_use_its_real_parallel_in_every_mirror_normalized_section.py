"""Relax the added strong cap before fitting whole sections under the true signed center curvature condition."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BPoly,BSpline
from scipy.optimize import linprog
from types import SimpleNamespace
import r939_normalize_two_true_rounded_center_sections_by_their_mirror_widths_and_close_both_meridians_before_taking_the_outer_parallel as base
old=base.old;op=base.op;Jet=base.Jet

class Uniform(old.join.Receiver):
    def __init__(self,S,h,H,q,rolling=0.):
        super().__init__(S,h,H,q)
        # Solve the integral equation again for the bulk radius. Its dependence
        # on that radius is affine, including the smoothing collar itself.
        m=self.hard_mass+self.b*self.width/2
        bulk=(self.a0-m)/(self.c-self.width/2)
        t=np.polynomial.polynomial.polymul([self.b-bulk],[0.,0.,0.,10.,-15.,6.])
        self.P[:len(t)]+=t
        self.IP=np.r_[0.,self.P/np.arange(1,len(self.P)+1)]
        self.b=bulk;self.extra=0.;self.rolling=rolling
        self.hard_mass=self.width*np.polynomial.polynomial.polyval(1.,self.IP)
        if self.b<.56 or abs(self.b*self.c+self.hard_mass-self.a0)>4.e-14:
            raise ArithmeticError('Closed positive bulk receiver does not meet its actual meridian moment')
    def profile(self,c,position=True):
        x,a,rm=super().profile(c,position)
        if self.rolling:
            a-=self.rolling*c;rm-=self.rolling
            if position:x-=self.rolling*np.sqrt(np.maximum(0.,1-c*c))
        return x,a,rm

class Rounded:
    def __init__(self,phase,aspect):
        self.angles=(phase,phase+np.pi/2);self.b=aspect
        self.scale=sum(np.hypot(np.cos(t),aspect*np.sin(t)) for t in self.angles)
    def section(self,z,u):
        h=np.zeros_like(u);hp=h.copy();rho=h.copy()
        for phase in self.angles:
            c=np.cos(u-phase);s=np.sin(u-phase);q=np.hypot(c,self.b*s)
            h+=q;hp+=(self.b**2-1)*s*c/q;rho+=self.b**2/q**3
        return np.stack((h,0*h,0*h,hp,0*h,rho))/self.scale


class Body(base.Body):
    def __init__(self,body,opts,time,setting,left,lo,r,cached=None):
        old.Body.__init__(self,body,opts,time,opts['design'],left,lo,r)
        self.settings=setting
        self.receiver=Uniform(body.S,body.h,body.H,body.q)
        self.right=Uniform(body.S,body.h,body.H,body.q,rolling=r)
        self.zr=self.receiver.O+(body.S*body.h-r)*np.cos(body.q/body.h+.006)-.003
        self.zl=lo
        self.closing=None
        p=SimpleNamespace(lo=self.zl,hi=self.zr,left=self.left,right=self.right)
        u=np.array([0.,np.pi/2]);L=self.zr-self.zl
        B=setting['rate']/(2*r)
        self.stage=[]
        # The order is fixed for this physical family. The last step only records
        # whether these two particular closed meridians exist.
        if cached is None:
            raw,info=base.solve(p,u,setting['degree'],B,setting['negative'],setting['limit'],
                           .00007,48,12)
            self.info=info
            if raw is None:raise ValueError('Two real mirror displacements are outside this finite turn law: '+str(info))
            h,pz,k,controls,mix=raw
            z=np.linspace(self.zl,self.zr,len(h))
            for idx,(s,j) in enumerate(((self.left,0),(self.right,-1))):
                E=s.section(np.full_like(u,z[j]),u)
                h[j],pz[j],k[j]=E[0],E[1],E[2]
            self.curve=BPoly.from_derivatives(z,np.stack((h,pz,k),axis=1))
        else:
            self.curve=BPoly(cached[0]['c'],cached[0]['z']);self.info=cached[1]
            if abs(self.curve.x[0]-self.zl)+abs(self.curve.x[-1]-self.zr)>1e-13:raise ValueError('Archived quarter-time meridian endpoints changed')
        self.bounds=dict(width_control_lower=float(self.curve.c.min()),
            endpoint_slope_rates=[(s.section(np.full_like(u,v),u)[2]/(1+s.section(np.full_like(u,v),u)[1]**2)**1.5).tolist()
                                  for s,v in ((self.left,self.zl),(self.right,self.zr))])
        if self.bounds['width_control_lower']<=0:raise ValueError('A physical meridian width is not known positive from its coefficients')
        self.d=min(setting['stop'],.50*(self.zr-self.right.O),.15*L)
        self.disk=Disk()
        self.shapes=[base.Disk(),Rounded(0.,.27),Rounded(np.pi/4,.29)]
        t=np.r_[np.zeros(6),[.065,.16,.29,.44,.60,.75,.89],np.ones(6)]
        self.spline=BSpline(t,np.eye(len(t)-6),5)
        x=np.array([np.mean(t[k+1:k+6]) for k in range(len(t)-6)])
        w=x*x*x*(10+x*(-15+6*x))
        el=setting['ellipse']*16*(w*(1-w))**2
        self.weights=np.zeros((len(x),5))
        self.weights[:,0]=(1-w)*(1-el);self.weights[:,1]=w*(1-el);self.weights[:,2]=el
        self.weights[:3]=[1.,0.,0.,0.,0.];self.weights[-3:]=[0.,1.,0.,0.,0.]
        self.initial_weights=self.weights.copy()
    def design(self,z,u):
        Z=Jet(z,1.,0.);T=Jet(u,0.,1.);axes=self.axes(z)
        items=[self.donor(i,Z,T,axes) for i in (0,1)]+[base.pull(g,Z,T,*axes) for g in self.shapes]
        P=np.stack([base.pack(a,r) for a,r in items])
        L=self.zr-self.zl
        B=[self.spline((z-self.zl)/L,nu=j)/L**j for j in range(3)]
        def der(d,k):return B[d][:,:,None]*P[:,k].T[:,None,:]
        return np.stack([v.reshape(len(z),-1) for v in
                         (der(0,0),der(0,1)+der(1,0),der(0,2)+2*der(1,1)+der(2,0),
                          der(0,3),der(0,4)+der(1,3),der(0,5))])
    def center(self,z,u):
        z,u=np.broadcast_arrays(z,u);z=z.ravel();u=u.ravel()
        lo=z<=self.zl;hi=z>=self.zr;i=~(lo|hi);out=np.empty((6,len(z)))
        if np.any(lo):out[:,lo]=self.left.section(z[lo],u[lo])
        if np.any(hi):out[:,hi]=self.right.section(z[hi],u[hi])
        if np.any(i):out[:,i]=np.einsum('kni,i->kn',self.design(z[i],u[i]),self.weights.ravel())
        return out
    def fit(self,opt):
        z,u=old.grid(self,opt['work_r'],opt['work_a'],.354)
        zh,uh=old.grid(self,opt['work_r']+10,opt['work_a']+8,.711)
        def inside(z,u):
            live=(z>self.zl)&(z<self.zr)
            return z[live],u[live]
        z,u=inside(z,u);zh,uh=inside(zh,uh)
        D=self.design(z,u);J=self.design(zh,uh);m=D.shape[-1];nr=m//5
        sumrows=sparse.csr_matrix(np.repeat(np.eye(nr),5,axis=1))
        def scores(H,z,u):
            vals=old.summary(H,z,u,self.r)
            gap=max(0.,-vals['minimum_center_curvature']-1/(2*self.r))
            fold=max(0.,.045-vals['smallest_height_derivative'])
            size=0.
            if self.time==0:
                limit=np.sqrt(np.maximum(.01,(1.499-self.r)**2-z*z))
                width=abs(u-np.pi/2)<1.e-12
                size=max(0.,(H[0]-limit).max())+max(0.,H[0,width].max()-.739+self.r)
            return [gap+8*fold+9*size,vals]
        info=[]
        for _ in range(opt['passes']):
            c0=self.weights.ravel().copy();H=np.einsum('kni,i->kn',D,c0)
            p,k,b,rho=H[[1,2,4,5]];a=np.hypot(1.,p);B=1/(2*self.r)
            rows=[];values=[]
            def add(M,v,j=None):
                sl=np.zeros((len(M),4))
                if j is not None:sl[:,j]=-1.
                rows.append(sparse.hstack((sparse.csr_matrix(M),sl),format='csr'))
                values.append(np.broadcast_to(v,(len(M),)))
            dp=.44
            add(D[1],dp);add(-D[1],dp)
            A=.94/self.r
            add(D[2]-(3*A*p*a)[:,None]*D[1],A*a**3-k,1)
            G=np.zeros((len(z),2,2));G[:,0,0]=rho*rho;G[:,0,1]=G[:,1,0]=rho*b;G[:,1,1]=a*a+b*b
            inv=np.linalg.inv(np.linalg.cholesky(a[:,None,None]*G)).transpose(0,2,1)
            _,R=old.finite.pencil(H,np.zeros_like(H),1.,B)
            rays=[R]+[inv@v for v in np.array([np.cos(np.arange(7)*np.pi/7),np.sin(np.arange(7)*np.pi/7)]).T]
            for v in rays:
                y,w=v.T;l=rho*y+b*w;rhs=B+rho*y*y-k*w*w
                grad=(2*B*a*y*l+y*y)[:,None]*D[5]+(2*B*a*w*l)[:,None]*D[4]+(B*(2*a*p*w*w+p/a**2))[:,None]*D[1]-(w*w)[:,None]*D[2]
                for sign in (-1,1):add(-grad+sign*(B*a*dp/8)[:,None]*D[1],rhs,0)
            if self.time==0.:
                q=np.sqrt(np.maximum(.01,(1.499-self.r)**2-z*z))
                add(D[0],q-H[0],2)
                w=abs(u-np.pi/2)<1e-12;add(D[0,w],.739-self.r-H[0,w],2)
            add(np.eye(m),0.,3);add(-np.eye(m),0.,3)
            bounds=[(0.,0.) if i//5<3 or i//5>=nr-3 else (-x,1-x) for i,x in enumerate(c0)]
            sol=linprog(np.r_[np.zeros(m),1.,4.,11.,.0015],A_ub=sparse.vstack(rows),b_ub=np.concatenate(values),
                A_eq=sparse.hstack((sumrows,sparse.csr_matrix((nr,4)))),b_eq=np.zeros(nr),bounds=bounds+[(0.,None)]*4,method='highs-ipm')
            if not sol.success:raise ArithmeticError(sol.message)
            choice=None;trials=[]
            for frac in (0.,.09,.25,.55,.85,1.):
                c=c0+frac*sol.x[:m];ww=c.reshape(nr,5)
                if np.min(ww)<-1e-8:raise ArithmeticError('Normal-profile simplex failed')
                # Cleaning a roundoff residual gives the actual convex weights that will be stored.
                ww=np.maximum(ww,0.);ww/=ww.sum(axis=1)[:,None];c=ww.ravel()
                v1=scores(np.einsum('kni,i->kn',D,c),z,u);v2=scores(np.einsum('kni,i->kn',J,c),zh,uh)
                val=v1[0]+v2[0];trials.append([frac,val,v2[1]['smallest_height_derivative'],v2[1]['minimum_center_curvature']])
                if choice is None or val<choice[0]-1e-8:choice=(val,frac,ww)
            self.weights=choice[2];info.append(dict(step=choice[1],trials=trials,slacks=sol.x[m:].tolist()))
            if choice[1]==0:break
        return info
