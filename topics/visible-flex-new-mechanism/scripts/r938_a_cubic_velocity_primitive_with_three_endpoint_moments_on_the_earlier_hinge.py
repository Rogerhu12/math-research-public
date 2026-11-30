"""Moment-corrected radial velocity on the attained two-hard-disk shoulder and its one periodic Cartesian primitive."""
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from r938_the_co_moving_triangular_extension_of_both_actual_hard_disks import ambient
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import EXT,layout
from r938_fixed_material_inverse_observations_on_the_new_two_bend_disk import raw_at
from r938_two_fixed_collar_radial_clocks_on_the_actual_scale_four_bending_sphere import Clock,fixed_points

def norm(X):return np.linalg.norm(X,axis=-1)
def unit(X):
    v=norm(X)
    if np.min(v)<=1.e-12 or not np.isfinite(v).all():raise ValueError('zero true input radial speed')
    return X/v[...,None]
def S(x):
    z=np.clip(x,0.,1.);d=(x>0)&(x<1)
    return z**3*(10+z*(-15+6*z)),30*z*z*(1-z)**2*d,60*z*(1-z)*(1-2*z)*d

def scalar_basis(s,p):
    lo,hi=EXT,layout()[3];L=hi-lo;x=(s-lo)/L
    a=x*x*(1-x)**2;ap=2*x*(1-x)*(1-2*x)/L
    angles=[p*0+1,np.cos(p),np.sin(p),np.cos(2*p),np.sin(2*p),np.exp(3*(np.cos(p-4.44)-1.))]
    modes=[];dm=[]
    for k in range(3):
        f=(2*x-1)**k
        df=np.zeros_like(x) if k==0 else (2*k/L)*(2*x-1)**(k-1)
        for h in angles:
            modes.append(16*a[:,None]*f[:,None]*h);dm.append(16*(ap*f+a*df)[:,None]*h)
    for center,width in ((1.1237862870096171,.26),(1.6286796236979553,.31)):
        z=(s-center)/width;f=np.maximum(1-z*z,0.)**3
        df=-6*z*np.maximum(1-z*z,0.)**2/width
        for h in angles:
            modes.append(f[:,None]*h);dm.append(df[:,None]*h)
    return np.stack(modes,axis=2),np.stack(dm,axis=2)

def primitive_weights(s):
    h=np.diff(s);a=np.zeros_like(s);b=a.copy()
    a[:-1]+=h/2;a[1:]+=h/2;b[:-1]+=h*h/12;b[1:]-=h*h/12
    return a,b

