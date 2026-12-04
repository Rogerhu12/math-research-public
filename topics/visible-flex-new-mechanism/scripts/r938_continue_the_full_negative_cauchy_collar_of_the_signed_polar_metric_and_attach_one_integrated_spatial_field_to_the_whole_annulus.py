"""Advance the native noncharacteristic shoulder along the selected signed metric and integrate a single C2 collar."""
import numpy as np
from scipy.interpolate import CubicSpline
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as geometry


class NativeCollar:
    def __init__(self,model,u,rho,source,targets,options):
        self.M=model
        self.u=np.asarray(u)
        self.rho=np.asarray(rho)
        self.source=source
        self.L=model.L
        self.freq=1j*np.arange(len(u)//2+1)
        self.freq[-1]=0j
        p,v,mu=model.p(0.)
        X,T,U,A,B,C=source
        e=U/p
        N=np.cross(e,T)
        N/=np.linalg.norm(N,axis=1)[:,None]
        H=np.einsum('ij,ij->i',N,C)/p
        V=p*np.einsum('ij,ij->i',N,B)
        self.state=np.column_stack((H,V,X,T,e,N))
        self.history=[0.]
        self.acc=[model.L**2*A]
        self.readings=[]
        self.stopped='configured end'
        x=0.
        count=0
        # The curvature is polynomial in each normalized span before division by positive P.
        # Locate the first nonnegative point or zero at a boundary. These polynomial roots are finite diagnostics.
        stop=targets[-1]
        for i,a in enumerate(model.rk[:-1]):
            if a>=stop:break
            h=model.rk[i+1]-a
            poly=model.poly[i]
            real=np.polynomial.polynomial.polyroots(poly)
            for root in real:
                if abs(root.imag)<1e-8 and -.0000000001<=root.real<=1.0000000001:
                    z=a+h*np.clip(root.real,0.,1.)
                    if 0.<z<=stop:
                        stop=max(0.,z-1e-8);self.stopped='first working curvature root'
            if model.p(a)[2]>=0:
                stop=min(stop,a);self.stopped='nonnegative curvature at a true material breakpoint'
        stations=np.unique(np.r_[0.,[a for a in targets if 0<a<stop],model.rk[(model.rk>0)&(model.rk<stop)],stop])
        for dst in stations[1:]:
            Q=self.state
            while x<dst-2e-15:
                f,c=self.rhs(x,Q)
                dx=min(dst-x,options['cfl']*2*np.pi/(len(u)*self.L*max(c,.05)),options['max_dx'])
                if not np.isfinite(dx) or dx<=1e-11 or count>=options['step_limit']:
                    self.stopped='finite step budget or degeneracy';break
                g,_=self.rhs(x+.5*dx,Q+.5*dx*self.L*f)
                k,_=self.rhs(x+.5*dx,Q+.5*dx*self.L*g)
                m,_=self.rhs(x+dx,Q+dx*self.L*k)
                cand=Q+(dx*self.L/6)*(f+2*g+2*k+m)
                if not np.isfinite(cand).all() or np.max(abs(cand[:,:2]))>60 or np.min(abs(cand[:,0]))<.008:
                    self.stopped='loss of regular finite Gauss elimination';break
                Q=cand;x+=dx;count+=1
            if abs(x-dst)>1e-12:break
            self.state=Q
            p,v,mu=model.p(x);K=mu/p
            ell=Q[:,0]/p;m=Q[:,1]/p**2;n=(K+m*m)/ell
            eig=(ell+n)/2
            diff=np.hypot((ell-n)/2,m)
            err=self.du(Q[:,2:5])-p*Q[:,8:11]
            self.readings.append(dict(x=float(x),P=float(p),K=float(K),min_abs_ell=float(abs(ell).min()),
                actual_II_eigen_abs=float(np.max(abs(eig)+diff)),angular_frame_error=float(np.linalg.norm(err,axis=1).max())))
            self.history.append(float(x))
            self.acc.append(self.L**2*n[:,None]*Q[:,11:14])
        self.steps=count
        self.history=np.asarray(self.history);self.acc=np.asarray(self.acc)
        if len(self.history)<2:raise ArithmeticError('No nonempty resolved negative Cauchy collar')
        self.finish()

    def du(self,a):
        spec=np.fft.rfft(a,axis=0)
        multiplier=self.freq if a.ndim==1 else self.freq[:,None]
        res=np.fft.irfft(spec*multiplier,n=len(self.u),axis=0)
        return res/(self.rho if a.ndim==1 else self.rho[:,None])

    def rhs(self,x,Q):
        p,v,mu=self.M.p(x);K=mu/p
        ell=Q[:,0]/p;m=Q[:,1]/p**2
        if np.min(abs(ell))<1e-6:raise ArithmeticError('Noncharacteristic trace lost during an RK stage')
        n=(K+m*m)/ell
        T,e,N=Q[:,5:8],Q[:,8:11],Q[:,11:14]
        der=self.du(np.stack((m,n),axis=1))
        rhs=np.column_stack((der[:,0]+v*n,p*der[:,1],T,n[:,None]*N,m[:,None]*N,-n[:,None]*T-m[:,None]*e))
        speed=np.max((abs(m)+np.sqrt(max(0.,-K)))/(p*abs(ell)*self.rho))
        return rhs,speed

    def finish(self):
        knots=np.r_[self.u,self.u[0]+2*np.pi]
        data=self.acc.transpose(1,0,2)
        self.ac=CubicSpline(knots,np.concatenate((data,data[:1]),axis=0),axis=0,bc_type='periodic').c
        # Add only integrated accelerations to the common initial position and velocity.
        # The same continuous angular cubic coefficients are integrated in the radial variable.
        self.vc=np.zeros_like(self.ac);self.xc=np.zeros_like(self.ac)
        for i,h in enumerate(np.diff(self.history)):
            a,b=self.ac[:,:,i],self.ac[:,:,i+1]
            self.xc[:,:,i+1]=self.xc[:,:,i]+h*self.vc[:,:,i]+h*h*(a/3+b/6)
            self.vc[:,:,i+1]=self.vc[:,:,i]+h*(a+b)/2
        X,T,U,A,B,C=self.source
        self.initx=[geometry.Periodic(self.u,X[:,k],U[:,k],C[:,k]) for k in range(3)]
        self.initt=[geometry.Periodic(self.u,self.L*T[:,k],self.L*B[:,k]) for k in range(3)]

    def evaluate(self,x,phi):
        u=self.u[0]+(phi-self.u[0])%(2*np.pi)
        j=np.clip(np.searchsorted(self.u,u,'right')-1,0,len(self.u)-1)
        i=np.clip(np.searchsorted(self.history,x,'right')-1,0,len(self.history)-1)
        f=np.minimum(i+1,len(self.history)-1)
        dx=x-self.history[i];theta=u-self.u[j]
        delta=self.history[f]-self.history[i]
        def coeff(arr,t):
            return arr[:,j,t]
        def at(arr,t,o):
            c=coeff(arr,t)
            z=theta[:,None]
            if o==0:return ((c[0]*z+c[1])*z+c[2])*z+c[3]
            if o==1:return (3*c[0]*z+2*c[1])*z+c[2]
            return 6*c[0]*z+2*c[1]
        fields=[]
        for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            pos=np.column_stack([f0(u,b) for f0 in self.initx])
            vel=np.column_stack([f0(u,b) for f0 in self.initt])
            a0=at(self.ac,i,b);a1=at(self.ac,f,b)
            rate=np.divide(a1-a0,delta[:,None],out=np.zeros_like(a0),where=delta[:,None]>0)
            h=dx[:,None]
            if a==0:val=pos+x[:,None]*vel+at(self.xc,i,b)+h*at(self.vc,i,b)+h*h*(a0/2+h*rate/6)
            elif a==1:val=vel+at(self.vc,i,b)+h*(a0+h*rate/2)
            else:val=a0+h*rate
            fields.append(val)
        return np.stack(fields)


def blend_jet(x,left,right):
    t=np.clip((x-left)/(right-left),0.,1.);v=t*t*t*(10+t*(-15+6*t))
    s=30*t*t*(1-t)**2/(right-left);ss=60*t*(1-t)*(1-2*t)/(right-left)**2
    return v,s,ss


class Complete:
    def __init__(self,previous,coef,collar,join):
        self.previous=previous;self.coef=coef
        self.collar=collar;self.left,self.right=join

    def evaluate(self,x,u):
        old,_=self.previous.material(x,u,self.coef)
        ids=np.where(x<self.right)[0]
        if len(ids)==0:return old
        xx=x[ids];C=self.collar.evaluate(xx,u[ids]);W=old[:,ids,:].copy()
        s,sp,spp=blend_jet(xx,self.left,self.right)
        z=(1-s)[None,:,None]*C+s[None,:,None]*W
        d=W-C
        z[1]+=sp[:,None]*d[0]
        z[3]+=2*sp[:,None]*d[1]+spp[:,None]*d[0]
        z[4]+=sp[:,None]*d[2]
        old[:,ids,:]=z
        return old
