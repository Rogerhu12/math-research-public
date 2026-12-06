"""A closed twofold, nonplanar unit tangent family with a uniform angular-curvature budget."""
import numpy as np


def make(v,d,dd):
    return np.stack(np.broadcast_arrays(v,d,dd))


def mul(a,b):
    return make(a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2])


def power(a,k):
    return make(a[0]**k,k*a[0]**(k-1)*a[1],
                k*a[0]**(k-1)*a[2]+k*(k-1)*a[0]**(k-2)*a[1]**2)


def trig(a):
    c=np.cos(a[0]);s=np.sin(a[0])
    return (make(c,-s*a[1],-c*a[1]**2-s*a[2]),make(s,c*a[1],-s*a[1]**2+c*a[2]))


def dot(a,b):
    return mul(a,b).sum(-1,keepdims=True)


def cross(a,b):
    return np.stack([np.cross(a[0],b[0]),np.cross(a[1],b[0])+np.cross(a[0],b[1]),
                     np.cross(a[2],b[0])+2*np.cross(a[1],b[1])+np.cross(a[0],b[2])])


def unit(a):
    v=dot(a,a)
    if np.min(v[0])<1.e-9:raise ValueError('degenerate first angular harmonic in the physical section')
    return mul(a,power(v,-.5))


def squash(a,b,cap):
    s=mul(a,a)+mul(b,b);s[0]+=cap**2
    z=cap*power(s,-.5)
    return mul(a,z),mul(b,z)


def primitive(v):
    n=len(v);w=np.fft.rfft(v,axis=0)
    w[0]=0.;w[1:]/=(1j*np.arange(1,len(w)))[:,None]
    return np.fft.irfft(w,n=n,axis=0)


def carrier(Y,u,p,dp,ddp,rad,r):
    # All radial derivatives of the frame and both angular modes use the actual
    # position, meridian tangent, and meridian acceleration only.
    y=np.moveaxis(Y[:,[0,1,3]],1,0)
    avg=lambda v:v.mean(1,keepdims=True)
    c=avg(y)
    A=2*avg(y*np.cos(u)[None,:,None]);B=2*avg(y*np.sin(u)[None,:,None])
    e=unit(A);f=unit(B-mul(dot(B,e),e));n=cross(e,f)
    radius=make(p,dp,ddp).reshape(3,1,1)
    co=np.cos(u)[None,:,None];si=np.sin(u)[None,:,None]
    c2=np.cos(2*u)[None,:,None];s2=np.sin(2*u)[None,:,None]
    er=e*co+f*si;et=-e*si+f*co
    # Integrate by parts the projections of Y_u/p onto n and minus e_r.
    iz=dot(y-c,n);v=power(radius,-1)
    a=mul(4*avg(iz*s2),v);b=mul(-4*avg(iz*c2),v)
    ay=mul(2*avg(dot(y-c,et*c2-2*er*s2)),v)
    by=mul(2*avg(dot(y-c,et*s2+2*er*c2)),v)
    # The reserved curvature lies strictly between that of the central round
    # circle and the requested focal threshold. The cap applies to every support radius >= rad.
    chi=1+.82*(rad/r-1);budget=chi**2-1
    if budget<=0:raise ValueError('no positive angular reserve')
    ac=np.sqrt(.72*budget)/2;gc=(np.sqrt(1+.28*budget)-1)/2
    a,b=squash(a,b,ac);ay,by=squash(ay,by,gc)
    tilt=a*c2+b*s2;tiltu=(-2*a*s2+2*b*c2)[0]
    theta=ay*c2+by*s2;theta[0,:,0]+=u
    thetau=1+(-2*ay*s2+2*by*c2)[0]
    ct,st=trig(theta);cf,sf=trig(tilt)
    etheta=-mul(e,st)+mul(f,ct);ntheta=mul(e,ct)+mul(f,st)
    T=mul(cf,etheta)+mul(sf,n);pt=mul(radius,T)
    Tu=-sf[0]*tiltu*etheta[0]-cf[0]*thetau*ntheta[0]+cf[0]*tiltu*n[0]
    P=c+np.stack([primitive(z) for z in pt])
    result=np.stack([P[0],P[1],pt[0],P[2],pt[1],p*Tu],axis=1)
    return result,dict(upper_angular=chi/p,computed_angular=float(np.linalg.norm(Tu,axis=1).max()/p),
                       tilt=np.hypot(a[0,0,0],b[0,0,0]),phase=np.hypot(ay[0,0,0],by[0,0,0]))


def cutoff(o,x):
    import entire
    a=o.edges[1]+.16*o.lengths[1];b=o.edges[1]+.62*o.lengths[1]
    c=o.edges[4]-.49;d=o.edges[4]-.025
    if x<=a or x>=d:return 0.,0.,0.
    if x<b:
        w,wp,wpp=entire.quintic((x-a)/(b-a));return w,wp/(b-a),wpp/(b-a)**2
    if x<=c:return 1.,0.,0.
    w,wp,wpp=entire.quintic((d-x)/(d-c));return w,-wp/(d-c),wpp/(d-c)**2


def blend(A,B,w,wp,wpp):
    v=B-A;Y=A+w*v
    Y[:,1]+=wp*v[:,0];Y[:,3]+=wpp*v[:,0]+2*wp*v[:,1];Y[:,4]+=wp*v[:,2]
    return Y
