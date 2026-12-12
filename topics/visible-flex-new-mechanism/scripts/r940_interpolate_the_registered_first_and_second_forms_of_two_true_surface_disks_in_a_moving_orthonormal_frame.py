"""Registered six-jet interpolation through positive first forms and convexly interpolated shape operators."""
import numpy as np


def mul(a,b):
    c=np.empty_like(a);c[0]=a[0]*b[0]
    c[1:3]=a[1:3]*b[0]+a[0]*b[1:3]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        c[k]=a[k]*b[0]+a[0]*b[k]+a[i]*b[j]+a[j]*b[i]
    return c


def unary(q,value,d,dd):
    z=np.empty_like(q);z[0]=value;z[1:3]=d*q[1:3]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):z[k]=d*q[k]+dd*q[i]*q[j]
    return z


def constant(v,z):
    ans=np.zeros_like(z);ans[0]=v
    return ans


def root(q):
    if np.min(q[0])<=0.:raise ValueError('nonpositive local Gram factor')
    v=np.sqrt(q[0])
    return unary(q,v,.5/v,-.25/v**3)


def inv(q):
    v=1/q[0]
    return unary(q,v,-v*v,2*v**3)


def quad(a,b,H):
    return H[0,0]*mul(a,a)+2*H[0,1]*mul(a,b)+H[1,1]*mul(b,b)


def bil(a,b,u,v,H):
    return H[0,0]*mul(a,u)+H[0,1]*(mul(a,v)+mul(b,u))+H[1,1]*mul(b,v)


def local_chart(z,center):
    a=center[1]/np.linalg.norm(center[1]);b=center[2]-a*(a@center[2]);b/=np.linalg.norm(b)
    frame=np.stack((a,b,np.cross(a,b)))
    f=z@frame.T;f[0]-=center[0]@frame.T
    A=(center[1:3]@frame.T)[:,:2].T
    if max(abs(A[1,0]),-min(A[0,0],A[1,1]))>2e-12:raise ArithmeticError('triangle frame orientation')
    A[1,0]=0.
    b=(center[[3,4,4,5]]@frame[2]).reshape(2,2)
    I=np.linalg.inv(A)
    return frame,f,A,b,I.T@b@I


def saturate(p):
    # A single radial C2 function in the true moving orthonormal frame.
    u2=sum(mul(p[:,:,j],p[:,:,j]) for j in range(3));mask=u2[0]>.185**2
    if not np.any(mask):return p,0
    U=root(u2[:,mask]);u=U[0];h=.030;s=(u-.185)/h
    den=1+s**3
    f=.185+(u-.185)/np.cbrt(den);fp=den**(-4/3);fpp=-4*s*s/h*den**(-7/3)
    w=unary(U,f/u,fp/u-f/u**2,fpp/u-2*fp/u**2+2*f/u**3)
    out=p.copy()
    for j in range(3):out[:,mask,j]=mul(w,p[:,mask,j])
    return out,int(mask.sum())


def slow(q,L):
    lo=np.exp(-2*L);v=np.clip(q[0],lo,1.);s=np.clip(-np.log(v)/(2*L),0.,1.)
    h=s**3*(10-15*s+6*s*s)
    dh=30*s*s*(1-s)**2
    ddh=60*s*(1-s)*(1-2*s)
    j=unary(q,h,-dh/(2*L*v),(ddh/(4*L*L)+dh/(2*L))/(v*v))
    j[:,q[0]<=lo]=0.;j[0,q[0]<=lo]=1.
    j[:,q[0]>=1.]=0.
    return j


def join(z,last,center,source_center,x,v,h,k,L,cap,clip_proposal=False,diagnostics=False):
    frame,T,A,b,S=local_chart(z,center);_,V,B,b1,S1=local_chart(last,source_center)
    direct_error=0.
    # A common, smooth chart cutoff. A nonzero weight implies |Z-Z_i|<cap.
    q=mul(x,x)/h**2+mul(v,v)/k**2+sum(mul(V[:,:,j],V[:,:,j]) for j in range(3))/cap**2
    c=slow(q,L);core=c[0]==1.
    g=A.T@A;dg=B.T@B-g
    c11=root(constant(g[0,0],c)+dg[0,0]*c)
    c12=mul(constant(g[0,1],c)+dg[0,1]*c,inv(c11))
    c22=root(constant(g[1,1],c)+dg[1,1]*c-mul(c12,c12))
    # K=(C-A)/c, with algebraic divided differences valid even at c=0.
    d11=dg[0,0]*inv(c11+constant(A[0,0],c))
    d12=mul(constant(dg[0,1],c)-A[0,1]*d11,inv(c11))
    d22=mul(constant(dg[1,1],c)-mul(d12,c12+constant(A[0,1],c)),inv(c22+constant(A[1,1],c)))
    w=mul(c11,x)+mul(c12,v);u=mul(c22,v)
    dx=mul(d11,x)+mul(d12,v);dv=mul(d22,v)
    ax=A[0,0]*x+A[0,1]*v;av=A[1,1]*v
    P=V.copy()
    P[:,:,0]+=dx-(B[0,0]-A[0,0])*x-(B[0,1]-A[0,1])*v
    P[:,:,1]+=dv-(B[1,1]-A[1,1])*v
    Hdiv=2*bil(dx,dv,ax,av,S)+mul(c,quad(dx,dv,S))+quad(w,u,S1-S)
    P[:,:,2]+=.5*(Hdiv-quad(x,v,b1-b))
    if diagnostics:
        sc=(1-c[0])[:,None,None]*S+c[0,:,None,None]*S1
        want=.5*np.einsum('ni,nij,nj->n',np.stack((w[0],u[0]),axis=1),sc,np.stack((w[0],u[0]),axis=1))
        oldq=.5*quad(x,v,b)[0]
        newq=.5*quad(x,v,b1)[0]
        independent=(1-c[0])*T[0,:,2]+c[0]*V[0,:,2]+want-(1-c[0])*oldq-c[0]*newq
        proposed=(1-c[0])*T[0,:,2]+c[0]*P[0,:,2]
        direct_error=max(direct_error,float(abs(proposed-independent).max()))
    P,count=saturate(P) if clip_proposal else (P,0)
    for j in range(3):T[:,:,j]+=mul(c,P[:,:,j]-T[:,:,j])
    y=T@frame;y[0]+=center[0]
    return y,core,count,direct_error
