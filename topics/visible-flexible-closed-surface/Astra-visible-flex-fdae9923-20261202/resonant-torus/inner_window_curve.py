"""Evaluate the physical closed C3-window torus and its two marked phase images."""
import numpy as np
from scipy.integrate import quad
from finite_twojet import splines, meridian

L=2*np.pi/3
p=.17
b=1e-5
arc=2*np.pi/9
half_gap=np.pi/9
half_height=.061
width=.004
epsilon=1e-9
start=-5*np.pi/36

def angular_seed(v):
    x=(np.asarray(v)-L/2)/half_gap
    valid=abs(x)<1
    weight=np.zeros_like(x,dtype=float)
    weight[valid]=np.exp(1-1/(1-x[valid]**2))
    return x*weight

def rotated_integral(end):
    upper=min(end,L-arc)
    if upper<=arc:return 0j
    def f(x):return 1j*p*np.exp(1j*x)*np.expm1(1j*b*angular_seed(x))
    return quad(lambda x:f(x).real,arc,upper,epsabs=1e-20)[0]+1j*quad(lambda x:f(x).imag,arc,upper,epsabs=1e-20)[0]

def center():
    return (rotated_integral(L)/np.expm1(1j*L)).real

def curve(u):
    u=np.asarray(u); k=np.floor(u/L);v=u-k*L
    c=center();integ=np.array([rotated_integral(x) for x in v.ravel()]).reshape(v.shape)
    return p*np.exp(1j*u)+np.exp(1j*k*L)*(c+integ)

def rim(sp,y,u):
    r,z,_,_=meridian(np.array([float(y)]))
    c=sp(y)
    a=9/20000
    return np.exp(1j*u)*(r[0]+sum(a**j*(c[3*j-3]*np.cos(3*j*u)+1j*c[3*j-2]*np.sin(3*j*u)) for j in [1,2]))

def evaluate(sp,patch,v,u,h):
    """For shell patches v=y in [0,1]; for either cylinder v is physical height."""
    v,u=np.broadcast_arrays(np.asarray(v,dtype=float),np.asarray(u,dtype=float));sh=v.shape
    v=v.ravel();u=u.ravel()+h
    if patch=='inner':
        xy=curve(u);z=v
    elif patch=='outer':
        xy=rim(sp,1.,u); z=v
    elif patch in ('upper','lower'):
        r,z,_,_=meridian(v)
        cf=sp(v)
        xy=r.astype(complex)
        for j in (1,2):
            q=(9/20000)**j
            xy+=q*(cf[:,3*j-3]*np.cos(3*j*u)+1j*cf[:,3*j-2]*np.sin(3*j*u))
            z+=q*cf[:,3*j-1]*np.cos(3*j*u)
        xy*=np.exp(1j*u)
        t=np.clip(v/.4,0,1);cut=1-10*t**3+15*t**4-6*t**5
        xy+=cut*(curve(u)-rim(sp,0.,u))
        if patch=='lower':z=-z
    else:raise ValueError(patch)
    for j,beta in enumerate([1/3,2/3]):
        angle=start+j*L+h
        P=np.exp(1j*j*L)*center()+p*np.exp(1j*angle)
        t=np.sqrt(abs(xy-P)**2+z*z)/width
        xy+=epsilon*np.where(t<1,t**(2+beta)*np.maximum(0,1-t*t)**3,0.)*np.exp(1j*angle)
    xy*=np.exp(-1j*h)
    return np.stack([xy.real,xy.imag,z],axis=-1).reshape(*sh,3)

if __name__=='__main__':
    c=center()
    chord=lambda u:np.sqrt(3)*abs(c+p*np.exp(1j*u))
    print('window center',c,'marker chord endpoint change',chord(start+np.pi/3)-chord(start))
