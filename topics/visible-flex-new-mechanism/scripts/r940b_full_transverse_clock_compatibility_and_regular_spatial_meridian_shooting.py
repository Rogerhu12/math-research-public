"""Construct a full spatial meridian request from a positive clock, a three-dimensional tangent map and its transverse derivative."""
from math import comb
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from r940b_moment_preserving_speed_changes_and_transverse_material_strains import primitive,angular
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def unit(V):
    length=np.linalg.norm(V,axis=-1)
    if np.min(length)<1.e-9 or not np.isfinite(length).all():raise ArithmeticError('a sampled direction is unresolved')
    return V/length[...,None],length


def unit_derivative(U,length,Q):
    return (Q-U*np.sum(U*Q,axis=-1,keepdims=True))/length[...,None]


def target(data):
    X=data.X.reshape(*data.shape,6,3);T,a=unit(X[:,:,1])
    c=np.sum(X[:,:,2]*T,axis=-1);U,b=unit(X[:,:,2]-c[...,None]*T)
    ap=np.sum(X[:,:,4]*T,axis=-1)
    A=np.sum(X[:,:,3]*U,axis=-1)/a
    bs=np.sum(X[:,:,4]*U,axis=-1)-c*A
    return a,c,b,ap,A,bs


class Profiles:
    def __init__(self,p):
        self.p=p;self.radial=3;self.modes=3
        self.n=self.radial*self.modes;self.left=.035;self.width=.93
        self.ang=np.stack([np.ones_like(p),np.cos(p),np.sin(p)],axis=1)
        self.der=np.stack([np.zeros_like(p),-np.sin(p),np.cos(p)],axis=1)
        limits=[]
        for j in range(self.radial):
            a=j+3;b=5-j;n=a+b
            z=(a+np.array([-1.,1.])*np.sqrt(a*b/(n-1)))/n
            f=4.*comb(n,a)*z**(a-1)*(1.-z)**(b-1)*(a-n*z)/self.width
            limits.extend([1.000001*max(abs(f))]*self.modes)
        self.rate_bounds=np.array(limits)
    def fields(self,u):
        z=np.clip((u-self.left)/self.width,0.,1.)
        r=[];du=[]
        for j in range(self.radial):
            a=j+3;b=5-j;n=a+b;f=4.*comb(n,a)
            r.append(f*z**a*(1.-z)**b);du.append(f*z**(a-1)*(1.-z)**(b-1)*(a-n*z)/self.width)
        f=np.stack(r,axis=-1);v=np.stack(du,axis=-1)
        def lift(a,b):return (a[:,:,:,None]*b[None,:,None,:]).reshape(*u.shape,self.n)
        return lift(f,self.ang),lift(v,self.ang),lift(f,self.der)


class Indicatrix:
    """The same spatial cubic/Fourier interpolant supplies T and its two first derivatives."""
    def __init__(self,s,guide):
        self.s=s;self.count=guide.shape[1]
        spline=CubicSpline(s,guide,axis=0)
        self.c=spline.c
        a=np.fft.rfft(self.c,axis=2);m=np.arange(a.shape[2],dtype=float)
        if self.count%2==0:m[-1]=0.
        self.cp=np.fft.irfft(a*(1j*m)[None,None,:,None],n=self.count,axis=2)
    def read(self,u):
        j=np.clip(np.searchsorted(self.s,u,side='right')-1,0,len(self.s)-2);col=np.arange(self.count)[None,:]
        h=(u-self.s[j])[...,None];c=self.c[:,j,col];p=self.cp[:,j,col]
        z=((c[0]*h+c[1])*h+c[2])*h+c[3]
        du=(3*c[0]*h+2*c[1])*h+c[2];dp=((p[0]*h+p[1])*h+p[2])*h+p[3]
        U,size=unit(z)
        return U,unit_derivative(U,size,du),unit_derivative(U,size,dp)


def rotate(V,T):
    q=np.sum(V*V,axis=-1,keepdims=True);c=np.sum(V*T,axis=-1,keepdims=True)
    return ((1.-q)*T+2.*V*c+2.*np.cross(V,T))/(1.+q)


def rotation_variation(V,W,T,Y):
    q=np.sum(V*V,axis=-1,keepdims=True);c=np.sum(V*T,axis=-1,keepdims=True)
    return 2.*(-np.sum(V*W,axis=-1,keepdims=True)*(T+Y)+W*c+V*np.sum(W*T,axis=-1,keepdims=True)+np.cross(W,T))/(1.+q)


