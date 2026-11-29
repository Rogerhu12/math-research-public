"""The explicit two-boundary area map and compact area-preserving corrections for the remaining actual Gram tensor."""
import numpy as np
from fractions import Fraction
from numpy.polynomial import Polynomial, Chebyshev
from harmonic_lip_coordinates import scalar_metric, TAU
from harmonic_lip_material_flow import whiten, symmetric, metric_der, pull_jet
import area_lip_map_jets as jets

class EndMap:
    def __init__(self,p,q):
        self.p=p;self.q=q
        self.maximum_slope=float(np.max(p.m)/np.min(q.m)*q.B/p.B)
        self.width=min(.07,1/(8*self.maximum_slope))
    def kernel(self,y):
        b=self.width;k=3*b
        u=np.minimum(y,1-y);z=np.clip((u-b)/b,0.,1.)
        s=1-z**3*(10-15*z+6*z*z)
        d=-30*z*z*(1-z)**2/b
        dd=-60*z*(1-z)*(1-2*z)/b**2
        primitive=np.where(u<=b,u,np.where(u>=2*b,1.5*b,b*(1+z-2.5*z**4+3*z**5-z**6)))
        primitive=np.where(y<=.5,primitive,k-primitive)
        return (primitive-k*y)/(1-k),(s-k)/(1-k),np.where(y<=.5,d,-d)/(1-k),dd/(1-k)
    def apply(self,y,q):
        v=q[0];psi,u1,u2,u3=self.q.inverse_angle(q)
        f,d,dd,ddd=self.p.angular(psi)
        fp=d*u1;fpp=dd*u1*u1+d*u2
        fppp=ddd*u1**3+3*dd*u1*u2+d*u3
        def quick(h):
            a,b,_,_=self.kernel(h)
            return h+(fp-1)*a,1+(fp-1)*b
        h=jets.increasing(quick,y[0],0.,1.)
        a,b,c,e=self.kernel(h)
        cross=1+(fp-1)*b
        state=jets.implicit((y[0],cross,fpp*a,(fp-1)*c,fpp*b,fppp*a),h,y,q)
        angle=jets.binary((v+(f-v)*b,(f-v)*c,cross,(f-v)*e,(fp-1)*c,fpp*b),state,q)
        return state,angle

class Potentials:
    def __init__(self,radial,angular):
        self.radial=radial;self.angular=angular
        t=Polynomial([0.,1.]);cut=256*t**4*(1-t)**4
        self.polynomials=[]
        for j in range(radial+1):
            c=Chebyshev.basis(j).convert(kind=Polynomial)(2*t-1)*cut
            self.polynomials.append([c.deriv(d)/.8**d for d in range(4)])
        self.freq=np.r_[0,np.arange(1,angular+1),np.arange(1,angular+1)]
        self.shift=np.r_[0.,np.zeros(angular),np.full(angular,-np.pi/2)]
        self.bound=(np.array([2*(16+2*j*j) for j in range(radial+1)])[:,None]*self.freq[None,:]).ravel()
    def columns(self,y,q,i,j):
        u=(y-.1)/.8;inside=(u>0)&(u<1);v=np.clip(u,0.,1.)
        rr=np.column_stack([p[i](v) for p in self.polynomials])*inside[:,None]
        aa=self.freq**j*np.cos(q[:,None]*self.freq+self.shift+j*np.pi/2)
        return (rr[:,:,None]*aa[:,None,:]).reshape(len(y),-1)
    def move(self,c,y,q):
        v=q[0]
        def val(u,i,j):return self.columns(u,v,i,j)@c
        def quick(u):return u+val(u,0,1),1+val(u,1,1)
        h=jets.increasing(quick,y[0],0.,1.)
        d=1+val(h,1,1)
        st=jets.implicit((y[0],d,val(h,0,2),val(h,2,1),val(h,1,2),val(h,0,3)),h,y,q)
        out=jets.binary((v+val(h,1,0),val(h,2,0),d,val(h,3,0),val(h,2,1),val(h,1,2)),st,q)
        return st,out

