"""A whole radial annulus between two real inverse angular boundary charts."""
import numpy as np
import disks
# This is a distinct, widened exact saddle disk.
disks.A2=.30
PI=np.pi;O=disks.O
Z=disks.unit(disks.Q-O)
E=disks.unit(np.cross(Z,[0.,0.,1.]));F=np.cross(Z,E)
def const(v,ref):
    a=np.broadcast_to(v,np.shape(ref))
    return np.stack([a]+[np.zeros_like(a)]*5)
def mul(a,b):
    x,y,u,yy,yu,uu=a;v,t,s,tt,ts,ss=b
    return np.array([x*v,y*v+x*t,u*v+x*s,yy*v+2*y*t+x*tt,yu*v+y*s+u*t+x*ts,uu*v+2*u*s+x*ss])
def compose1(a,f,fp,fpp):
    x,y,u,yy,yu,uu=a;d=fp(x);dd=fpp(x)
    return np.array([f(x),d*y,d*u,d*yy+dd*y*y,d*yu+dd*y*u,d*uu+dd*u*u])
def inv(a):return compose1(a,lambda x:1/x,lambda x:-1/x**2,lambda x:2/x**3)
def exp(a):return compose1(a,np.exp,np.exp,np.exp)
def log(a):return compose1(a,np.log,lambda x:1/x,lambda x:-1/x**2)
def tanh(a):return compose1(a,np.tanh,lambda x:1-np.tanh(x)**2,lambda x:-2*np.tanh(x)*(1-np.tanh(x)**2))
def direct(h,r,u):
    """Compose a scalar native jet h(r,u) with two actual scalar material jets."""
    x,hr,hu,hrr,hru,huu=h;_,ry,ru,ryy,ryu,ruu=r;_,uy,uu,uyy,uyu,uuu=u
    return np.array([x,hr*ry+hu*uy,hr*ru+hu*uu,
        hr*ryy+hu*uyy+hrr*ry**2+2*hru*ry*uy+huu*uy**2,
        hr*ryu+hu*uyu+hrr*ry*ru+hru*(ry*uu+ru*uy)+huu*uy*uu,
        hr*ruu+hu*uuu+hrr*ru**2+2*hru*ru*uu+huu*uu**2])
def zc(mu):
    X=disks.surface(np.asarray(disks.A0),np.asarray(disks.A0),mu)[0]
    v=X-O;return ((v@E)+1j*(v@F))/(np.linalg.norm(v)-v@Z)
def native(r,u,mu,which):
    return disks.lower(r,u,mu) if which==0 else disks.upper(r,u)
def chart(r,u,mu,which,zc0):
    W=native(r,u,mu,which);W=np.moveaxis(W,-2,0).copy()
    W[0]-=O
    v=[W[...,j] for j in range(3)]
    rad=exp(.5*log(sum(mul(x,x) for x in v)))
    vx=W@E;vy=W@F;vz=W@Z
    numer=vx+1j*vy
    if which: p=mul(mul(numer,rad+vz),inv(mul(vx,vx)+mul(vy,vy)))
    else:p=mul(numer,inv(rad-vz))
    p[0]-=zc0;h=log(p)
    return h.real,h.imag,log(rad)
def unwrap(raw,anchor,u):
    n=np.floor(u/(2*PI));v=u-2*PI*n
    return np.where((v<2e-13)|(v>2*PI-2e-13),anchor-(v>PI)*2*PI,anchor-np.mod(anchor-raw,2*PI))-2*PI*n
def native_lift(r,u,mu,which,zc0,anchor):
    L,P,B=chart(r,u,mu,which,zc0);P[0]=unwrap(P[0],anchor,u)
    return L,P,B
def inverted(r,p,mu,which,zc0,anchor):
    """Solve the exact material angle for each requested world azimuth and differentiate twice."""
    # Choose the unique winding interval containing the prescribed lift.
    n=np.floor((anchor-p[0])/(2*PI))
    lo=2*PI*n;hi=lo+2*PI
    for _ in range(40):
        u=(lo+hi)/2
        X=native(r[0],u,mu,which)[...,0,:];v=X-O
        vc=(v@E)+1j*(v@F);vz=v@Z;norm=np.linalg.norm(v,axis=-1)
        zw=(vc*(norm+vz)/abs(vc)**2 if which else vc/(norm-vz))-zc0
        a=unwrap(np.angle(zw),anchor,u)
        lo=np.where(a>p[0],u,lo);hi=np.where(a>p[0],hi,u)
    u=(lo+hi)/2;L,P,B=native_lift(r[0],u,mu,which,zc0,anchor)
    # A final Newton step removes value error at the hardest collar angles.
    u=u+(p[0]-P[0])/P[2];L,P,B=native_lift(r[0],u,mu,which,zc0,anchor)
    gu=np.zeros_like(r);gu[0]=u
    gu[1:3]=(p[1:3]-P[1]*r[1:3])/P[2]
    d=direct(P,r,gu);gu[3:]=(p[3:]-d[3:])/P[2]
    return direct(L,r,gu),direct(B,r,gu),np.max(abs(p[0]-P[0]))