class Compatibility:
    def __init__(self,data,time,pose,radius,allow_tangent):
        self.s=data.u;self.p=data.p;self.radius=radius;self.free=data.free
        self.target=target(data);self.profile=Profiles(data.p);self.n=self.profile.n
        self.ss=np.broadcast_to(self.s[:,None],data.shape)
        self.F,self.Fs,self.Fp=self.profile.fields(self.ss);self.weights=np.sqrt(data.q[:,None]/len(self.p))
        self.raw=data.model.mantle(data.X,data.cap,time,pose).reshape(*data.shape,6,3)
        self.guide=data.T[time]
        t0=unit(self.raw[:,:,1])[0];t1=unit(self.guide[:,:,1])[0]
        self.tangent=Indicatrix(self.s,unit(t0+(t1-t0)*self.free[:,None,None])[0])
        self.allow_tangent=allow_tangent
    def turning_start(self):
        # Choose a clock from the accumulated spatial turning angle and the intrinsic lower and upper rates on a meridian.
        a,c,b,ap,A,bs=self.target
        _,Tu,_=self.tangent.read(self.ss);speed=np.linalg.norm(Tu,axis=-1)
        original=primitive(self.s,speed)
        low=primitive(self.s,abs(A));high=primitive(self.s,np.hypot(A,a/self.radius))
        width=high[-1]-low[-1];lam=(original[-1]-low[-1])/np.maximum(1.e-13,width)
        values=low+(high-low)*np.clip(lam,0.,1.)
        guess=self.ss.copy();usable=[]
        for j in range(len(self.p)):
            if width[j]<=1.e-12 or min(np.diff(original[:,j]))<=1.e-9 or not 0.<lam[j]<1.:continue
            guess[:,j]=np.interp(values[:,j],original[:,j],self.s);usable.append(j)
        M=self.F.reshape(-1,self.n);direct=np.linalg.lstsq(M,(guess-self.ss).ravel(),rcond=2.e-13)[0]
        size=self.profile.rate_bounds@abs(direct)
        direct*=min(1.,.68/max(size,1.e-12))
        # The small smoothing in evaluate makes this inverse a seed, not a claim of exact interpolation.
        raw=direct/max(.20,.88-self.profile.rate_bounds@abs(direct))
        raw=np.clip(raw,-1.,1.)
        info=dict(turn_integrals=original[-1],intrinsic_lower=low[-1],curvature_upper=high[-1],
            independently_resolved_positive_clocks=len(usable),bearings=usable,strict_rate_window_on_every_bearing=len(usable)==len(self.p),
            sampled_quadrature_only=True)
        return raw,info

    def directions_at(self,coef,u):
        T,Tu,Tp=self.tangent.read(u)
        if self.allow_tangent:
            F,Fu,Fp=self.profile.fields(u);co=coef[self.n:].reshape(self.n,3)
            w=F@co;wu=Fu@co;wp=Fp@co;y=rotate(w,T)
            Tu=rotate(w,Tu)+rotation_variation(w,wu,T,y)
            Tp=rotate(w,Tp)+rotation_variation(w,wp,T,y);T=y
        return T,Tu,Tp

    def evaluate(self,coef):
        a,c,b,ap,A,bs=self.target;f=self.profile;n=self.n
        control=coef[:n]
        # Bernstein derivative extrema occur at the two roots of the second derivative. The trigonometric factors have norm at most one.
        q=.88*control/(1.+f.rate_bounds@np.sqrt(1.e-14+control**2))
        u=self.ss+self.F@q;v=1.+self.Fs@q;up=self.Fp@q
        if np.min(v)<=0.:raise ArithmeticError('the finite clock lost monotonicity')
        T,Tu,Tp=self.directions_at(coef,u)
        du=a[...,None]*T;xp=ap[...,None]*T+a[...,None]*(Tu*up[...,None]+Tp)
        Y=self.raw[0,:,0]+primitive(self.s,du)
        P=self.raw[0,:,2]+primitive(self.s,xp)
        actual_c=np.sum(P*T,axis=-1)
        transverse=P-actual_c[...,None]*T
        un=np.linalg.norm(transverse,axis=-1)
        U=transverse/np.maximum(1.e-10,un)[...,None]
        gamma=np.sum(Tu*U,axis=-1);tp=np.sum(Tp*U,axis=-1)
        Us=CubicSpline(self.s,U,axis=0)(self.s,1)
        d=a*up-c*v
        R=(-b*A)[...,None]*T+d[...,None]*Tu+a[...,None]*Tp-bs[...,None]*U-b[...,None]*Us
        scale=np.maximum(b,.035*np.max(b));r1=(actual_c-c)/scale;r2=(un-b)/scale
        r3=v*gamma-A;r4=(gamma*d+a*tp-bs)/scale
        kn=np.sum(np.cross(T,U)*Tu,axis=-1)*v/a
        maxrate=np.sqrt(A*A+(a/self.radius)**2)
        exact_needed=np.maximum(0.,np.linalg.norm(Tu,axis=-1)*v-maxrate)
        length=max(1.e-9,np.mean(primitive(self.s,a)[-1]))
        terminal=(Y[-1]-self.raw[-1,:,0])/length
        # R is a numerical derivative model on these common nodes. It is not an interval bound on the continuous residual.
        rows=[(r1*self.weights).ravel(),(r2*self.weights).ravel(),(.16*r3*self.weights).ravel(),
              (.09*r4*self.weights).ravel(),(.10*R*self.weights[...,None]/scale[...,None]).ravel(),
              (.45*exact_needed*self.weights).ravel(),(3.5*terminal/np.sqrt(len(self.p))).ravel(),.009*coef]
        obj=np.concatenate(rows)
        info=dict(rms_objective=float(np.linalg.norm(obj)),minimum_clock_rate=float(np.min(v)),
            relative_mixed_target_error=float(np.max(abs(r1))),relative_transverse_speed_error=float(np.max(abs(r2))),
            maximum_radial_frame_equation_error=float(np.max(abs(r3))),maximum_transverse_clock_equation_error=float(np.max(abs(r4))),
            rate_budget_excess=float(np.max(exact_needed)),minimum_projected_transverse_speed=float(un.min()),
            maximum_end_position_error=float(np.max(np.linalg.norm(Y[-1]-self.raw[-1,:,0],axis=-1))),
            model_normal_curvature_ratio=float(np.max(abs(kn))*self.radius),
            integrated_nodal_vector_residual_over_b=float(np.max(primitive(self.s,np.linalg.norm(R,axis=-1))/scale)),
            clock_coefficients=q,rotation_coefficients=coef[n:].reshape(-1,3))
        return obj,(Y,du,P),info


