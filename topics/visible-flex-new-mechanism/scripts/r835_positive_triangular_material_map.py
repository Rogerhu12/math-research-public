"""Registered, positive finite radial and angular densities in original arclength coordinates."""
import numpy as np
from numpy.polynomial.legendre import leggauss, Legendre

FOOT=.05007
END=.7755
ACTIVE=(FOOT,.052,.7745,END)
WINDOWS=((.052,.085,.715,.774),(.054,.105,.552,.598),
         (.7571,.7574,.7588,.773),(.7574,.75775,.75845,.759))
FLOOR=1./16.
BASE=np.sqrt(1.-FLOOR)
IDENTITY=(1.,0.,0.,0.,0.)

def dims(d):
    if d not in (3,5):raise ValueError('Supported exact spaces are degree 3 and 5.')
    return 4*(2 if d==3 else 3),2*d+1

def count(d):
    n,m=dims(d)
    return 2*n*m

def extend(q,d):
    q=np.asarray(q);k=3 if len(q)==count(3) else 5
    if len(q)!=count(k) or k>d:raise ValueError('Invalid material extension.')
    n,m=dims(k);N,M=dims(d);out=np.zeros((2,N,M))
    out.reshape(2,4,N//4,M)[:,:,:n//4,:m]=q.reshape(2,4,n//4,m)
    return out.ravel()

def cuts():
    return np.unique(np.r_[ACTIVE,np.asarray(WINDOWS).ravel()])

def step(x):
    return np.where(x<=0,0.,np.where(x>=1,1.,x**3*(10+x*(-15+6*x))))

def step_j(x):
    # Branch on ordinary coordinates, including the real part during complex-step control differentiation.
    p=x.real
    return tuple(np.where((p>0)&(p<1),z,np.where(p>=1,1. if i==0 else 0.,0.))
        for i,z in enumerate((x**3*(10+x*(-15+6*x)),30*x*x*(1-x)**2,60*x*(1-x)*(1-2*x))))

def bump(x,w):
    a,b,c,d=w
    left=step_j((x-a)/(b-a));right=step_j((d-x)/(d-c))
    L=[u/(b-a)**i for i,u in enumerate(left)]
    R=[u*(-1/(d-c))**i for i,u in enumerate(right)]
    return np.stack((L[0]*R[0],L[1]*R[0]+L[0]*R[1],L[2]*R[0]+2*L[1]*R[1]+L[0]*R[2]),-1)

def basis(r,d):
    r=np.asarray(r);v=[]
    for w in WINDOWS:
        t=2*(r-w[0])/(w[-1]-w[0])-1;scale=2/(w[-1]-w[0]);B=bump(r,w)
        for n in range(dims(d)[0]//4):
            f=Legendre.basis(n);z=f(t);u=scale*f.deriv()(t);y=scale**2*f.deriv(2)(t)
            v.append(np.stack((B[...,0]*z,B[...,1]*z+B[...,0]*u,B[...,2]*z+2*B[...,1]*u+B[...,0]*y),-1))
    return np.stack(v,-2)

def radial_integrals(r,d):
    r=np.atleast_1d(r).astype(float);n,m=dims(d)
    grid=np.unique(np.r_[cuts(),np.clip(r,FOOT,END)]);a,z=grid[:-1],grid[1:]
    t,w=leggauss(16);points=(a+z)[:,None]/2+(z-a)[:,None]*t/2
    B=basis(points,d)[...,0]
    V=np.concatenate((np.ones((*points.shape,1)),B),axis=-1)
    weight=w*(z-a)[:,None]/2*bump(points,ACTIVE)[...,0]
    pairs=np.einsum('iq,iqk,iql->ikl',weight,V,V)
    cumulative=np.concatenate((np.zeros((1,n+1,n+1)),np.cumsum(pairs,axis=0)))
    return dict(I=cumulative[np.searchsorted(grid,np.clip(r,FOOT,END))],total=cumulative[-1],
                B=basis(r,d),omega=bump(r,ACTIVE))

def angular(s,P,d):
    s=np.atleast_1d(s);m=2*d+1; out=np.zeros((len(s),m,3))
    out[:,0,0]=1.
    for k in range(1,d+1):
        v=2*np.pi*k/P;z=v*s
        out[:,2*k-1]=np.stack((np.cos(z),-v*np.sin(z),-v*v*np.cos(z)),-1)
        out[:,2*k]=np.stack((np.sin(z),v*np.cos(z),-v*v*np.sin(z)),-1)
    return out

def angular_integrals(s,P,d):
    s=np.atleast_1d(s);m=2*d+1; C=np.zeros((m,m),complex);C[0,d]=1.
    for k in range(1,d+1):
        C[2*k-1,d+k]=C[2*k-1,d-k]=.5;C[2*k,d+k]=-.5j;C[2*k,d-k]=.5j
    H=np.stack([np.convolve(a,b) for a in C for b in C]).reshape(m,m,4*d+1)
    freq=2*np.pi*np.arange(-2*d,2*d+1)/P;uz=np.zeros((len(s),len(freq)),complex)
    nz=freq!=0.;uz[:,nz]=np.expm1(1j*s[:,None]*freq[nz])/(1j*freq[nz]);uz[:,~nz]=s[:,None]
    return dict(C=angular(s,P,d),I=np.einsum('nk,uvk->nuv',uz,H).real,total=P*H[:,:,2*d].real)

def ratio(f,f1,f2,g,g1,g2):
    y=f/g;y1=(f1-y*g1)/g
    return y,y1,(f2-y*g2-2*y1*g1)/g

def tri(u,A,v):return np.einsum('ni,nij,nj->n',u,A,v)

def literal(r,s,P,d,q,rad,ang):
    r,s=np.broadcast_arrays(np.atleast_1d(r),np.atleast_1d(s));n,m=dims(d)
    Q=np.asarray(q).reshape(2,n,m);dtype=np.result_type(Q,float)
    e=np.zeros((6,len(r),2),dtype=dtype);e[0,:,0]=r;e[0,:,1]=s;e[1,:,0]=1;e[2,:,1]=1
    C=ang['C'];B=rad['B'];om=rad['omega'];I=np.broadcast_to(rad['I'],(len(r),n+1,n+1));T=np.broadcast_to(rad['total'],I.shape)
    L=T[0,0,0]
    if np.any(Q[0]):
        a=np.einsum('im,nmj->nij',Q[0],C);coef=np.zeros((len(r),n+1,3),dtype=dtype)
        coef[:,0,0]=BASE;coef[:,1:]=a
        c,cs,css=np.moveaxis(coef,-1,0)
        def values(v):return FLOOR*v[:,0,0]+tri(c,v,c),2*tri(cs,v,c),2*(tri(css,v,c)+tri(cs,v,cs))
        F,Fs,Fss=values(I);G,Gs,Gss=values(T);y,ys,yss=ratio(F,Fs,Fss,G,Gs,Gss)
        v=BASE+np.einsum('ni,ni->n',B[...,0],a[...,0])
        vr=np.einsum('ni,ni->n',B[...,1],a[...,0]);vs=np.einsum('ni,ni->n',B[...,0],a[...,1])
        vel=FLOOR+v*v
        R=r-I[:,0,0]+L*y
        Ru=1-om[:,0]+L*om[:,0]*vel/G;Rs=L*ys
        Ruu=-om[:,1]+L*(om[:,1]*vel+om[:,0]*2*v*vr)/G
        Rus=L*om[:,0]*(2*v*vs/G-vel*Gs/G**2);Rss=L*yss
        e[:,:,0]=np.array([R,Ru,Rs,Ruu,Rus,Rss])
    if np.any(Q[1]):
        R,Ru,Rs,Ruu,Rus,Rss=e[:,:,0];S=basis(R,d)
        # The angular zero Fourier coefficient is an independent material origin.
        o=np.einsum('nij,i->nj',S,Q[1,:,0])
        q1=Q[1].copy();q1[:,0]=0.;a=np.einsum('nij,im->nmj',S,q1);a[:,0,0]+=BASE
        c,cr,crr=np.moveaxis(a,-1,0);T=np.broadcast_to(ang['total'],ang['I'].shape)
        def vals(A):return FLOOR*A[:,0,0]+tri(c,A,c),2*tri(cr,A,c),2*(tri(crr,A,c)+tri(cr,A,cr))
        F,Fr,Frr=vals(ang['I']);G,Gr,Grr=vals(T);y,yr,yrr=ratio(F,Fr,Frr,G,Gr,Grr)
        b=np.einsum('ni,ni->n',c,C[...,0]);br=np.einsum('ni,ni->n',cr,C[...,0]);bs=np.einsum('ni,ni->n',c,C[...,1])
        z=o[:,0]+P*y;zr=o[:,1]+P*yr;zrr=o[:,2]+P*yrr;zs=P*(FLOOR+b*b)/G
        zrs=P*(2*b*br/G-(FLOOR+b*b)*Gr/G**2);zss=P*2*b*bs/G
        e[:,:,1]=np.array([z,zr*Ru,zr*Rs+zs,zrr*Ru**2+zr*Ruu,zrr*Ru*Rs+zrs*Ru+zr*Rus,
                           zrr*Rs**2+2*zrs*Rs+zss+zr*Rss])
    hard=(r<=FOOT)|(r>=END)
    if np.any(hard):
        e[:,hard]=0.;e[0,hard]=np.stack((r[hard],s[hard]),-1);e[1,hard,0]=e[2,hard,1]=1.
    if not np.isfinite(e).all() or np.any((e[1,:,0]*e[2,:,1]-e[1,:,1]*e[2,:,0]).real<=0):
        raise ValueError('Finite material map lost orientation or floating chart precision.')
    return e

def direction(r,s,P,d,q,j,rad,ang):
    v=np.asarray(q,dtype=complex).copy();v[j]+=1.e-24j
    return literal(r,s,P,d,v,rad,ang).imag/1.e-24
