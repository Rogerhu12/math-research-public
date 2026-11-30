"""Direct ruled continuation of a physical section inside the constant-angle collar."""
import numpy as np


def unit(v):
    size=np.linalg.norm(v,axis=1)
    if float(np.min(size))<=1e-12:
        raise FloatingPointError("Degenerate section or ruling")
    return v/size[:,None]


def diff(v):
    n=len(v)
    k=np.fft.fftfreq(n)*n
    return np.fft.ifft((1j*k)[:,None]*np.fft.fft(v,axis=0),axis=0).real


def propagate(obj,flow,s,y,dy,N,r,mean_height=0.,project_modes=None,with_ruling_rate=False):
    B,B1,B2=flow.basis(N)
    fr,sp,_=flow.velocity_s(np.array([s]),y[:,None],dy[:,None],B1,B2)
    g=fr["geo"]
    q=g["pos"][0]+obj.q*flow.values(y[:,None],B)[0]
    q[:,2]+=mean_height
    qs=g["s1"][0]+obj.q*flow.values(dy[:,None],B)[0]
    qs[:,2]+=float(np.mean(fr["V"][0,:,2]))
    qp,qpp=fr["d"][0],fr["dd"][0]
    normal=np.cross(qp,qs)
    normal_p=np.cross(qpp,qs)+np.cross(qp,sp[0])
    tang=unit(qp)
    inward=np.cross(unit(normal),tang)
    direct=unit(np.cross(normal,normal_p))
    cosine=np.einsum("ij,ij->i",direct,inward)
    if np.min(abs(cosine))<1e-9 or np.min(cosine)*np.max(cosine)<=0:
        raise FloatingPointError("A ruling is tangent to the initial circle")
    direct*=np.sign(cosine[0])
    t=np.einsum("ij,ij->i",direct,tang)
    c=np.einsum("ij,ij->i",direct,inward)
    r0=float(flow.profile([s])[0][0])
    strip=np.sqrt(obj.port["cut"]["E"])
    R0,R=r0*strip,r*strip
    disc=R*R-(R0*t)**2
    stats=dict(outer_radius=r0,target_radius=r,minimum_discriminant=float(disc.min()),
               maximum_impact_radius=float(r0*np.max(abs(t))),outer_min_frenet=float(np.min(fr["margin"])))
    if np.min(disc)<=0:
        return None,stats
    v=R0*c-np.sqrt(disc)
    cs=(R0-c*v)/R
    sn=t*v/R
    th=g["theta"][0]+strip*np.arctan2(sn,cs)
    thp=g["rho"][0]/strip
    tp=diff(t[:,None])[:,0]
    cp=diff(c[:,None])[:,0]
    direct_p=diff(direct)
    p0=v*(-cp-t*thp)
    p1=R0*thp+v*(tp-c*thp)
    det=p0*t+p1*c
    phase=np.r_[th,th[0]+2*np.pi]
    stats["azimuth_step_minimum"]=float(np.min(np.diff(phase)))
    stats["development_jacobian_minimum"]=float(det.min())
    if stats["azimuth_step_minimum"]<=0 or det.min()<=0:
        return None,stats
    ur=strip*(cs*t+sn*c)/det
    vr=strip*(p0*sn-p1*cs)/det
    X=q+v[:,None]*direct
    Xr=ur[:,None]*(qp+v[:,None]*direct_p)+vr[:,None]*direct
    if project_modes is not None:
        # Differentiate the continuous material-angle integral before quadrature. Integrating
        # the derivative of cos(m theta)*theta_u by parts removes a mixed coordinate derivative.
        u=2*np.pi*np.arange(N)/N
        theta_u=1.+diff((th-u)[:,None])[:,0]
        if np.min(theta_u)<=0:
            stats["material_derivative_minimum"]=float(theta_u.min())
            return None,stats
        vr0=-strip*R/np.sqrt(disc)
        theta_r=strip*R0*t*vr0/R**2
        z_r=direct[:,2]*vr0
        z_u=diff(X[:,2,None])[:,0]
        co=np.cos(2*np.arange(1,project_modes+1)[:,None]*th)
        H=-2/N*(co@(X[:,2]*theta_u))
        Hr=-2/N*(co@(z_r*theta_u-z_u*theta_r))
        return (H,Hr),stats
    # Pull back the entire represented physical circle using an orientation-preserving angle.
    from scipy.interpolate import CubicSpline
    psi=2*np.pi*np.arange(N)/N
    unwrapped=th-th[0]
    def circle(val):
        interp=CubicSpline(np.r_[unwrapped,2*np.pi],np.vstack((val,val[0])),axis=0,bc_type="periodic")
        return interp(np.mod(psi-th[0],2*np.pi))
    if with_ruling_rate:
        # d(theta)/dr on this same generator in the unrolled cone with R=r*sqrt(E).
        vr0=-strip*R/np.sqrt(disc)
        theta_r=strip*R0*t*vr0/R**2
        return (circle(X),circle(Xr),circle(theta_r[:,None])[:,0]),stats
    return (circle(X),circle(Xr)),stats


def cosine(z,n):
    return -2*np.fft.rfft(z).real[2:2*n+1:2]/len(z)