@measured('B1_direct_regular_and_singular_indicatrix_clock_compatibility_and_optional_full_spatial_tangent_rotation')
def fit_one_time(data,time,pose,radius,allow_tangent):
    k=Compatibility(data,time,pose,radius,allow_tangent)
    x=np.zeros(k.n*(4 if allow_tangent else 1));old,initial,meta=k.evaluate(x)
    from r940b_two_sided_normal_curvature_speed_windows_and_four_spatial_moments import boxed_start
    start,tm=k.turning_start()
    other=x.copy();other[:k.n]=start
    sb=k.raw[:,:,0]+k.free[:,None,None]*(k.guide[:,:,0]-k.raw[:,:,0])
    box,_,_,boxlog=boxed_start(k,sb,radius)
    B=k.F.reshape(-1,k.n);b=np.linalg.lstsq(B,(box-k.ss).ravel(),rcond=2.e-13)[0]
    b*=min(1.,.68/max(1.e-12,k.profile.rate_bounds@abs(b)))
    box_start=x.copy();box_start[:k.n]=np.clip(b/max(.2,.88-k.profile.rate_bounds@abs(b)),-1.,1.)
    other=min((x,other,box_start),key=lambda v:np.linalg.norm(k.evaluate(v)[0]))
    def fun(v):return k.evaluate(v)[0]
    result=least_squares(fun,other,bounds=(-np.full(len(x),1.15),np.full(len(x),1.15)),max_nfev=19,
                         x_scale='jac',ftol=4.e-6,gtol=3.e-6,xtol=3.e-6)
    new,jets,m=k.evaluate(result.x)
    best=result.x
    if np.linalg.norm(new)>=np.linalg.norm(old):jets=initial;m=meta;best=x
    from r940b_transverse_geodesic_clock_transport_at_both_compatible_normal_branches import improve_geodesic_clock
    transverse_coefficients,geodesic=improve_geodesic_clock(k,best,jets)
    if geodesic.get('gain',0.)>0.:
        best=transverse_coefficients
        _,jets,m=k.evaluate(best)
    jets,shoot=radial_shoot(k,best,jets,m)
    return jets,dict(initial=meta,selected=m,turning_clock_start=tm,boxed_speed_moments=boxlog,geodesic_clock=geodesic,
        radial_shoot=shoot,allow_tangent=allow_tangent,nfev=int(result.nfev),
        preliminary_nodes=list(k.ss.shape),numerical_model_only=True,uniform_three_Gram_curvature_or_end_matching_verified=False)


