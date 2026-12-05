"""Join the two actual donor sections at a common horizontal bearing and retain a single spatial two-jet."""
import numpy as np
import r939_jointly_fit_both_radial_metric_factors_and_three_complete_analytic_waist_bridges_with_a_thickness_compatible_initial_spindle as narrow

G=narrow.G
moving=narrow.moving
PER=2*np.pi


def bearing(W,material):
    h=W[:,:,0]+1j*W[:,:,1]
    if np.min(abs(h[0]))<=1e-10:raise ArithmeticError('Polar bearing reached the axis in the annulus')
    hx=h[1]/h[0];hu=h[2]/h[0]
    value=material+np.angle(h[0]*np.exp(-1j*material))
    return G.Jet(value,hx.imag,hu.imag,(h[3]/h[0]-hx*hx).imag,
                 (h[4]/h[0]-hx*hu).imag,(h[5]/h[0]-hu*hu).imag)


class RegisteredSections:
    def __init__(self,rim,L,S,h,H,alpha,fit):
        self.rim=rim;self.L=L;self.S=S;self.h=h;self.H=H;self.alpha=alpha;self.fit=fit
        self.lower=fit['physical_lower_distance'];self.upper=fit['physical_upper_distance']
        if 2*(self.lower+self.upper)>=L:raise ValueError('Physical collar transition intervals meet')

    def local(self,side,d,u):
        n=len(u);I=G.Jet(u,0.,1.).a
        if side:
            W=G.cap_six(self.S,self.h,self.H,self.alpha+d.a[0]/self.S,u)
            return moving.pulled(W,(-d).a,I)
        A=self.rim.at(u);s=d.a[0,:,None]
        Y=np.stack((A[0,0]+s*(A[1,0]+.5*s*A[2,0]),
                    A[1,0]+s*A[2,0],A[0,1]+s*(A[1,1]+.5*s*A[2,1]),
                    A[2,0],A[1,1]+s*A[2,1],A[0,2]+s*(A[1,2]+.5*s*A[2,2])))
        return moving.pulled(Y,d.a,I)

    def read(self,side,d,target,x,u):
        a=u.copy();lo=target.a[0]-np.pi;hi=target.a[0]+np.pi
        for i in range(33):
            W=self.local(side,d,a);p=bearing(W,a)
            residual=p.a[0]-target.a[0]
            if np.min(p.a[2])<=1.e-8:raise ArithmeticError('A donor azimuth reversed')
            if abs(residual).max()<3e-13:break
            lo=np.where(residual<0,a,lo);hi=np.where(residual>0,a,hi)
            guess=a-residual/p.a[2]
            a=np.where(abs(residual)<1.5e-13,a,np.where((guess>lo)&(guess<hi),guess,(lo+hi)/2))
        else:raise ArithmeticError('Full donor azimuth failed to invert')
        dx=(target.a[1]-p.a[1])/p.a[2];du=target.a[2]/p.a[2]
        xx=(target.a[3]-p.a[3]-2*p.a[4]*dx-p.a[5]*dx*dx)/p.a[2]
        xu=(target.a[4]-p.a[4]*du-p.a[5]*dx*du)/p.a[2]
        uu=(target.a[5]-p.a[5]*du*du)/p.a[2]
        return moving.pulled(W,x.a,G.Jet(a,dx,du,xx,xu,uu).a)

    def field(self,x,u):
        rx=G.Jet(x,1.,0.);s=self.L*rx
        l=narrow.smooth_length(s,self.lower);r=narrow.smooth_length(self.L-s,self.upper)
        v=(s-l+r-self.upper)/(self.L-self.lower-self.upper)
        L=self.local(0,l,u);R=self.local(1,r,u);pl=bearing(L,u);pr=bearing(R,u)
        phi=(1-v)*pl+v*pr
        W0=self.read(0,l,phi,rx,u);W1=self.read(1,r,phi,rx,u)
        W=W0+moving.product(v.a[:,:,None],W1-W0)
        h=W[0,:,:2];wp=W[1:3,:,:2]
        phi_d=(h[:,0]*wp[:,:,1]-h[:,1]*wp[:,:,0])/np.sum(h*h,axis=1)
        jac=W[1,:,2]*phi_d[1]-W[2,:,2]*phi_d[0]
        return W,dict(bearing_jac=jac,lower_angular=pl.a[2],upper_angular=pr.a[2],
                      weight=v.a[0],height_gap=W1[0,:,2]-W0[0,:,2])


class LayeredSurface(narrow.Surface):
    def __init__(self,leg,clock,options,tau,fit):
        super().__init__(leg,clock,options,tau,fit)
        self.layers=[]

    def world(self,q,u,c,linear):
        Y,gate=self.leg.field(q,u)
        width=self.fit['width_at_start']+self.tau*self.fit['width_slope']
        radius=self.R;b=self.basis(q,u,0);kmax=self.sections[2].stop
        for i,coeff in enumerate([*self.layers,c[:kmax]]):
            X=Y
            margin=-sum(moving.product(X[:,:,d],X[:,:,d]) for d in range(3))/(2*radius)
            margin[0]+=radius/2
            slab=-moving.product(X[:,:,1],X[:,:,1])/width**2;slab[0]+=1.
            v=(moving.product(margin,X[:,:,0])/radius,
               moving.product(moving.product(margin,X[:,:,1]),slab)/radius,margin)
            Y=X.copy()
            for d in (0,1,2):Y[:,:,d]+=moving.product(v[d],b@coeff[self.sections[d]])
            if i==len(self.layers):
                Z=[moving.product(a[:,:,None],b) for a in v] if linear else None
        return Y,Z,gate

    def freeze_shape_layer(self,c):
        nu=self.sections[2].stop
        self.layers.append(c[:nu].copy())
        new=c.copy();new[:nu]=0.
        return new
