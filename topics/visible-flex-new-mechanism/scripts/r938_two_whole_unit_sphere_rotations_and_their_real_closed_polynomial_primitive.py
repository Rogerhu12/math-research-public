"""Two finite rotating axes and their exact angular primitive on nonplanar material sections."""
import numpy as np
from scipy.interpolate import BSpline
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import (
    L,R,N0,S,theta,rotation_components,constant,prod,compose,smooth)

def radial_modes(material):
    u=material[:,:,0]
    # Compact in the whole straight and turning cylinder. No evaluation crosses a pole.
    env=prod(smooth((u+constant(.389))/.051),smooth((constant(.389)-u)/.051))
    knots=np.r_[[-.39]*4,[-.153,.153],[.39]*4]
    bs=BSpline(knots,np.eye(6),3)
    return np.stack([prod(env,compose(u,bs(u[:,0])[:,j],bs(u[:,0],1)[:,j],
                                      bs(u[:,0],2)[:,j])) for j in range(6)],axis=2)

def integral_spectrum(d,e):
    # Every iterated cross has degree at most 11. The 32-point transform recovers
    # the entire Laurent polynomial. Analytically vanishing zero mode is checked separately.
    z=np.arange(32)*2*np.pi/32
    first=np.stack((np.cos(-z+d),np.sin(-z+d),np.zeros_like(z)),axis=1)
    second=np.stack((np.cos(4*z+e),np.sin(4*z+e),np.zeros_like(z)),axis=1)
    V=np.stack((-np.sin(z),np.cos(z),np.zeros_like(z)),axis=1)
    rows=[]
    for i in range(3):
        X=V.copy()
        for _ in range(i):X=np.cross(first,X)
        for j in range(3):
            if i or j:
                raw=np.fft.fft(X,axis=0)/len(z)
                if np.max(abs(raw[0]))>5.e-14 or np.max(abs(raw[12:21]))>5.e-14:
                    raise ArithmeticError('the finite trigonometric support disagrees with its rotation law')
                rows.append((i,j,raw[1:12]/(1j*np.arange(1,12)[:,None])))
            X=np.cross(second,X)
    return rows

def prepared(material,t,seed,phases):
    ids=np.flatnonzero(abs(material[:,0,0])<.389)
    u,y,h=np.moveaxis(material[ids],-1,0)
    q=y+1j*h
    raw=compose(q,np.log(q[:,0]),1/q[:,0],-1/q[:,0]**2).imag
    alpha=compose(u,*theta(u[:,0]))
    n=N0*(1.-S(t));k,wind=seed
    p=raw+(N0-n)*(k*alpha+np.pi*(2*wind/N0-k)*smooth((u+constant(L/2))/L))
    w=np.hypot(n,1.);axis=np.array([n,1.,0.])/w
    frame=[rotation_components(j,axis,w*alpha) for j in (1,2,0)]
    phase=np.stack([compose(p,np.exp(1j*m*p[:,0]),1j*m*np.exp(1j*m*p[:,0]),
                           -m*m*np.exp(1j*m*p[:,0])) for m in range(1,12)],axis=2)
    data=[]
    for i,j,co in integral_spectrum(*phases):
        val=(2*(phase@co).real)*R
        F=np.stack([sum(prod(val[:,:,k],frame[k][:,:,d]) for k in range(3))
                    for d in range(3)],axis=2)
        data.append((i,j,F))
    return ids,data

def factors(x):
    f=compose(x,np.sin(x[:,0]),np.cos(x[:,0]),-np.sin(x[:,0]))
    g=compose(x,np.cos(x[:,0]),-np.sin(x[:,0]),-np.cos(x[:,0]))
    one=constant(np.ones(len(x)))
    return (one,f,one-g),(0*one,g,f)

def apply(modes,data,angles,want_derivative=False):
    ids,packet=data
    q=np.asarray(angles).reshape(2,6)
    b=modes[ids]@q[0];a=modes[ids]@q[1]
    bf,bd=factors(b);af,ad=factors(a)
    delta=np.zeros((len(ids),6,3));J0=np.zeros_like(delta);J1=np.zeros_like(delta)
    for i,j,F in packet:
        x=prod(bf[i],af[j])
        for v in range(3):delta[:,:,v]+=prod(x,F[:,:,v])
        if want_derivative:
            cb=prod(bd[i],af[j]);ca=prod(bf[i],ad[j])
            for v in range(3):
                J0[:,:,v]+=prod(cb,F[:,:,v]);J1[:,:,v]+=prod(ca,F[:,:,v])
    if not want_derivative:return ids,delta
    cols=np.zeros((len(modes),6,12,3))
    for k,J in enumerate((J0,J1)):
        for j in range(6):
            for v in range(3):cols[ids,:,6*k+j,v]=prod(modes[ids,:,j],J[:,:,v])
    return cols
