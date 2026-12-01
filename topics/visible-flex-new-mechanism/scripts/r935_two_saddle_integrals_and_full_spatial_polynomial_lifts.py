"""Explicit symmetric-gradient inverse on z=k*x*y, in normalized Cartesian polynomials."""
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.signal import convolve2d

from r935_saddle_on_the_two_faces_and_the_thick_parallel_rim import KAPPA

SCALE=3.0


def acc(*terms):
    shape=np.max([a.shape for a in terms],axis=0)
    out=np.zeros(shape)
    for t in terms:out[:t.shape[0],:t.shape[1]]+=t
    return out


def prod(a,b):
    return convolve2d(a,b,mode='full')


def partial(a,axis):
    return P.polyder(a,axis=axis)/SCALE


def primitive(a,axis):
    return SCALE*P.polyint(a,axis=axis)


def vector_sum(a,b):
    return [acc(x,y) for x,y in zip(a,b)]


def lift(e,f,g,ay,bx):
    """Solve Dg[W] = -(e,f,g). ay,bx are the two free integration functions."""
    u=acc(-.5*primitive(e,0),ay)
    v=acc(-.5*primitive(g,1),bx)
    w=acc(f,partial(u,1),partial(v,0))/(2*KAPPA)
    x=np.array([[0.],[SCALE]])
    y=x.T
    return [acc(u,-KAPPA*prod(y,w)),acc(v,-KAPPA*prod(x,w)),w]


def polarized_metric(v,z):
    ax=[partial(a,0) for a in v];ay=[partial(a,1) for a in v]
    bx=[partial(a,0) for a in z];by=[partial(a,1) for a in z]
    dot=lambda p,q:acc(*(prod(a,b) for a,b in zip(p,q)))
    return dot(ax,bx),.5*acc(dot(ax,by),dot(bx,ay)),dot(ay,by)


def free(degrees):
    f=[];zero=np.zeros((1,1))
    for d in degrees:
        a=np.polynomial.chebyshev.cheb2poly(np.eye(d+1)[d])[:,None]
        f.append(lift(zero,zero,zero,2*KAPPA*primitive(a.T,1),zero))
        f.append(lift(zero,zero,zero,zero,2*KAPPA*primitive(a,0)))
    return f


def components(c):
    x=partial(c,0);y=partial(c,1)
    return c,x,y,partial(x,0),partial(x,1),partial(y,1)


def polynomial_six(poly,x):
    """Everything is evaluated from one spatial polynomial in x.v, y.v."""
    xx,yy=x[:,:,0],x[:,:,1]
    X,Y=xx[:,0]/SCALE,yy[:,0]/SCALE
    out=[]
    for c in poly:
        v,h,k,j,l,m=[P.polyval2d(X,Y,d) for d in components(c)]
        d=np.column_stack((v,h*xx[:,1]+k*yy[:,1],h*xx[:,2]+k*yy[:,2],
                           h*xx[:,3]+k*yy[:,3]+j*xx[:,1]**2+2*l*xx[:,1]*yy[:,1]+m*yy[:,1]**2,
                           h*xx[:,4]+k*yy[:,4]+j*xx[:,1]*xx[:,2]+l*(xx[:,1]*yy[:,2]+xx[:,2]*yy[:,1])+m*yy[:,1]*yy[:,2],
                           h*xx[:,5]+k*yy[:,5]+j*xx[:,2]**2+2*l*xx[:,2]*yy[:,2]+m*yy[:,2]**2))
        out.append(d)
    return np.stack(out,axis=2)


def observations(xy,e,d):
    x,y=xy.T/SCALE
    ij=[(i,j) for i in range(d+1) for j in range(d+1-i)]
    cheb=np.polynomial.chebyshev
    a=cheb.chebvander(x,d);b=cheb.chebvander(y,d)
    M=np.stack([a[:,i]*b[:,j] for i,j in ij],axis=1)
    # Restrict the fitted strain to a common spatial polynomial before differentiating it.
    weight=np.ones(len(x))
    reg=2.e-4*(1+np.array([i+j for i,j in ij]))**2
    for _ in range(2):
        lhs=M*weight[:,None];rhs=e*weight[:,None]
        co=np.linalg.lstsq(np.vstack((lhs,np.diag(reg))),np.vstack((rhs,np.zeros((len(reg),3)))),rcond=1e-10)[0]
        err=np.linalg.norm(M@co-e,axis=1)
        weight=np.minimum(1.,np.sqrt((.03+np.median(err))/np.maximum(err,1e-12)))
    base=[cheb.cheb2poly(np.eye(i+1)[i]) for i in range(d+1)]
    z=[acc(*(c*base[i][:,None]*base[j][None,:] for c,(i,j) in zip(row,ij))) for row in co.T]
    zero=np.zeros((1,1))
    return lift(*z,zero,zero),dict(count=len(x),degree=d,rms=float(np.sqrt(np.mean((M@co-e)**2))),
                                maximal=float(np.max(abs(M@co))),sampled_actual=float(np.max(abs(e))))
