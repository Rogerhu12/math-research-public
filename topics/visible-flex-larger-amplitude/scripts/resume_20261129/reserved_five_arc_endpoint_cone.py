"""Deform the true five-arc endpoint word while retaining a fixed share of each original four-corner mass."""
import numpy as np
import mixed_type_lip_waypoints as original

R=original.R
Trace=original.Trace
RETAINED_FRACTION=.25

def masses(theta, mass, moment):
    """Unnormalised masses of +x, -x, (0,cos theta,+sin theta), (0,cos theta,-sin theta)."""
    x,y,z=moment.T
    sy=y/np.cos(theta)
    sz=z/np.sin(theta)
    return .5*np.stack((mass-sy+x,mass-sy-x,sy+sz,sy-sz),axis=-1)

def reserve(word, direction=None):
    curve=Trace(word)
    if direction is None:
        return curve.full_mass,curve.full_vector
    derivative=np.zeros_like(curve.vertices)
    for i,v in ((1,direction[:,0]),(4,direction[:,1])):
        derivative[i,:,1]=-curve.vertices[i,:,2]*v
        derivative[i,:,2]=curve.vertices[i,:,1]*v
    u,v=curve.vertices[:-1],curve.vertices[1:]
    du,dv=derivative[:-1],derivative[1:]
    da=-np.sum(du*v+u*dv,axis=-1)/np.sin(curve.angle)
    f=np.tan(curve.angle/2)
    dm=R*np.sum(da,axis=0)
    dvec=R*np.sum((.5*(1+f*f)*da)[...,None]*(u+v)+f[...,None]*(du+dv),axis=0)
    return curve.full_mass,curve.full_vector,dm,dvec

def safe_words(unconstrained,world,goal,steps=12):
    raw=np.tanh(unconstrained)
    lo,hi=world.yaw_range
    theta=(lo+hi)/2+((hi-lo)/2)*raw[:,0]
    extent=original.YAW_SPREAD[world.family]
    displacement=extent*raw[:,3:5]
    word=np.stack((theta,.28*raw[:,1],.28*raw[:,2],theta*0,theta*0),axis=-1)
    mass,vector=reserve(word)
    zero=masses(theta,world.central-mass,goal-vector)
    active=np.all(zero.real>0,axis=1)
    # With a genuine negative four-corner base we retain its ORIGINAL trial:
    # the independent complete six-vertex hull still determines feasibility.
    word[~active,3:]=displacement[~active]
    if np.any(active):
        loc=word[active].copy();step=displacement[active]/steps
        # Keep the derivatives of the original mass under changes in theta,
        # the two other waypoints and the target. Only active-set choice is real.
        floor=RETAINED_FRACTION*zero[active]
        step2=np.sum(step*step,axis=-1)
        # Each affected vertex has spherical speed <= |step|. All its incident
        # arc lengths lie in [.50,1.21]. Therefore |d''|<4.3 b², and each
        # of its two allocated vector primitives has |I''|<1.7 b².
        # The middle arc is fixed during this flow. The constants below bound
        # second derivatives of the four genuine residual masses.
        c=1/np.cos(loc[:,0]);s=1/np.sin(loc[:,0])
        factor=np.stack((.8+1.7*(c+1),.8+1.7*(c+1),1.7*(c+s),1.7*(c+s)),axis=-1)
        for _ in range(steps):
            m,v,dm,dv=reserve(loc,step)
            w=masses(loc[:,0],world.central-m,goal[active]-v)
            wp=masses(loc[:,0],-dm,-dv)
            slack=w-floor
            if np.any(slack.real<=0):
                raise ArithmeticError("The physical four-waypoint continuation exhausted its original retained-mass slack")
            # Use a smooth strict majorant of both first and second Taylor costs.
            # For a step t=1/(1+A+B), t*A+t²*B² < 1 in every component.
            A=np.sqrt(1.e-24+np.sum((wp/slack)**2,axis=-1))
            B=np.sqrt(1.e-24+.5*step2*np.sum(factor/slack,axis=-1))
            loc[:,3:]+=step/(1+A+B)[:,None]
        word[active]=loc
    m,v=reserve(word)
    final=masses(theta,world.central-m,goal-v)
    if np.any((final[active]-RETAINED_FRACTION*zero[active]).real<=0):
        raise ArithmeticError("The measured final four-corner mass missed its retained fraction")
    return word,zero,final,active

def positive_part(x,d=.01):
    """Smooth strictly positive majorant of max(x,0), with cancellation-free evaluation."""
    y=np.sqrt(x*x+d*d)
    out=np.empty_like(x)
    pos=x.real>=0
    out[pos]=(y[pos]+x[pos])/2
    out[~pos]=d*d/(2*(y[~pos]-x[~pos]))
    return out
