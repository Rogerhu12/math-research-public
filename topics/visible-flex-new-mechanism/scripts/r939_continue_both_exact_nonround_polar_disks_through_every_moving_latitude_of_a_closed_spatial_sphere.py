"""Two genuinely varying isometric polar disks, with their changes carried into the complete moving bridge."""
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.special import ellipeinc,ellipkinc

import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as caps
import r939_solve_the_mean_free_center_velocities_of_the_nonplanar_material_latitudes_and_integrate_the_actual_enclosed_volumes as center

f=center.f
b=f.b
TAU=2*np.pi


def smooth(x):
    z=np.clip(x,0,1)
    return z**3*(10+z*(-15+6*z)),30*z**2*(1-z)**2,60*z*(1-z)*(1-2*z)


def angular_derivative(y):
    k=np.fft.fftfreq(y.shape[1],1/y.shape[1])
    return np.fft.ifft(np.fft.fft(y,axis=1)*(1j*k)[None,:,None],axis=1).real


def anchored_primitive(y):
    k=np.fft.fftfreq(y.shape[1],1/y.shape[1]);v=np.zeros_like(k,complex)
    v[k!=0]=1/(1j*k[k!=0])
    h=np.fft.ifft(np.fft.fft(y,axis=1)*v[None,:],axis=1).real
    return h-h[:,:1]


def interpolation_weights(angle,n):
    if n%2!=1:raise ValueError('An odd angular layout is required')
    nodes=TAU*np.arange(n)/n
    z=(angle[...,None]-nodes+np.pi)%TAU-np.pi
    return np.sinc(n*z/TAU)/np.sinc(z/TAU)


def apply_weights(weights,values):
    return np.einsum('suv,sv...->su...',weights,values,optimize=True)


def radial_product(fac,first,second,j):
    x,s,u,ss,su,uu=j
    a,b,c=[v[:,None,None] for v in (fac,first,second)]
    return np.array([a*x,b*x+a*s,a*u,c*x+2*b*s+a*ss,b*u+a*su,a*uu])


def spindle_six(S,h,theta,u):
    """Evaluate the real incomplete elliptic integral on either side of h=1."""
    if h<=1:
        return caps.cap_six(S,h,0.,theta,u)
    # Reciprocal-parameter form keeps both quadrature functions inside their real domain.
    a=caps.Jet(np.zeros_like(u)+theta,-1/S);v=caps.Jet(u,0,1)
    ca,sa=a.cos(),a.sin();eta=(sa*v.cos()).asin();phi=(sa*v.sin()/ca).atan()/h
    sn,cs=np.sin(eta.a[0]),np.cos(eta.a[0]);den=np.sqrt(1-h*h*sn*sn)
    beta=np.arcsin(h*sn)
    value=h*ellipeinc(beta,1/h**2)+(1/h-h)*ellipkinc(beta,1/h**2)
    q=eta.chain(value,den,-h*h*sn*cs/den)
    return np.stack([(S*q).a,(S*h*eta.cos()*phi.sin()).a,(S*h*(eta.cos()*phi.cos()-1.)).a],axis=-1)


def polar_difference(s,angles,side,h,yaw):
    # The old rounded receiver agrees with a sphere of radius S near the pole.
    # After the exact patch the source spherical angle levels off at 1.16; it never reaches pi/2.
    S=b.A/b.el.CAP_RAD
    _,r,_,rp,_,rpp=b.shape(s)
    d=(b.POLE-side*s)/S;dt=-side/S
    z=np.clip((d-.76)/.8,0,1);w,dw,ddw=smooth(z)
    ant=z**4*(2.5-3*z+z*z)
    theta=np.where(d<.76,d,np.where(d>1.56,1.16,.76+.8*(z-ant)))
    theta_s=(1-w)*dt;theta_ss=-dw*dt**2/.8
    ca,sa=np.cos(theta),np.sin(theta)
    r0=S*sa;d0=S*ca*theta_s;dd0=S*(-sa*theta_s**2+ca*theta_ss)
    fact=np.ones_like(s);first=np.zeros_like(s);second=np.zeros_like(s)
    ext=d>.71
    fact[ext]=r[ext]/r0[ext]
    first[ext]=(rp[ext]-fact[ext]*d0[ext])/r0[ext]
    second[ext]=(rpp[ext]-2*first[ext]*d0[ext]-fact[ext]*dd0[ext])/r0[ext]
    # Overlap across the full central region. Each cap's own change has unit weight on its complete pole disk.
    width=.85*b.CUT
    mix,md,mdd=smooth((side*s+width)/(2*width))
    md*=side/(2*width);mdd/=4*width**2
    aa=mix*fact;ab=md*fact+mix*first;ac=mdd*fact+2*md*first+mix*second
    u=angles[None,:]-yaw
    j=spindle_six(S,h,theta[:,None],u)-spindle_six(S,1.,theta[:,None],u)
    j[...,2]*=side
    R=np.array([[np.cos(yaw),-np.sin(yaw),0],[np.sin(yaw),np.cos(yaw),0],[0,0,1]])
    j=j@R.T
    # cap_six uses minus the true spherical radial arclength as its first coordinate.
    v=-S*theta_s[:,None,None];a=-S*theta_ss[:,None,None]
    j[3]=v*v*j[3]+a*j[1];j[4]*=v;j[1]*=v
    return radial_product(aa,ab,ac,j)


