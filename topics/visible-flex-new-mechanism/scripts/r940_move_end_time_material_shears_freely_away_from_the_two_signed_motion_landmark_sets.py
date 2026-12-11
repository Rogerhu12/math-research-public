"""End-time circle masks for periodic area-preserving material shear coordinates."""
import numpy as np

def circle_mask(z,marked,radius):
    if not 0<radius<.5:
        raise ValueError('periodic bump radius must lie between zero and one half')
    z=np.asarray(z,float);v=np.ones_like(z);d=np.zeros_like(z)
    for a in np.unique(np.asarray(marked,float)%1):
        x=(z-a+.5)%1-.5
        u=x/radius
        h=np.maximum(1-u*u,0.)
        factor=1-h**3
        der=6*u*h*h/radius
        d=d*factor+v*der
        v=v*factor
    return v,d

def traces(z,knots,t,radius=.035,order=4):
    k=2*np.pi*np.arange(1,order+1)
    u=z[:,None]*k
    base=np.column_stack((np.ones(len(z)),np.cos(u),np.sin(u)))
    deriv=np.column_stack((np.zeros(len(z)),-np.sin(u)*k,np.cos(u)*k))
    mask,dm=circle_mask(z,knots,radius)
    w=t**4
    weight=1-w+w*mask
    return weight[:,None]*base,weight[:,None]*deriv+(w*dm)[:,None]*base

def warp(q,c,t,marks,radius=.035):
    h,hp=traces(q[:,1],marks[:,1],t,radius);x=q[:,0]+h@c[0];hx=hp@c[0]
    v,vp=traces(x,marks[:,0],t,radius);y=q[:,1]+v@c[1];vy=vp@c[1]
    J=np.empty((len(q),2,2))
    J[:,0,0]=1;J[:,0,1]=vy;J[:,1,0]=hx;J[:,1,1]=1+hx*vy
    return np.stack((x%1,y%1),axis=-1),J
