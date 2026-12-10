"""A whole embedded reference movie from the actually attained waist to the full marked waist."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from r940_transport_the_macro_waist_at_a_depth_dependent_time_on_the_attained_full_world_with_both_actual_partial_derivatives import cap_slice,support_modes,jet,times,raw,normalized
from r940_reconstruct_one_periodic_cartesian_cap_from_the_squared_radius_frame_and_exchange_all_new_physical_curvature_feet import cutoff

TAU=2*np.pi

def compose_scalar(a,b,c,Q):
    f,y,u,yy,yu,uu=Q.T
    return jet(a,b*y,b*u,b*yy+c*y*y,b*yu+c*y*u,b*uu+c*u*u)

def complex_log(X):
    a=X[:,0];d=X[:,1:3]/a[:,None]
    return np.column_stack((np.log(abs(a))+1j*np.angle(a),d,X[:,3]/a-d[:,0]**2,
                            X[:,4]/a-d[:,0]*d[:,1],X[:,5]/a-d[:,1]**2))

def complex_exp(Z):
    a=np.exp(Z[:,0]);d=Z[:,1:3]
    return a[:,None]*np.column_stack((np.ones(len(a)),d,Z[:,3]+d[:,0]**2,
                                        Z[:,4]+d[:,0]*d[:,1],Z[:,5]+d[:,1]**2))

class MarkedWaist:
    def __init__(self,W):
        self.W=W;self.M=W.M;self.p=self.M.S.p
        self.x=self.M.F.offset+(self.M.end+W.q-self.M.q-self.M.F.anchor)*self.M.F.speed
        if self.M.offset!=0:raise ValueError('this definition requires the actual admitted zero parallel offset')
        W0=self.p.waist
        f,coef=support_modes(self.x);delta2=W0.d**2
        if delta2<=0:raise ValueError('singular terminal ellipse')
        aa=delta2/max(1.,delta2)**1.5;bb=delta2/min(1.,delta2)**1.5
        low=W0.R+min(W0.a*aa,W0.a*bb)+min(W0.b*aa,W0.b*bb)
        correction=np.sum(abs((1-f*f)*coef))
        self.convex_data=dict(source_q=float(W.q),source_fourier_radius_absolute_sum=float(correction),
                              final_radius_lower_unscaled=float(low),
                              start_radius_lower_discarding_the_positive_initial_radius=float(W.q*low-correction))
        self.grid=TAU*np.arange(513)/512
        A=self.rim(self.grid,0.);B=self.rim(self.grid,1.)
        actual_y=np.zeros(512);_,true_X,weights=W.world(actual_y,self.grid[:-1])
        true_X=raw(weights,true_X)[:,:,[0,1]];true_xy=true_X[:,:,0]+1j*true_X[:,:,1]
        self.endpoint_jet_error=float(abs(true_xy[:,[0,2,5]]-A[:-1]).max())
        if self.endpoint_jet_error>2e-8:raise ValueError(('saved waist changed',self.endpoint_jet_error))
        phase=np.unwrap(np.angle(A[:,0]));self.alpha0=phase[0]
        if min(np.diff(phase))<=0 or abs(phase[-1]-phase[0]-TAU)>3e-10:raise ValueError('source polar ray does not have degree one')
        self.inverse=PchipInterpolator(phase,self.grid)
        def inscribed(C):
            x,y=C[0,0],C[128,0]
            return abs((x.conjugate()*y).imag)/max(abs(x+y),abs(x-y))
        self.lo=min(inscribed(A),inscribed(B))
        if self.lo<=0:raise ValueError('the four true marks do not span the waist plane')
        # Every waist contains the disk of radius lo: convexity at the two ends and linear support interpolation.
        # The true initial waist is centrally symmetric and has diameter below 2.063.
        # Cauchy's planar perimeter bound gives L<=pi*2.063; every equal-length convex waist satisfies |G|<=L/4<2.
        self.cutr=self.lo*.7
        self.width=4.+2.*np.log(2./self.lo)
        self.floor=self.cutr*np.exp(-self.width)
        self.cached=None
    def rim(self,u,s,with_angle=False):
        u=np.asarray(u)%TAU;p=self.p;gamma=[p.w.curve(u,i)*p.scale[0] for i in range(3)]
        G=np.zeros((len(u),6,3))
        for z,idx in zip(gamma,(0,2,5)):G[:,idx,0]=z.real;G[:,idx,1]=z.imag
        par=jet(np.full(len(u),self.W.q+s*(1-self.W.q)),0.,0.,0.,0.,0.)
        # Convex interpolation of the two support functions is parametrized by the unchanged true arclength.
        X,th=cap_slice(p,G,u,par,offset_modes=support_modes((1-s)*self.x),return_normal_angle=True)
        C=(X[:,:,0]+1j*X[:,:,1])[:,[0,2,5]]
        polar_offset=np.angle(C[:,0]*np.exp(-1j*th))
        if max(abs(polar_offset))>=np.pi/2:raise ValueError('the waist does not surround its center')
        return (C,th+polar_offset) if with_angle else C
    def base(self,alpha):
        phi=self.alpha0+(alpha-self.alpha0)%TAU
        t=self.inverse(phi)
        for _ in range(3):
            g=self.rim(t,0.);a=(g[:,1]/g[:,0]).imag
            if np.min(a)<=0:raise ValueError('nonpositive polar orientation')
            t-=np.angle(g[:,0]*np.exp(-1j*phi))/a
        g,phi0=self.rim(t,0.,True);v=g[:,1]/g[:,0];vv=g[:,2]/g[:,0]-v*v
        if max(abs(np.angle(g[:,0]*np.exp(-1j*phi))))>5e-12:raise ArithmeticError('polar inverse')
        return t,g,v,vv,phi0
    def map(self,X,w,s):
        if s==0:return X
        if self.cached is None or self.cached[0] is not X:
            A=raw(w,X);C=A[:,:,0]+1j*A[:,:,1]
            i=np.flatnonzero(abs(C[:,0])>self.floor)
            if not len(i):return X
            z=complex_log(C[i]);L,alpha=z.real,z.imag
            self.cached=(X,A,C,i,L,alpha,self.base(alpha[:,0]))
        _,A,C,i,L,alpha,(t,g,v,vv,phi0)=self.cached
        G,phis=self.rim(t,s,True)
        b=G[:,1]/G[:,0];bb=G[:,2]/G[:,0]-b*b
        k=np.log(abs(G[:,0]/g[:,0]));delta=phis-phi0
        av=v.imag;avv=vv.imag
        d=(b-v)/av;dd=(bb-vv-(b-v)*avv/av)/av**2
        K=compose_scalar(k,d.real,dd.real,alpha);angle=compose_scalar(delta,d.imag,dd.imag,alpha)
        L0=np.log(self.floor);L1=np.log(self.cutr)
        f,dy,dyy=cutoff(L[:,0],L0,L1)
        if np.min(1+dy*k)<=0 or np.min(b.imag/av)<=0:raise ValueError('nonpositive triangular map')
        Lp=L+times(compose_scalar(f,dy,dyy,L),K)
        f,dy,dyy=cutoff(Lp[:,0],L0,L1)
        out=complex_exp(Lp+1j*(alpha+times(compose_scalar(f,dy,dyy,Lp),angle)))
        if min(abs(g[:,0]).min(),abs(G[:,0]).min())<self.cutr:raise ValueError('cutoff reaches the actual marked waist')
        D=np.zeros_like(A);D[i,:,0]=(out-C[i]).real;D[i,:,1]=(out-C[i]).imag
        return X+normalized(w,D)
