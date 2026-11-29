"""A global two-sided material coordinate map for the R892 heat-support seed."""
import numpy as np
from r859_material_two_jets_with_variations import Jet, lift, variable
from r888_displaced_oval_and_true_offset_cap import SIX
import r892_physical_heat_support_and_whole_cap_shape as cap


def tiny_base_change(u,dt):
    """Undo the exact local quintic clock in the difference coordinate, also on jets."""
    h = cap.original.RISE
    a1 = h*(1+u*u*(12+u*(-28+15*u)))
    a2 = h*u*(12+u*(-42+30*u))
    a3 = h*(4+u*(-28+30*u))
    a4 = h*(-7+15*u)
    a5 = 3*h
    z = dt/a1
    for _ in range(4):
        f = z*(a1+z*(a2+z*(a3+z*(a4+z*a5))))-dt
        df = a1+z*(2*a2+z*(3*a3+z*(4*a4+5*z*a5)))
        z=z-f/df
    return z


def angles(s,theta,amount):
    chi,chip,_=cap.cut(s)
    tau,p,_=[cap.RATE*x for x in cap.growth(s)]
    _,_,_,R,Rp,Rpp=cap.hard(theta)
    C=chi*tau/(1+tau)
    Cp=chip*tau/(1+tau)+chi*p/(1+tau)**2
    ratio=Rp/R
    return -amount*C*ratio,-amount*Cp*ratio,-amount*C*(Rpp/R-ratio**2)


def radial(s,theta,amount):
    r=cap.original.OFFSET
    chi,chip,_=cap.cut(s)
    _,_,_,R,_,_=cap.hard(theta)
    _,p,pp=cap.growth(s)
    w=cap.RATE*p*R
    L=cap.root(1+w*w,.5)
    return amount*r*chi*w/L,amount*r*(chip*w/L+chi*cap.RATE*pp*R/L**3)


def transform(u,theta,amount=1.,inverse=False):
    """Pointwise normal-angle coordinates; the entrance arclength mark is fixed.

    This explicit angular map matches the analytic heat arclength reindexing to
    first order in tau. Its own six jets specify the finite registered world.
    """
    if np.any(np.abs(cap.data(amount).real)>1):
        raise ValueError("thermal material map amplitude exceeds its proven interval")
    active=cap.data(cap.base_clock(u)[0]).real<cap.WIDTH
    if not np.any(active):
        return u,theta
    z=cap.select(active,u,0.)
    t=cap.base_clock(z)[0]
    if not inverse:
        dtheta,_,_=angles(t,theta,amount)
        correct_theta=theta+dtheta
        dt,_=radial(t,correct_theta,amount)
        du=tiny_base_change(z,dt)
        return u+cap.select(active,du,0.),theta+cap.select(active,dtheta,0.)
    # At fixed true target angle invert the radial map before the angle map.
    # The two small differences keep their low-order physical derivatives.
    ds=0.*t
    for _ in range(5):
        dr,grad=radial(t+ds,theta,amount)
        ds=ds-(ds+dr)/(1+grad)
    s=t+ds
    dtheta=0.*theta
    for _ in range(5):
        da,_,grad=angles(s,theta+dtheta,amount)
        dtheta=dtheta-(dtheta+da)/(1+grad)
    err_r=ds+radial(s,theta,amount)[0]
    err_a=dtheta+angles(s,theta+dtheta,amount)[0]
    if max(np.max(abs(cap.data(err_r))),np.max(abs(cap.data(err_a))))>5.e-20:
        raise ArithmeticError("material inverse failed its two independent equations")
    return u+cap.select(active,tiny_base_change(z,ds),0.),theta+cap.select(active,dtheta,0.)


def material_jets(u,theta,amount=1.,inverse=False):
    """The six material derivatives of the new raw pair, final axes (six,2)."""
    u,theta=np.broadcast_arrays(np.asarray(u,dtype=float),np.asarray(theta,dtype=float))
    U,T=transform(variable(u,(1,0,0)),variable(theta,(0,1,0)),amount,inverse)
    return np.stack([np.stack(np.broadcast_arrays(lift(U).at(i,j)+0*u,lift(T).at(i,j)+0*u),axis=-1)
                     for i,j in SIX],axis=-2)
