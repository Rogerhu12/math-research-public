"""Smooth Cartesian fields from the two forced transverse Frenet jets of complete physical latitudes."""
from math import comb
import numpy as np
from r940b_one_finite_circumference_and_full_angular_inverse import eval_jet,controls
from r940b_returned_vertical_spine_and_registered_equal_length_meridians import density,density_prime
from r940b_full_latitude_length_centers_and_physical_second_derivatives import target_radius
from r940b_exact_screw_frames_and_full_circle_Gaussian_acceleration import target_K
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def turn_nodes(n):
    if n%2!=1:raise ValueError('odd angular interpolation order')
    return (2*np.pi/n)*np.arange(n)


def derivative_at_nodes(a):
    n=a.shape[-2];modes=np.arange(n//2+1)
    return np.fft.irfft(1j*modes[:,None]*np.fft.rfft(a,axis=-2),n=n,axis=-2)


def dot(a,b):
    return np.sum(a*b,axis=-1)


def smooth(s):
    z=np.clip(s,0,1)
    return z**3*(10+z*(-15+6*z)),30*z*z*(1-z)**2,60*z*(1-z)*(1-2*z)


@measured('periodic_Frenet_fields_on_the_actual_parent_rings')
def frenet_data(surf,knots,order,radius):
    t,p=np.meshgrid(knots,turn_nodes(order),indexing='ij')
    fields=surf.six('tube',t.ravel(),p.ravel()).reshape(len(knots),order,6,3)
    return forced_from_fields(knots,fields,radius)


def forced_from_fields(knots,fields,radius):
    X,Y,P,YY,YP,PP=np.moveaxis(fields,2,0)
    # Differentiate the interpolant of the actual angular acceleration. The measured
    # torsion is a finite approximation to the true curve. The resulting new field
    # itself uses one exact finite Fourier polynomial for all its material derivatives.
    PPP=derivative_at_nodes(PP);v=np.linalg.norm(P,axis=-1)
    A=np.cross(P,PP);a=np.linalg.norm(A,axis=-1)
    valid=np.all((v>1e-7)&(a>1e-7),axis=1)
    vs=np.maximum(v,1e-12);aa=np.maximum(a,1e-12)
    kap=aa/vs**3;torsion=dot(A,PPP)/aa**2
    T=P/vs[...,None];BF=A/aa[...,None];NF=np.cross(BF,T)
    kl=(dot(A,np.cross(P,PPP))/(aa*vs**3)-3*kap*dot(P,PP)/vs**2)/vs
    D,Dt,_=target_radius(knots,'tube');m=density(knots);mt=density_prime(knots);K=target_K(knots)
    c=-Dt[:,None]/(m*D)[:,None]/kap;s=np.sqrt(np.maximum(0.,1-c*c))
    valid&=np.all(s>.06,axis=1);ss=np.maximum(s,.06)
    B=kap*s;cl=-c*kl/kap
    diag=[];banks={}
    for sign in (-1,1):
        U=c[...,None]*NF+sign*s[...,None]*BF
        N=np.cross(U,T);w=sign*cl/ss-torsion
        bt=(K[:,None]+w*w)/(sign*np.maximum(B,1e-9))
        V=m[:,None,None]*U-Y
        acc=mt[:,None,None]*U+(m*m)[:,None,None]*bt[...,None]*N-YY
        # A singular local donor or an ineligible latitude is recorded. Attaching
        # a zero correction there still gives a globally C2 trial field.
        V[~valid]=0.;acc[~valid]=0.
        score=np.mean(np.linalg.norm(V,axis=-1)**2,axis=1)
        banks[sign]=(V,acc,score)
        cap=1./radius
        budget=B*(cap+K[:,None]/cap)-np.abs(B*B+w*w+K[:,None])
        for i,t0 in enumerate(knots):
            diag.append(dict(t=float(t0),sign=sign,eligible=bool(valid[i]),
                sampled_perimeter_error=float(2*np.pi*(np.mean(v[i])-D[i])),
                angular_speed_peak_error=float(np.max(abs(v[i]-D[i]))),
                min_abs_frenet_curvature=float(np.min(kap[i])),max_abs_torsion=float(np.max(abs(torsion[i]))),
                max_abs_c=float(np.max(abs(c[i]))),signed_min_reach_budget=float(np.min(budget[i])),
                cross_velocity_RMS=float(np.sqrt(score[i]))))
    return banks,diag


class Field:
    """One piecewise quintic radial, real trigonometric angular Cartesian increment."""
    def __init__(self,knots,data,tail):
        self.knots=np.array(knots,copy=True)
        self.n=data.shape[-2]
        self.coeff=np.fft.rfft(data,axis=-2)/self.n
        shape=self.coeff.shape
        self.controls=controls(self.knots,self.coeff.reshape(shape[:2]+(-1,)))
        self.tail=tail.copy()
        self.tag=None

    def six(self,k,t,p):
        t,p=np.asarray(t,float),np.asarray(p,float);out=np.zeros((len(t),6,3))
        if k.startswith('lower'):
            out[:,0]=self.tail
            return out
        if k!='tube':return out
        before=t<self.knots[0];after=t>self.knots[-1]
        out[after,0]=self.tail
        mask=~(before|after)
        if not np.any(mask):return out
        f,dt,dtt=(a.reshape(-1,self.n//2+1,3) for a in eval_jet(self.knots,self.controls,t[mask]))
        modes=np.arange(1,self.n//2+1)
        ang=np.exp(1j*p[mask,None]*modes)
        def read(co,j):
            rot=ang*(1j*modes)**j
            a=2*np.einsum('nk,nkd->nd',rot,co[:,1:]).real
            return a+co[:,0].real if j==0 else a
        out[mask]=np.stack((read(f,0),read(dt,0),read(f,1),read(dtt,0),read(dt,1),read(f,2)),axis=1)
        return out


def make_field(knots,bank,radial_window,sign,integrate,normal_acceleration):
    V,A,_=bank[sign];V=V.copy();A=A.copy()
    span=knots[-1]-knots[0];x=(knots-knots[0])/span
    left,ld,_=smooth(x/radial_window);right,rd,_=smooth((1-x)/radial_window)
    weight=left*right;dw=(ld*right-left*rd)/(span*radial_window)
    source=weight[:,None,None]*V
    second=normal_acceleration*weight[:,None,None]*A+dw[:,None,None]*V
    pos=np.zeros_like(source);tail=np.zeros(3)
    if integrate:
        h=np.diff(knots)[:,None,None]
        pieces=h*(source[:-1]+source[1:])/2+h*h*(second[:-1]-second[1:])/12
        pos[1:]=np.cumsum(pieces,axis=0)
        tail=np.mean(pos[-1],axis=0)
        error=pos[-1]-tail
        w,w1,w2=smooth(x)
        pos-=w[:,None,None]*error
        source-=w1[:,None,None]*error/span
        second-=w2[:,None,None]*error/span**2
        pos[-1]=tail
    xyz=np.stack((pos,source,second))
    answer=Field(knots,xyz,tail)
    answer.tag=dict(sign=sign,integrate=integrate,normal_acceleration=normal_acceleration,
                    window=radial_window,first=float(knots[0]),last=float(knots[-1]),nodes=len(knots))
    return answer


class Applied:
    def __init__(self,parent,bank,coeff):
        self.parent=parent;self.bank=bank;self.coeff=np.asarray(coeff,float)
    def six(self,k,t,p):
        y=self.parent.six(k,t,p).copy()
        for w,a in zip(self.coeff,self.bank,strict=True):
            if w:y+=w*a.six(k,t,p)
        return y