def annulus(y,theta,mu,bulge=0.,separator=True):
    yy,aa=np.meshgrid(y,theta,indexing='ij')
    return at(yy,aa,mu,bulge,separator)
def at(y,theta,mu,bulge=0.,separator=True):
    yy,aa=np.broadcast_arrays(y,theta);Y=const(0.,yy);Y[0]=yy;Y[1]=1
    U=const(0.,aa);U[0]=aa;U[2]=1
    one=const(1.,yy);zc0=zc(mu);delta=.06
    rl=one+delta*tanh(Y*(.9/delta));rh=one+delta*tanh((one-Y)*(2./delta))
    # quintic interpolation also fixes both entire position/metric boundary traces.
    chi=mul(mul(mul(Y,Y),Y),10*one+mul(Y,-15*one+6*Y))
    chi=mul(chi,inv(chi+np.exp(bulge)*(one-chi)))
    a0=chart(rl[0],np.zeros_like(aa),mu,0,zc0)[1][0]
    a1=chart(rh[0],np.zeros_like(aa),mu,1,zc0)[1][0]
    ll,lp,lb=native_lift(rl[0],aa,mu,0,zc0,a0);hl,hp,hb=native_lift(rh[0],aa,mu,1,zc0,a1)
    az=mul(one-chi,direct(lp,rl,U))+mul(chi,direct(hp,rh,U))
    li,bi,ei=inverted(rl,az,mu,0,zc0,a0)
    lo,bo,eo=inverted(rh,az,mu,1,zc0,a1)
    L=mul(one-chi,li)+mul(chi,lo);B=mul(one-chi,bi)+mul(chi,bo)
    lift=mul(Y,one-Y)
    z=exp(L+1j*az);zx=z.real.copy();zy=z.imag.copy();zx[0]+=zc0.real;zy[0]+=zc0.imag
    zz=mul(zx,zx)+mul(zy,zy);den=inv(one+zz)
    sig=[mul(den,2*E[i]*zx+2*F[i]*zy+Z[i]*(zz-one)) for i in range(3)]
    if separator:
        Pmark=disks.primary(mu);Qmark=disks.Q
        both=np.linalg.norm(Pmark-O)+np.linalg.norm(Qmark-O)
        dt=both+.025-4.12;major=4.12+.5*(dt+np.hypot(dt,.04))
        A=.5*major;d=(Pmark-Qmark)/(2*A);mid=.5*(Pmark+Qmark)
        v=O-mid;H=np.eye(3)-np.outer(d,d);c=A*A-.25*np.sum((Pmark-Qmark)**2)-v@H@v
        # c>0 follows from the strict focal sum inequality at O.
        alpha=one-mul(sum(d[i]*sig[i] for i in range(3)),sum(d[i]*sig[i] for i in range(3)))
        beta=sum((H@v)[i]*sig[i] for i in range(3))
        disc=mul(beta,beta)+c*alpha
        ray=mul(exp(.5*log(disc))-beta,inv(alpha))
        bump=64*mul(mul(lift,lift),lift)
        B+=mul(bump,log(ray)-B)
    er=exp(B)
    P=np.stack([mul(er,h) for h in sig],axis=-1);P[0]+=O
    # Physical azimuth/log-radius Jacobian. It has a strictly fixed sign in the theorem.
    det=L[1]*az[2]-L[2]*az[1]
    return np.moveaxis(P,0,-2),dict(max_inverse_angle_error=float(max(ei,eo)),
           min_fixed_azimuth_log_slope=float(np.min(det/az[2])),
           largest_azimuth_slope=float(az[2].max()),maximum_jacobian=float(det.max()),
           minimum_positive_world_radius=float(er[0].min()))