class RadialTable:
    def __init__(self,q,c,t,nang=64,level=0,tau=.2682,embedded_fraction=0.):
        self.q=q;self.clock=c;self.t=t;self.nang=nang
        lo,hi=EXT,layout()[3];self.lo=lo;self.hi=hi
        joins=[lo,lo+.015,*layout()[:3],1.1237862870096171,1.6286796236979553,hi-.095,hi-1/64,hi-1/256,hi]
        other=np.linspace(lo,hi,51+18*level)
        self.s=np.unique(np.r_[np.array(joins),other,hi-1/4096,hi-1/8192])
        self.p=2*np.pi*np.arange(nang)/nang
        Y=raw_at(self.s,self.p,t,q);self.ambient_inverse_error=0.
        if embedded_fraction:
            s,p=np.broadcast_arrays(self.s[:,None],self.p[None,:])
            full,self.ambient_inverse_error=ambient(fixed_points(s,p),t)
            Y=(1-embedded_fraction)*Y+embedded_fraction*full
        self.V=Y[:,:,1];self.Vs=Y[:,:,3]
        self.T=unit(self.V);raw_speed=norm(self.V)
        self.Ts=(self.Vs-self.T*np.sum(self.T*self.Vs,axis=-1,keepdims=True))/raw_speed[...,None]
        target,angle=np.broadcast_arrays(self.s[:,None],self.p[None,:])
        P=Clock().value(target,angle,c);F=fixed_points(P[:,:,0],angle)
        speed=norm(F[:,:,1]);self.m=(speed*P[:,:,1])[...,None]
        self.ms=((np.sum(F[:,:,1]*F[:,:,3],axis=-1)/speed)*P[:,:,1]**2+speed*P[:,:,3])[...,None]
        T0=unit(F[:,:,1]);normal=unit(np.cross(F[:,:,1],F[:,:,2]));side=np.cross(normal,T0)
        geodesic=np.sum(side*F[:,:,3],axis=-1)/speed**2
        self.cap=np.sqrt(geodesic**2+tau**(-2));self.tau=tau
        self.a,self.b=primitive_weights(self.s)
        # These cutoffs are identically zero on both hard regions.
        self.D,self.Ds=scalar_basis(self.s,self.p)
        self.window,self.dw=self.gate(.10)
        self.lock,self.dlock=self.gate(.055)
        dx=(self.s-lo)/(hi-lo)
        self.additional=np.stack((2*dx-1,6*dx*(1-dx)-1),axis=1)
        self.additional_d=np.stack((np.zeros_like(dx)+2.,6*(1-2*dx)),axis=1)/(hi-lo)
        self.psi=dx**3*(1-dx)**3
        self.psip=3*dx**2*(1-dx)**2*(1-2*dx)/(hi-lo)
        mass=self.a@self.psi+self.b@self.psip;self.psi/=mass;self.psip/=mass
    def gate(self,w):
        x=(self.s-self.lo-.014)/w;y=(self.hi-.010-self.s)/w
        a,b,_=S(x);c,d,_=S(y)
        return (a*c)[:,None,None],((b*c-a*d)/w)[:,None,None]
    def integrate(self,a,b):return np.einsum('s,spj->pj',self.a,a)+np.einsum('s,spj->pj',self.b,b)
    def velocities(self,params,u):
        guide=self.T+self.D@params;ds=self.Ts+self.Ds@params
        tt=unit(guide);v=norm(guide)[...,None]
        dtt=(ds-tt*np.sum(tt*ds,axis=-1,keepdims=True))/v
        u0=u[:,:3];slope=np.zeros((len(self.s),len(u),3))
        if u.shape[1]>3:
            extra=u[:,3:].reshape(len(u),2,3)
            u0=u0[None,:,:]+np.einsum('sk,pki->spi',self.additional,extra)
            slope=np.einsum('sk,pki->spi',self.additional_d,extra)
        v0=tt+self.window*u0;dv=dtt+self.dw*u0+self.window*slope
        T=unit(v0);v=norm(v0)[...,None]
        deriv=(dv-T*np.sum(dv*T,axis=-1,keepdims=True))/v
        G=self.lock*(self.m*T-self.V)
        J=self.dlock*(self.m*T-self.V)+self.lock*(self.ms*T+self.m*deriv-self.Vs)
        return G,J
    def corrected(self,params,u):
        G,J=self.velocities(params,u);res=self.integrate(G,J)
        g=G-res[None,:,:]*self.psi[:,None,None];j=J-res[None,:,:]*self.psip[:,None,None]
        V=self.V+g;A=self.Vs+j;spd=norm(V);T=V/np.maximum(spd[...,None],1.e-10)
        cur=norm(A-T*np.sum(T*A,axis=2,keepdims=True))/np.maximum(spd**2,1.e-20)
        ratio=cur/self.cap
        # With exact g the space curvature of a registered meridian is at most
        # sqrt(kappa_g^2+tau^-2). This proposal also retains the actual sampled radial strain.
        d=np.concatenate((.7*np.maximum(0.,ratio-.94),
                          .33*(spd/self.m[:,:,0]-1.),5*res.T,
                          .025*u.T),axis=0).T
        return g,j,res,ratio,d

    def turn_step(self,params,primary):
        u=np.column_stack((primary,np.zeros((len(primary),6))))
        g,j,r,k,c=self.corrected(params,u);start=np.max(k,axis=0)
        before=np.linalg.norm(c,axis=1)
        # Nine per-angle directions are projected against three endpoint displacement moments.
        diff=[];dm=[];h=2.e-5
        for i in range(9):
            e=np.zeros(9);e[i]=h
            _,_,m,_,z=self.corrected(params,u+e)
            diff.append((z-c)/h);dm.append((m-r)/h)
        J=np.stack(diff,axis=-1);M=np.stack(dm,axis=-1)
        G=M@M.swapaxes(1,2)+1.e-8*np.eye(3)
        N=np.eye(9)[None]-M.swapaxes(1,2)@np.linalg.solve(G,M)
        A=J@N;At=A.swapaxes(1,2)
        dy=np.linalg.solve(At@A+.03*np.eye(9),-At@c[...,None])
        du=(N@dy)[:,:,0];du*=np.minimum(1.,.2/np.maximum(norm(du),1.e-15))[:,None]
        bu=u.copy();best=before.copy()
        for f in (1.,.45,.15):
            v=u+f*du
            # The normalization denominator is bounded below by .06 at every raw angle-node.
            v*=np.minimum(1.,.94/np.maximum(np.sum(norm(v.reshape(len(v),3,3)),axis=1),1.e-15))[:,None]
            _,_,rr,_,d=self.corrected(params,v);score=norm(d)
            ok=(score<best)&(norm(rr)<=norm(r)+.0015)
            bu[ok]=v[ok];best[ok]=score[ok]
        g,j,res,ratio,_=self.corrected(params,bu)
        return g,j,res,dict(geodesic_turn_ratio_before=float(start.max()),
            geodesic_turn_ratio_after=float(ratio.max()),angles_with_curvature_change=int(np.count_nonzero(best<before)),
            largest_moment_shape_update=float(norm(bu-u).max()))

    def solve(self,params,initial=None):
        P=self.nang;u=np.zeros((P,3)) if initial is None else initial.copy()
        for it in range(12):
            G,J=self.velocities(params,u);res=self.integrate(G,J);score=norm(res)
            if score.max()<2.e-9:break
            jac=[]
            for k in range(3):
                ez=np.zeros(3);ez[k]=2.e-5
                G1,J1=self.velocities(params,u+ez);G2,J2=self.velocities(params,u-ez)
                jac.append((self.integrate(G1,J1)-self.integrate(G2,J2))/(2*ez[k]))
            A=np.stack(jac,axis=-1)
            # A is the actual derivative of the cubic-Hermite-integrated endpoint moment.
            reg=1.e-8*np.eye(3)[None];du=np.linalg.solve(A.swapaxes(1,2)@A+reg,(-A.swapaxes(1,2)@res[...,None]))[:,:,0]
            du*=np.minimum(1.,.20/np.maximum(1.e-15,norm(du)))[:,None]
            best=score.copy();bu=u.copy()
            for k in (1,.5,.2):
                test=u+k*du;test*=np.minimum(1.,.89/np.maximum(1.e-15,norm(test)))[:,None]
                H,K=self.velocities(params,test);err=norm(self.integrate(H,K));ok=err<best
                best[ok]=err[ok];bu[ok]=test[ok]
            if np.max(norm(bu-u))<1.e-8:break
            u=bu
        G,J,res,turns=self.turn_step(params,u)
        # The correction already integrates to zero on this same cubic velocity primitive.
        return G,J,dict(turn=turns,
            ambient_inverse_error=self.ambient_inverse_error,angular_labels=P,iterations=it+1,multiplier_norm=float(norm(u).max()),
            worst_unclosed_displacement=float(norm(res).max()),worst_angle=float(self.p[np.argmax(norm(res))]),
            endpoint_moments=res.tolist(),solved_angles=int(np.count_nonzero(norm(res)<2.e-9))),u