class Registration:
    def __init__(self,pre,p,q,side,t,sp,level,proxy):
        self.pre=pre;self.p=p;self.q=q;self.piece=1+2*side;self.t=t
        self.end=EndMap(p,q);self.K=Potentials(sp["area_shear_radial_modes"],sp["area_shear_angular_modes"])
        self.moves=[];history=[];self.largest_map_symplectic_error=0.
        v,phi=np.meshgrid(np.linspace(.04,.96,max(9,int(sp["area_shear_fit_radii"]*level))),
                         TAU*np.arange(max(16,int(sp["area_shear_fit_angles"]*level)))/max(16,int(sp["area_shear_fit_angles"]*level)),indexing="ij")
        y,theta=jets.independent(v.ravel(),phi.ravel())
        def read(time,state):
            xy=jets.stack(*state);z=pre(self.piece,xy[0][:,0],xy[0][:,1],time)
            return pull_jet(z,xy)
        ref=read(0.,q.inverse(y,theta))
        g0=scalar_metric(ref);A=np.linalg.inv(np.linalg.cholesky(g0))
        def residual():
            now=read(t,self.cylinder(y,theta));g=scalar_metric(now)
            r=symmetric(whiten(A,g-g0))
            return now,g,r
        ww=np.sqrt(np.sqrt(np.linalg.det(g0)));ww/=np.linalg.norm(ww)
        for cycle in range(sp["area_shear_updates"]):
            j,g,r=residual(); dg=metric_der(j)
            D=lambda i,k:self.K.columns(y[0],theta[0],i,k)
            V=np.stack((-D(0,1),D(1,0)),axis=1)
            dV=np.stack((np.stack((-D(1,1),-D(0,2)),axis=1),
                         np.stack((D(2,0),D(1,1)),axis=1)),axis=1)
            cross=np.einsum("naif,naj->nijf",dV,g)
            design=np.einsum("naij,naf->nijf",dg,V)+cross+cross.swapaxes(1,2)
            L=(symmetric(whiten(A,design))*ww[:,None,None]).reshape(len(j)*3,-1)
            rr=(r*ww[:,None]).ravel()
            lam=sp["area_shear_damping"]
            c=np.linalg.solve(L.T@L+lam*lam*np.eye(L.shape[1]),-L.T@rr)
            c*=sp["area_shear_relaxation"]
            major=float(self.K.bound@abs(c))
            # The coefficients used in this map are one actual array. Reserve half
            # the mixed derivative room even in the largest nonlinear phase.
            c*=.45/(.45+major)
            exact=sum(Fraction.from_float(abs(float(v)))*int(b) for v,b in zip(c,self.K.bound))
            if exact>=Fraction(1,2):raise ArithmeticError("fixed actual generating coefficients exhausted the global twist margin")
            self.moves.append(c)
            history.append(dict(step=cycle,prior_Gram_rms=float(np.linalg.norm(rr)),
                 mixed_derivative_majorant_exact=[str(exact.numerator),str(exact.denominator)],coefficient_norm=float(np.linalg.norm(c))))
        _,_,r=residual()
        self.facts=dict(phase=float(t),proxy=proxy,corrected_final_normalized_Gram_RMS=float(np.linalg.norm(r*ww[:,None])),
              initial_actual_normalized_Gram_RMS=history[0]["prior_Gram_rms"] if history else None,full_shear_updates=history,
              upper_lift_f_prime=self.end.maximum_slope,collar_generator_width=self.end.width,
              equal_proxy_area_total_difference=float(p.B-q.B),actual_density_proxy_uniform_error=None,
              continuous_full_Gram_and_reach_verified=False)
    def cylinder(self,y,q):
        for c in reversed(self.moves):y,q=self.K.move(c,y,q)
        y,q=self.end.apply(y,q)
        return self.p.inverse(y,q)
    def field(self,x,q):
        y,theta=self.q.forward(*jets.independent(x,q))
        state=jets.stack(*self.cylinder(y,theta))
        det=np.linalg.det(state[1])
        if np.min(det)<=0 or not np.all(np.isfinite(det)):raise ArithmeticError("area mapping lost regularity in actual evaluation")
        xy=state[0];j=self.pre(self.piece,xy[:,0],xy[:,1],self.t)
        return pull_jet(j,state)