def radial_shoot(k,coef,jets,meta):
    """Shoot each regular bearing through adjacent radial cells. The implicit full-annulus solution fills every failed chart."""
    source,dsource,psource=(z.copy() for z in jets);Y=source.copy();Ys=dsource.copy();P=psource.copy()
    a,c,b,ap,A,bs=k.target;u0=k.ss+k.F@np.asarray(meta['clock_coefficients']);T0,Tu,Tp=k.directions_at(coef,u0)
    perp=P-T0*np.sum(T0*P,axis=2,keepdims=True)
    old_U=perp/np.maximum(1.e-14,np.linalg.norm(perp,axis=2))[...,None]
    coef_target=CubicSpline(k.s,np.stack((a,c,b,A,bs),axis=2),axis=0)
    u=u0[0].copy();U=old_U[0].copy();pos=Y[0].copy()
    restored_u=u0.copy();keep=np.zeros_like(u0,bool);wants=np.zeros_like(u0)
    total=0;maximum_frame=0.
    def rhs(s,u,U):
        af,cf,bf,Af,bsf=coef_target(s).T
        # Invalid exploratory RK stages never evaluate an extrapolated tangent outside the physical parameter interval.
        g,g1,g2=(q[0] for q in k.directions_at(coef,np.clip(u,0.,1.)[None,:]))
        h=np.sum(g1*U,axis=1)
        ok=(u>=0.)&(u<=1.)&(bf>1.e-6)&(abs(h)>.035*np.linalg.norm(g1,axis=1)+1.e-6)
        den=np.where(ok,h,1.);v=Af/den;d=(bsf-af*np.sum(g2*U,axis=1))/den
        ok&=(v>.08)&(v<5.)&(v*np.linalg.norm(g1,axis=1)<1.35*np.hypot(Af,af/k.radius)+1.e-6)
        du=(af[:,None]*g2+d[:,None]*g1-bsf[:,None]*U)/np.maximum(bf,1.e-6)[:,None]-Af[:,None]*g
        return v,du,af[:,None]*g,ok,(cf*v+d)/af
    for i,step in enumerate(np.diff(k.s)):
        s=k.s[i];v1,q1,x1,f1,_=rhs(s,u,U)
        # Replace invalid intermediate increments by harmless finite values. Such rows return to the implicit field below.
        def stage(frac,du,dU):
            return rhs(s+frac*step,u+frac*step*np.clip(du,-10.,10.),U+frac*step*np.clip(dU,-40.,40.))
        v2,q2,x2,f2,_=stage(.5,v1,q1);v3,q3,x3,f3,_=stage(.5,v2,q2);v4,q4,x4,f4,_=stage(1.,v3,q3)
        un=u+step*(v1+2*v2+2*v3+v4)/6.;V=U+step*(q1+2*q2+2*q3+q4)/6.
        xn=pos+step*(x1+2*x2+2*x3+x4)/6.;j=i+1
        t,_,_=k.directions_at(coef,np.clip(un,0.,1.)[None,:]);t=t[0]
        defect=np.maximum(abs(np.sum(t*V,axis=1)),abs(np.linalg.norm(V,axis=1)-1.))
        V-=t*np.sum(t*V,axis=1,keepdims=True);V/=np.maximum(1.e-14,np.linalg.norm(V,axis=1))[:,None]
        _,_,_,fe,want=rhs(k.s[j],un,V)
        ok=f1&f2&f3&f4&fe&(defect<.015)&(abs(un-u0[j])<.20)&(k.free[j]>.98)
        # One periodic smooth physical field is fitted to these requests after integration.
        u=np.where(ok,un,u0[j]);U=np.where(ok[:,None],V,old_U[j]);pos=np.where(ok[:,None],xn,source[j])
        restored_u[j]=u;keep[j]=ok;wants[j]=want
        Y[j]=pos;Ys[j]=np.where(ok[:,None],a[j,:,None]*t,dsource[j])
        P[j]=np.where(ok[:,None],c[j,:,None]*t+b[j,:,None]*V,psource[j])
        total+=int(ok.sum())
        if np.any(ok):maximum_frame=max(maximum_frame,float(np.max(defect[ok])))
    transverse=angular(restored_u)-wants
    report=dict(radial_steps_attempted=int(np.prod(u0.shape)-len(u)),regular_steps_used=total,
        largest_before_projection_frame_error=maximum_frame,largest_regular_transverse_clock_residual=float(np.max(abs(transverse[keep]))) if total else None,
        complete_bearing_count=int(np.sum(np.all(keep[k.free>.98],axis=0))) if np.any(k.free>.98) else 0,
        gamma_zero_and_unresolved_regions_retained_from_implicit_fit=True,
        direct_angular_displacement_disagreement_on_full_node_set=float(np.max(np.linalg.norm(angular(Y)-P,axis=2))))
    return (Y,Ys,P),report
