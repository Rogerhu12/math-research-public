"""Restore two physical radial derivatives and two angular derivatives of one ruled spindle continuation."""
import math
import numpy as np
import r938_continue_the_same_analytic_spindle_through_one_fixed_positive_to_flat_taper as tap
import r938_initialize_the_two_true_spatial_traces_in_spherical_coordinates_and_preserve_their_cartesian_jets as base
import r938_read_a_registered_negative_shoulder_and_positive_spindle_as_one_closed_trial_position as geom

def const(x):
    a=np.zeros((3,3,*np.asarray(x).shape),dtype=np.asarray(x).dtype);a[0,0]=x;return a


def mul(a,b):return base.mul(a,b)


def sqrt(a):return base.analytic(.5*base.analytic(a,'log'),'exp').real


def inv(a):return base.analytic(-base.analytic(a,'log'),'exp').real


def apply(c,alpha):
    # c is the vector of normalized ordinary derivatives at alpha[0,0].
    h=alpha.copy();h[0,0]=0;power=const(np.ones_like(h[0,0]));out=power*c[0]
    for k in range(1,5):
        power=mul(power,h);out=out+power*c[k]
    return out


def positive_root(s,b,r):
    return (2*r+s)*s/(r+np.sqrt(r*r+(1+b*b)*s*(2*r+s)))


class Ruled:
    def __init__(self,taper):
        self.c=taper;self.r=taper.P/taper.v;self.v=taper.v

    def angular(self,s,alpha):
        t=self.c;A=tap.original(t.cap,alpha,t.H,1)[4]+t.delta*tap.eval_series(t.blast,alpha,1)
        b,bp=A;r=self.r;sig=positive_root(s,b,r)
        # Implicit differentiated radius: r^2+2r sigma+(1+b^2)sigma^2=(r+s)^2.
        sig_a=-b*bp*sig**2/(r+(1+b*b)*sig)
        ph=np.arctan2(-b*sig,r+sig)
        ph_a=(-(r+sig)*sig*bp-b*r*sig_a)/((r+sig)**2+(b*sig)**2)
        return alpha+ph/self.v,1+ph_a/self.v

    def inverse_alpha(self,s,u):
        if s<0:raise ValueError('Ruling coordinate lies inside the transition')
        u=np.asarray(u);a=u.copy();lo=u-.24;hi=u+.24
        if s==0:return a,np.ones_like(a)
        for _ in range(36):
            f,j=self.angular(s,a);e=f-u
            if j.min()<=0:raise ArithmeticError('Nonpositive marked angular derivative')
            if max(abs(e))<=3e-14:return a,j
            active=abs(e)>1.e-14;lo=np.where(active&(e<0),a,lo);hi=np.where(active&(e>0),a,hi)
            x=a-e/j;a=np.where(active,np.where((lo<x)&(x<hi),x,(lo+hi)/2),a)
        if np.max(abs(self.angular(s,a)[0]-u))>5.e-13:raise ArithmeticError('Complete marked-rim inversion failed')
        return a,self.angular(s,a)[1]

    def jet(self,s,u,arrival=False):
        u=np.asarray(u);a,j=self.inverse_alpha(s,u)
        original=const(u);original[0,1]=1
        S=const(np.full_like(u,s));S[1,0]=1
        r=self.r;one=const(np.ones_like(u));A=const(a)
        gamma,V,beta=self.c.boundary(a,4)
        def radius_and_angle(z):
            b=apply(beta,z);d=mul(S,2*r*one+S)
            sig=mul(d,inv(r*one+sqrt(r*r*one+mul(one+mul(b,b),d))))
            phi=base.analytic(r*one+sig-1j*mul(b,sig),'log').imag
            return sig,z+phi/self.v-original
        for _ in range(4):
            sig,res=radius_and_angle(A);res[0,0]=0
            A=A-res/j
        sig,res=radius_and_angle(A)
        result=np.stack([apply(gamma[...,k],A)+mul(sig,apply(V[...,k],A)) for k in range(3)],axis=-1)
        fs=np.array([1.,1.,2.]);result*=fs[:,None,None,None]*fs[None,:,None,None]
        if arrival:result[1]*=-1
        return result,dict(position_angle_inverse=float(np.max(abs(res[0,0]))),
            inverse_mixed_Taylor_residual=float(np.max(abs(res))),minimum_u_alpha=float(np.min(j)),
            sigma_min=float(np.min(sig[0,0])),sigma_max=float(np.max(sig[0,0])))


def taper_six(c,ruler,tau,u):
    """A single taper position in scaled primary variables, with exact finite-map C2 endpoint corrections."""
    X,T,N,A,B=tap.original(c.cap,u,c.H,2)
    dg=c.delta
    def field(y,i,j):return tap.eval_series(c.bpoly.derivative(i)(y),u,j)[j]*math.factorial(j)
    inward_acceleration=-A/c.cap.S**2-tap.mul(tap.mul(B,B),tap.inv(A))
    inner=np.stack([tap.mul(inward_acceleration,N[...,k]) for k in range(3)],axis=-1)
    # The radial second trace on the far side is computed from the very same marked ruled map.
    exact,_=ruler.jet(0.,u);defect=[]
    for j in range(3):
        defect.append((inner[j]*math.factorial(j)-field(0.,2,j),
                       exact[2,j]-field(1.,2,j)))
    rows=[]
    for i,j in geom.orders:
        uf=math.factorial(j)
        if i==0:part=uf*(X[j]+dg*tau*T[j])+dg**2*field(tau,0,j)
        elif i==1:part=uf*T[j]+dg*field(tau,1,j)
        else:part=field(tau,2,j)
        for side,val in zip(('left','right'),defect[j],strict=True):
            part=part+dg**(2-i)*geom.polar.hermite_weight(np.array(tau),side,2,i,1.,.22)*val
        rows.append(part)
    return np.stack(rows),max(float(np.max(abs(val))) for pair in defect for val in pair)
