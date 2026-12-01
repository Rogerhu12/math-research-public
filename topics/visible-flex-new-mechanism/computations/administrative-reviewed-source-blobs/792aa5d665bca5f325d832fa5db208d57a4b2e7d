"""Successive Bishop rotations of the true projective latitude planes and one integrated centerline."""
from fractions import Fraction
import numpy as np
from numpy.polynomial import polynomial as poly


STEP=(0,0,0,10,-15,6)
AXES=((1,0,0),(0,1,0),(-1,0,0),(0,1,0))


def cross_matrix(e):
    x,y,z=e
    return np.array([[0,-z,y],[z,0,-x],[-y,x,0]],dtype=int)


def convolution(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def add(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]


def times(a,x):return [v*x for v in a]


def primitive(a,ds):
    return [0]+[v*ds/(j+1) for j,v in enumerate(a)]


def pieces(a_z,pose):
    """All controls, signs, endpoint matrices and primitive coefficients may be exact rationals."""
    one=a_z*0+1
    axes=AXES;ds=2*a_z/len(axes)
    matrix_type=object if isinstance(a_z,Fraction) else int
    Q=np.eye(3,dtype=matrix_type)*one
    C=np.asarray([0*one,0*one,-a_z])
    ez=np.array([0,0,1],dtype=matrix_type)
    out=[]
    for j,(e,controls) in enumerate(zip(axes,pose,strict=True)):
        uend,extra,mass=controls
        K=cross_matrix(e).astype(matrix_type);KK=K@K
        shape=list(STEP);bell=convolution(shape,add([1],times(shape,-1)))
        u=add(times(shape,uend),times(bell,extra));uu=convolution(u,u)
        a=add([one],add(times(shape,-uend*uend/(1+uend*uend)),times(bell,mass)))
        # v Q e_z = Qpre alpha ((1-u²)e_z+2u e×e_z), in the physical height coordinate.
        c0=primitive(convolution(a,add([one],times(uu,-1))),ds)
        c1=primitive(convolution(a,times(u,2)),ds)
        out.append((Q,C,u,c0,c1,K,KK))
        C=C+Q@(ez*sum(c0)+(K@ez)*sum(c1))
        Q=Q@(np.eye(3,dtype=matrix_type)+K*(2*uend/(1+uend*uend))+KK*(2*uend*uend/(1+uend*uend)))
    return out


def evaluate(x,axis_z,pose):
    """Compute all six traces of the same globally C² position on either pole-regular chart."""
    az=float(axis_z);height=x[:,0,2]
    ds=2*az/len(AXES)
    idx=np.clip(np.floor((height+az)/ds).astype(int),0,len(AXES)-1)
    dtype=np.result_type(x,pose);result=np.empty_like(x,dtype=dtype);ez=np.array([0.,0.,1.])
    for j,(Q,C,ut,b0,b1,K,KK) in enumerate(pieces(az,pose)):
        mask=idx==j
        if not np.any(mask):continue
        xx=x[mask];p=(height[mask]+az)/ds-j
        def traces(co):
            return np.stack([poly.polyval(p,poly.polyder(co,k))/ds**k for k in range(3)],axis=1)
        u,us,uss=traces(ut).T
        den=1+u*u
        f=2*u/den;g=2*u*u/den
        fu=2*(1-u*u)/den**2;gu=4*u/den**2
        fuu=4*u*(u*u-3)/den**3;guu=4*(1-3*u*u)/den**3
        M=Q@(np.eye(3)+f[:,None,None]*K+g[:,None,None]*KK)
        Ms=Q@((fu*us)[:,None,None]*K+(gu*us)[:,None,None]*KK)
        Mss=Q@((fuu*us*us+fu*uss)[:,None,None]*K+(guu*us*us+gu*uss)[:,None,None]*KK)
        center=traces(b0)[:,:,None]*(Q@ez)+traces(b1)[:,:,None]*(Q@(K@ez));center[:,0]+=C
        r=xx.copy();r[:,:,2]=0.
        def apply(mat,v):return np.einsum('nij,nj->ni',mat,v)
        y=np.empty_like(r,dtype=dtype)
        y[:,0]=center[:,0]+apply(M,r[:,0])
        first=center[:,1]+apply(Ms,r[:,0])
        second=center[:,2]+apply(Mss,r[:,0])
        for i in (1,2):
            y[:,i]=apply(M,r[:,i])+xx[:,i,2,None]*first
        for k,(i,l) in enumerate(((1,1),(1,2),(2,2)),3):
            si=xx[:,i,2,None];sl=xx[:,l,2,None]
            y[:,k]=(apply(M,r[:,k])+xx[:,k,2,None]*first+si*sl*second
                    +sl*apply(Ms,r[:,i])+si*apply(Ms,r[:,l]))
        result[mask]=y
    return result