def change(z,t,s,angles,p,factors):
    s=np.asarray(s);old=f.Station(s,angles,p).read(z,t,True)[1]
    _,v,w,vp,wp,r,rp,rpp=center.velocity(z,t,s,p,True)
    v,w,vp,wp=[x[:,None] for x in (v,w,vp,wp)]
    Q,V,U,A,B,D=old
    qs=V-v-np.cross(w,Q);su=B-np.cross(w,U)
    qss=A-vp-np.cross(w,v)-np.cross(wp,Q)-np.cross(w,np.cross(w,Q))-2*np.cross(w,qs)
    j=np.array([Q,qs,U,qss,su,D])
    for i,side in enumerate([-1,1]):
        h=(1-t)*factors[i,0]+t*factors[i,1]
        j+=polar_difference(s,angles,side,h,factors[i,2])
    Q,qs,U,qss,su,D=j
    d=np.linalg.norm(U,axis=-1);ds=np.sum(su*U,axis=-1)/d
    dss=(np.sum(su*su+U*angular_derivative(qss),axis=-1)-ds**2)/d
    length=d.mean(axis=1);ls=ds.mean(axis=1);lss=dss.mean(axis=1)
    c=r/length;cs=(rp-c*ls)/length;css=(rpp-2*cs*ls-c*lss)/length
    j=radial_product(c,cs,css,j)
    Q,qs,U,qss,su,D=j
    V=v+np.cross(w,Q)+qs;B=np.cross(w,U)+su
    A=vp+np.cross(w,v)+np.cross(wp,Q)+np.cross(w,np.cross(w,Q))+2*np.cross(w,qs)+qss
    # True normalized angular lift is integral of d/mean(d) from zero.
    # The finite computation evaluates the same integral via its periodic primitive.
    rho=d/length[:,None];rho_s=(ds-rho*ls[:,None])/length[:,None]
    rho_ss=(dss-2*rho_s*ls[:,None]-rho*lss[:,None])/length[:,None]
    phi=anchored_primitive(rho-1);phi_s=anchored_primitive(rho_s);phi_ss=anchored_primitive(rho_ss)
    bar=np.mean(np.sum(V*U,axis=-1)/r[:,None]**2-phi_s*rho,axis=1)
    bar_s=np.mean(np.sum(A*U+V*B,axis=-1)/r[:,None]**2-
                   2*rp[:,None]*np.sum(V*U,axis=-1)/r[:,None]**3-phi_ss*rho-phi_s*rho_s,axis=1)
    return np.array([Q,V,U,A,B,D]),(phi,phi_s,phi_ss,rho,rho_s,angular_derivative(rho[...,None])[...,0]),bar,bar_s,r


def registered(z,t,s,u,p,factors,angular_nodes,mean_fraction):
    """Six columns of one chart, including the full second derivative of both angular primitives."""
    angles=TAU*np.arange(angular_nodes)/angular_nodes
    X,phase,bar,bar_s,r=change(z,t,s,angles,p,factors)
    # Integrate the one remaining constant phase in arclength. The exact model uses the continuous primitive.
    gauge=-mean_fraction*cumulative_trapezoid(bar,s,initial=0.)
    gs=-mean_fraction*bar;gss=-mean_fraction*bar_s
    if s[0]>=-b.POLE+.65*b.A/b.el.CAP_RAD:raise ValueError('The gauge must begin inside the common left spherical-coordinate disk')
    level=u[None,:]+gauge[:,None]
    alpha=level.copy()
    phi,phi_s,phi_ss,rho,rs,ru=phase
    for _ in range(5):
        weights=interpolation_weights(alpha,angular_nodes)
        alpha-=(alpha+apply_weights(weights,phi)-level)/apply_weights(weights,rho)
    weights=interpolation_weights(alpha,angular_nodes)
    error=float(np.max(np.abs(alpha+apply_weights(weights,phi)-level)))
    if error>2e-6:raise ValueError(('inverse angular registration',error))
    y=[apply_weights(weights,a) for a in X]
    aa,bb,cc,dd,ee=[apply_weights(weights,q) for q in (phi_s,phi_ss,rho,rs,ru)]
    a=(gs[:,None]-aa)/cc;c=1/cc
    da=(gss[:,None]-bb-2*dd*a-ee*a*a)/cc
    ac=-(dd+ee*a)*c/cc;dc=-ee*c*c/cc
    a,c,da,ac,dc=[q[...,None] for q in (a,c,da,ac,dc)]
    Q,V,U,A,B,D=y
    J=np.array([Q,V+a*U,c*U,A+2*a*B+a*a*D+da*U,c*B+a*c*D+ac*U,c*c*D+dc*U])
    return J,dict(phase_error=error,minimum_ratio=float(rho.min()),
            raw_cap_factors=factors.tolist(),max_scale_error=float(np.max(np.abs(np.linalg.norm(J[2],axis=-1)/r[:,None]-1))),
            integrated_mean_phase=[float(gauge.min()),float(gauge.max())])
