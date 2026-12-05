"""Smooth ambient displacements that fix the exact marked spherical spindle disk through its implicit equation."""
import numpy as np
from scipy.special import ellipeinc
import r939_build_simultaneously_disjoint_scalar_spatial_repair_patches_at_the_actual_curvature_and_boundary_energy_hot_zones as patches
import r939_rotate_the_whole_marked_spindle_cap_in_three_dimensions_about_its_translated_true_pole_and_differentiate_the_complete_annulus as rigid


def inverse_meridian(s,h):
    """Invert the strictly increasing real E(v|h²). Retain a true global bracket for any real s."""
    small=np.sqrt(1-h*h);v=np.asarray(s,dtype=float).copy()
    lo=np.minimum(s,s/small);hi=np.maximum(s,s/small)
    for j in range(24):
        delta=ellipeinc(v,h*h)-s
        if np.max(abs(delta),initial=0.)<6e-15:return v
        lo=np.where(delta<0,v,lo);hi=np.where(delta>0,v,hi)
        new=v-delta/np.sqrt(1-h*h*np.sin(v)**2)
        v=np.where((new>=lo)&(new<=hi),new,(lo+hi)/2)
    if np.max(abs(ellipeinc(v,h*h)-s),initial=0.)>7e-13:raise ArithmeticError('Incomplete elliptic inverse residual')
    return v


def profile(movie,t,c,pose):
    # movie is the restored 475419 physical parent that precedes the translated/rotated cap.
    rb=movie.parent.parent.parent;st=rb.parent.parent
    s=t**3*(10+t*(-15+6*t))
    h=(1-s)*st.motion.h0+s*st.parameters['h'];yaw=st.motion.cap.yaw+s*st.parameters['yaw']
    S=st.motion.cap.S;P=pose['pole'].copy();nh=2*len(pose['height'])
    P[:2]+=c[:nh].reshape(-1,2).sum(axis=0)
    theta=c[nh:].reshape(-1,3).sum(axis=0)
    e=np.array([[np.cos(yaw),np.sin(yaw),0.],[0.,0.,1.]])
    for k,v in enumerate(theta):e=rigid.rotate(e,k,np.full(2,v))
    return dict(S=S,h=h,axis=e[0],center=P-S*h*e[1],pole=P,cut=.732)


def gate(X,cap,delta,width,soft):
    S,h,e,C,P=(cap[k] for k in ('S','h','axis','center','pole'))
    span=X-C;s=span@e;perp=span-s[:,None]*e
    v=inverse_meridian(s/S,h);sn,co=np.sin(v),np.cos(v)
    den=np.sqrt(1-h*h*sn**2)
    b=S*h*co;b1=-h*sn/den;b2=-h*co/(S*den**4)
    w=np.sqrt(soft**2+b*b);w1=b*b1/w;w2=soft**2*b1*b1/w**3+b*b2/w
    a=np.sqrt(soft**2+(perp*perp).sum(axis=1))
    d=a-w;da=perp/a[:,None];Q=np.eye(3)-np.outer(e,e)
    dg=da-w1[:,None]*e
    dH=(Q-da[:,:,None]*da[:,None,:])/a[:,None,None]-w2[:,None,None]*np.outer(e,e)
    m=np.sqrt(delta**2+d*d);f=d/m;f1=delta**2/m**3;f2=-3*d*delta**2/m**5
    fg=f1[:,None]*dg;fH=f1[:,None,None]*dH+f2[:,None,None]*dg[:,:,None]*dg[:,None,:]
    D=X-P;r=np.linalg.norm(D,axis=1);r0=np.maximum(r,1e-14);rr=D/r0[:,None]
    q,q1,q2=(a[:,0] for a in rigid.step(r,[[S*cap['cut'],S*cap['cut']+width]]))
    qg=q1[:,None]*rr
    qH=q1[:,None,None]*(np.eye(3)-rr[:,:,None]*rr[:,None,:])/r0[:,None,None]+q2[:,None,None]*rr[:,:,None]*rr[:,None,:]
    shape=(1-q)*f+q
    grad=(1-q)[:,None]*fg+(1-f)[:,None]*qg
    hess=((1-q)[:,None,None]*fH+(1-f)[:,None,None]*qH
          -qg[:,:,None]*fg[:,None,:]-fg[:,:,None]*qg[:,None,:])
    return shape,grad,hess


class Model(patches.Patches):
    def __init__(self,F,regions,cap,op):
        super().__init__(F,regions)
        for k,(ids,b,g,H) in enumerate(self.data):
            f,d,h=gate(F['X'][ids],cap,op['delta'],op['external_width'],op['soft_radius'])
            gg=f[:,None,None]*g+b[:,:,None]*d[:,None,:]
            HH=(f[:,None,None,None]*H+b[:,:,None,None]*h[:,None,:,:]
                +g[:,:,:,None]*d[:,None,None,:]+d[:,None,:,None]*g[:,:,None,:])
            self.data[k]=(ids,b*f[:,None],gg,HH)


def gauges(regions,op,hmax=.944):
    centers,radii,e,first,second=regions
    D=(1+hmax/np.sqrt(1-hmax*hmax))/op['delta']+3.75/op['external_width']
    def peak(d):return (d/(d+10))**(d/2)*(10/(d+10))**5
    v=np.array([1.,peak(1),peak(1),peak(2)/2,peak(2),peak(2)/2])
    return np.stack([patches.gauges(*f) for f in zip(e,first,second)])+radii[:,None]*D*v
