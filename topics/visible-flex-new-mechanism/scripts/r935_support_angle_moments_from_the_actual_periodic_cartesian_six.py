"""Recover the horizontal support and the free height in one common angle from actual spatial positions and their six jets."""
import numpy as np
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table
from r935_actual_horizontal_circumference_root_and_its_registered_two_jets import axis,dot,norm


def rotate(v):
    return np.stack((-v[...,1],v[...,0]),axis=-1)


def recover(W,y,p,source_count,modes,window):
    if source_count%2!=1 or 2*modes+3>source_count:raise ValueError('invalid normal-angle Fourier moment grid')
    qraw=2*np.pi*np.arange(source_count)/source_count
    yy,pp=np.meshgrid(y,qraw,indexing='ij')
    jets=W.orbit(yy,pp,0.)['six']
    X,Xy,Xp,Xyy,Xyp,Xpp=(jets[:,:,j] for j in range(6))
    use=window[0][:,0]>0.
    if not use.any():raise ValueError('no active latitude for support and height')
    q=Xp[:,:,:2];qp=Xpp[:,:,:2];qy=Xyp[:,:,:2]
    q2=dot(q,q)
    if np.min(q2[use])<=1.e-12:raise ValueError('horizontal tangent vanishes on the requested band')
    q2=np.maximum(q2,1.e-12)
    l=rotate(q)/q2[:,:,None]
    def hess(u):return (rotate(u)-2*l*dot(q,u)[:,:,None])/q2[:,:,None]
    tp=dot(l,qp);ty=dot(l,qy);hz=hess(qp);hy=dot(hess(qy),qy)
    if not np.isfinite(tp[use]).all() or np.min(tp[use])<=1.e-6:
        raise ValueError('positive horizontal normal angle fails on a measured active circle: '+str(float(np.min(tp[use]))))
    turns=np.arctan2(q[:,:,1],q[:,:,0])-np.pi/2
    winding=np.sum(np.angle(np.exp(1j*(np.roll(turns,-1,axis=1)-turns))),axis=1)/(2*np.pi)
    if np.any(abs(winding[use]-1)>1.e-8):raise ValueError('measured projection is not a single registered turn')
    gauge=np.mean(np.exp(1j*turns[use,0]))
    if abs(gauge)<.05:raise ValueError('source waist meridian lacks a common axial anchor on this band')
    az=float(np.angle(gauge));theta=turns-az
    e=np.array([[np.cos(az),np.sin(az),0.],[-np.sin(az),np.cos(az),0.],[0.,0.,1.]])
    f,fy,fp,fyy,fyp,fpp=(a@e.T for a in (X,Xy,Xp,Xyy,Xyp,Xpp))
    dphi=dot(Xyy[:,:,:2],l);d2phi=dot(Xyy[:,:,:2],hz)
    def expand(v):return v[:,:,None]
    first=fy*expand(tp)-fp*expand(ty)
    second=fyy*expand(tp)-2*fyp*expand(ty)-fp*expand(hy)+fpp*expand(dphi)+fp*expand(d2phi)
    weighted=fp*expand(tp*dphi-ty**2)
    harmonics={}
    for j in range(-1,modes+2):
        v=expand(np.exp(-1j*j*theta))
        harmonics[j]=np.stack(((v*f*expand(tp)).mean(axis=1),(v*first).mean(axis=1),
                               (v*(second-1j*j*weighted)).mean(axis=1)),axis=1)
    h=[];z=[]
    for j in range(modes+1):
        below=harmonics[j-1];above=harmonics[j+1]
        h.append((below[:,:,0]+above[:,:,0])/2+(below[:,:,1]-above[:,:,1])/(2j))
        z.append(harmonics[j][:,:,2])
    h=np.stack(h,axis=-1);z=np.stack(z,axis=-1);h[:,:,0]=h[:,:,0].real;z[:,:,0]=z[:,:,0].real
    waves=np.exp(1j*np.arange(modes+1)[:,None]*p[None,:])*np.where(np.arange(modes+1)[:,None]==0,1.,2.)
    hc=(h@waves).real;zc=(z@waves).real;hp=((h*(1j*np.arange(modes+1)))@waves).real
    rho=((h[:,0]*(1-np.arange(modes+1)**2))@waves).real
    n=axis(p+az);t=axis(p+az+np.pi/2)
    raw=hc[:,:,:,None]*n+hp[:,:,:,None]*t
    raw[:,:,:,2]+=zc
    if np.any(~use):
        a,b=np.meshgrid(y[~use],p,indexing='ij')
        donor=W.orbit(a,b,0.)['six'];raw[~use]=donor[:,:,[0,1,3]].transpose(0,2,1,3)
    return Table.from_grid(y,raw),az,dict(minimum_measured_horizontal_angle_speed=float(tp[use].min()),
                measured_horizontal_winding_range=[float(winding[use].min()),float(winding[use].max())],
                truncated_support_rho_min=float(rho[use].min()),moment_count=modes,source_angles=source_count,
                comparison_axis=az,continuous_convex_projection_certified=False)
