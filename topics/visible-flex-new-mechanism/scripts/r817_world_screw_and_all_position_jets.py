"""R817: one literal spatial screw on every genuine circumference in a free radial window.

All inputs and outputs are in right-shell world coordinates, before the left reflection.
Jet order is position, ell, sigma, ell-ell, ell-sigma, sigma-sigma.
"""
import numpy as np
from scipy.linalg import expm,expm_frechet


LEFT,RIGHT=.095,.598
PAIRS=tuple((i,j) for i in range(6) for j in range(i,6))


def window(ell):
    ell=np.asarray(ell,float);z=np.clip((ell-LEFT)/(RIGHT-LEFT),0.,1.)
    a=z*(1.-z);b=1.-2.*z
    return (64.*a**3,192.*a**2*b/(RIGHT-LEFT),
            384.*a*(b*b-a)/(RIGHT-LEFT)**2)


def generator(x):
    a=np.asarray(x,float)
    if a.shape!=(6,) or not np.isfinite(a).all():raise ValueError('Six finite real screw coordinates required.')
    w=a[3:];M=np.zeros((4,4))
    M[:3,:3]=[[0.,-w[2],w[1]],[w[2],0.,-w[0]],[-w[1],w[0],0.]]
    M[:3,3]=a[:3]
    return M


def matrices(ell,x,directions=()):
    """Six-jet radial matrices and all requested exact Frechet parameter directions."""
    f,df,d2f=window(ell);m=len(f);A=generator(x);I=np.eye(4)
    dirs=list(directions)
    if len(set(dirs))!=len(dirs) or any(k not in range(6) for k in dirs):
        raise ValueError('Invalid screw column labels.')
    D=[generator(np.eye(6)[k]) for k in dirs];AD=[d@A+A@d for d in D]
    out=np.zeros((3,m,4,4));out[0]=I
    delta=np.zeros((3,m,4,4,len(dirs)));zero=not np.any(A)
    for i in np.flatnonzero(f):
        H=I if zero else expm(f[i]*A)
        B=df[i]*A;C=d2f[i]*A+df[i]**2*(A@A)
        out[:,i]=np.stack((H,B@H,C@H))
        for ck,d in enumerate(D):
            dH=f[i]*d if zero else expm_frechet(f[i]*A,f[i]*d,compute_expm=False)
            delta[:,i,...,ck]=np.stack((dH,df[i]*(d@H)+B@dH,
                         (d2f[i]*d+df[i]**2*AD[ck])@H+C@dH))
    return dict(base=out,directions=delta,columns=np.asarray(dirs,int),ell=np.asarray(ell),x=np.asarray(x))


def world(jets,origin,side):
    """Convert the native second-half frame to the same world frame. This change is involutive."""
    if side==1:return np.asarray(jets)
    if side!=-1:raise ValueError('Invalid actual semicircle.')
    y=np.array(jets,copy=True)
    axis=np.asarray([1.,-1.,-1.]);y*=axis
    y[0,...,1:]+=2.*np.asarray(origin)
    return y


def centered(jets,center,tangent=False):
    a=np.asarray(jets)
    if a.ndim!=4 or a.shape[0] not in (3,6) or a.shape[-1]!=3:
        raise ValueError('Supply one or both material derivative orders on the actual ell/sigma grid.')
    p=np.zeros((*a.shape[:-1],4));p[...,:3]=a
    if not tangent:p[0,...,:3]-=np.asarray(center);p[0,...,3]=1.
    return p


def acted(M,j):
    left=lambda k,t:np.einsum('rab,rsb->rsa',M[k,:,:3,:],j[t])
    result=[left(0,0),left(0,1)+left(1,0),left(0,2)]
    if len(j)==6:result.extend((left(0,3)+2.*left(1,1)+left(2,0),left(0,4)+left(1,2),left(0,5)))
    return np.stack(result)


def real_position(jets,center,mats):
    if not np.any(mats['x']):return np.array(jets,copy=True)
    j=centered(jets,center);out=acted(mats['base'],j);out[0]+=np.asarray(center)
    inactive=(mats['ell']<=LEFT)|(mats['ell']>=RIGHT)
    out[:,inactive]=np.asarray(jets)[:,inactive]
    return out


def old_directions(col,mats):
    """Each incoming old direction is in the same world coordinates as the actual position."""
    if not np.any(mats['x']):return np.array(col,copy=True)
    col=np.asarray(col)
    if col.ndim!=5 or col.shape[-2]!=3:raise ValueError('Incomplete old material directions.')
    out=np.empty_like(col)
    for k in range(col.shape[-1]):
        out[...,k]=acted(mats['base'],centered(col[...,k],None,True))
    inactive=(mats['ell']<=LEFT)|(mats['ell']>=RIGHT)
    out[:,inactive]=col[:,inactive]
    return out


def new_directions(jets,center,mats):
    j=centered(jets,center);p=len(mats['columns'])
    if not p:return np.zeros((*jets.shape,0))
    return np.stack([acted(mats['directions'][...,k],j) for k in range(p)],axis=-1)


def K_columns(P,center):
    """world vector rows of v + omega cross (P-o), for all six true controls."""
    u=np.asarray(P)-np.asarray(center);eye=np.eye(3)
    out=np.zeros((*u.shape,6));out[...,:3]=eye
    out[...,3:]=np.swapaxes(np.cross(eye,u[...,None,:]),-1,-2)
    return out
