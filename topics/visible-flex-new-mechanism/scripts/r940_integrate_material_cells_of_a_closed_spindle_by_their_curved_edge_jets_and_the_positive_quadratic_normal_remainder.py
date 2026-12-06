"""Integrate curved material cells by their actual edge jets and the positive normal-angle remainder."""
from math import fsum
import numpy as np


def area(X,Tx,Tu,x,u,shift=0):
    x=np.asarray(x,float);u=np.asarray(u,float)
    if len(x)%2!=1 or len(u)%2 or np.any(np.diff(x)<=0):raise ValueError("The refined axis must have paired intervals")
    if np.max(abs(x[1:-1:2]-(x[:-2:2]+x[2::2])/2))>5e-13:raise ValueError("Unequal Simpson half segments")
    if max(abs(np.diff(np.r_[u,u[0]+2*np.pi])-2*np.pi/len(u)))>1e-12:raise ValueError("Unequal angular steps")
    n=np.cross(Tx,Tu);mass=np.linalg.norm(n,axis=2)
    if np.min(mass)<=0:raise ValueError("A physical material cell lost its positive area")
    normal=n/mass[:,:,None];ix=np.arange(0,len(x)-1,2)[:,None]
    ia=(np.arange(0,len(u),2)+shift)[None,:]
    def val(v,i,j):return v[ix+i,(ia+j)%len(u)]
    width=(x[2::2]-x[:-2:2])[:,None]
    angle=4*np.pi/len(u)
    center=val(X,1,1);axis=val(normal,1,1)
    def edge(i,j,di,dj,T,h):
        P=val(X,i,j);mid=val(X,i+di,j+dj);Q=val(X,i+2*di,j+2*dj)
        # Subtract the endpoint before evaluating the curved correction. The
        # integral of a constant origin times dX uses the true endpoint chord.
        corr=(4*np.cross(mid-P,val(T,i+di,j+dj))+np.cross(Q-P,val(T,i+2*di,j+2*dj)))/6.
        return np.cross(P-center,Q-P)+h*corr
    v=.5*(edge(0,0,1,0,Tx,width[:,:,None])+edge(2,0,0,1,Tu,angle)
          -edge(0,2,1,0,Tx,width[:,:,None])-edge(0,0,0,1,Tu,angle))
    edge_area=np.einsum('...i,...i->...',axis,v)
    extra=np.zeros_like(edge_area);simple=np.zeros_like(extra);mindot=1.
    for i,wi in enumerate((1.,4.,1.)):
        for j,wj in enumerate((1.,4.,1.)):
            density=val(mass,i,j)*wi*wj
            diff=val(normal,i,j)-axis
            extra+=.5*np.sum(diff*diff,axis=2)*density
            simple+=density
            mindot=min(mindot,float(np.min(1-.5*np.sum(diff*diff,axis=2))))
    extra*=width*angle/36
    simple*=width*angle/36
    total=lambda v:fsum(v.ravel().tolist())
    plane=total(edge_area);remainder=total(extra)
    return dict(stokes=plane+remainder,direct=total(simple),edge=plane,remainder=remainder,
                polygon_flux=total(np.linalg.norm(v,axis=2)),minimum_sampled_normal_dot=mindot,cells=int(edge_area.size))


def vertical(W,c,lo,hi,profile):
    if not c:return W
    p,_,prim=profile(W[0,:,:,2],lo,hi)
    V=W.copy();V[0,:,:,2]+=c*prim;V[1:3,:,:,2]*=1+c*p
    return V


def fixture():
    # Smooth orientation-preserving nonlinear coordinates on a planar circular annulus.
    # The positive normal remainder vanishes exactly there. Compare the periodic circle
    # edge integral with the analytic boundary area on two refinements.
    rows=[]
    for n in (24,48):
        x=np.linspace(0.,1.,n+1);u=2*np.pi*np.arange(2*n)/(2*n)
        s,a=np.meshgrid(x,u,indexing='ij')
        b=a+.05*np.sin(2*a)*np.sin(np.pi*s)**2
        bs=.05*np.pi*np.sin(2*a)*np.sin(2*np.pi*s);bu=1+.1*np.cos(2*a)*np.sin(np.pi*s)**2
        r=.7+.4*s+.015*np.sin(np.pi*s)*np.cos(3*a)
        rs=.4+.015*np.pi*np.cos(np.pi*s)*np.cos(3*a);ru=-.045*np.sin(np.pi*s)*np.sin(3*a)
        N=np.stack([np.cos(b),np.sin(b),0*b],axis=-1);T=np.stack([-np.sin(b),np.cos(b),0*b],axis=-1)
        X=r[:,:,None]*N
        out=area(X,rs[:,:,None]*N+(r*bs)[:,:,None]*T,ru[:,:,None]*N+(r*bu)[:,:,None]*T,x,u)
        out['true_error']=out['stokes']-np.pi*(1.1**2-.7**2);rows.append(out)
    if max(abs(v['remainder']) for v in rows)>1e-25 or abs(rows[-1]['true_error'])>abs(rows[0]['true_error'])/12:
        raise ArithmeticError(('The curved-edge annular integral failed',rows))
    return rows