class Displacement:
    def __init__(self,table,params,amplitude=1.,warm=None):
        G,J,self.meta,self.multipliers=table.solve(params,warm);self.lo=table.lo;self.hi=table.hi;self.n=table.nang
        coeff=np.fft.rfft(G,axis=1)*amplitude/self.n;dc=np.fft.rfft(J,axis=1)*amplitude/self.n
        self.F=CubicHermiteSpline(table.s,coeff,dc,axis=0).antiderivative()
        self.A=self.F(self.lo);self.res=self.F(self.hi)-self.A
        self.meta['closure_roundoff']=float(np.sum(abs(self.res)))
    def six(self,s,p):
        return self.all_jets(np.asarray(s),np.asarray(p),False)
    def paired(self,s,p):
        shape=np.shape(s)
        return self.all_jets(np.asarray(s).ravel(),np.broadcast_to(p,shape).ravel(),True).reshape(shape+(6,3))
    def all_jets(self,s,p,paired):
        L=self.hi-self.lo;x=np.clip(s,self.lo,self.hi);a,b,c=S((x-self.lo)/L)
        V=self.F(x)-self.A-a[:,None,None]*self.res
        D=self.F(x,1)-b[:,None,None]*self.res/L
        H=self.F(x,2)-c[:,None,None]*self.res/L**2
        K=np.arange(self.n//2+1);Q=np.exp(1j*K[:,None]*p)
        w=np.full(len(K),2.);w[0]=1.
        if self.n%2==0:w[-1]=1.
        def f(A,k):
            if paired:return np.einsum('skj,ks,k->sj',A,Q,(1j*K)**k*w,optimize=True).real
            return np.einsum('skj,kp,k->spj',A,Q,(1j*K)**k*w,optimize=True).real
        Y=np.stack((f(V,0),f(D,0),f(V,1),f(H,0),f(D,1),f(V,2)),axis=-2)
        Y[(s<=self.lo)|(s>=self.hi)]=0.
        return Y
