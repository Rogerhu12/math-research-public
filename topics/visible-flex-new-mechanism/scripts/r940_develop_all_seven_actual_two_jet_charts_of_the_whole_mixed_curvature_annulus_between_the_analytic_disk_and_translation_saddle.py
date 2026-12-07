"""Seven registered charts for every point of the actual positive-disk/saddle exterior annulus."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.special import ellipeinc
import deep
from deep import rat,box,sq,norm,dot,parms
from flint import arb as A
OUT=Path('charts');OUT.mkdir(exist_ok=True)
class J:
    __array_priority__=1000
    def __init__(self,v,x=0,u=0,xx=0,xu=0,uu=0):self.v,self.x,self.u,self.xx,self.xu,self.uu=v,x,u,xx,xu,uu
    def __add__(a,b):
        b=j(b);return J(*[p+q for p,q in zip(a.all(),b.all())])
    __radd__=__add__
    def __neg__(a):return J(*[-x for x in a.all()])
    def __sub__(a,b):return a+-j(b)
    def __rsub__(a,b):return j(b)+-a
    def __mul__(a,b):
        b=j(b);return J(a.v*b.v,a.x*b.v+a.v*b.x,a.u*b.v+a.v*b.u,
            a.xx*b.v+2*a.x*b.x+a.v*b.xx,a.xu*b.v+a.x*b.u+a.u*b.x+a.v*b.xu,a.uu*b.v+2*a.u*b.u+a.v*b.uu)
    __rmul__=__mul__
    def __truediv__(a,b):
        b=j(b);return a*b.un(1/b.v,-1/b.v**2,2/b.v**3)
    def __rtruediv__(a,b):return j(b)/a
    def un(a,v,f,g):return J(v,f*a.x,f*a.u,f*a.xx+g*a.x*a.x,f*a.xu+g*a.x*a.u,f*a.uu+g*a.u*a.u)
    def all(a):return [a.v,a.x,a.u,a.xx,a.xu,a.uu]
def j(a):return a if isinstance(a,J) else J(a)
def sn(a):return a.un(np.sin(a.v),np.cos(a.v),-np.sin(a.v))
def cs(a):return a.un(np.cos(a.v),-np.sin(a.v),-np.cos(a.v))
def rt(a):
    v=np.sqrt(a.v);return a.un(v,.5/v,-.25/v**3)
def at(y,x):
    z=x.v+1j*y.v;zx=x.x+1j*y.x;zu=x.u+1j*y.u
    return J(np.arctan2(y.v,x.v),(zx/z).imag,(zu/z).imag,
      ((x.xx+1j*y.xx)/z-(zx/z)**2).imag,((x.xu+1j*y.xu)/z-zx*zu/z**2).imag,((x.uu+1j*y.uu)/z-(zu/z)**2).imag)
def ds(v,w):return sum(a*b for a,b in zip(v,w))
def cross(v,w):return [v[1]*w[2]-v[2]*w[1],v[2]*w[0]-v[0]*w[2],v[0]*w[1]-v[1]*w[0]]
def un(v):
    d=rt(ds(v,v));return [w/d for w in v]
def add(a,b,s=1):return [p+s*q for p,q in zip(a,b)]
def scale(v,k):return [w*k for w in v]
def ell(x,k):
    a=np.sqrt(1-(k*np.sin(2*x.v))**2);return x.un(ellipeinc(2*x.v,k*k)/2,a,-2*k*k*np.sin(2*x.v)*np.cos(2*x.v)/a)
def curve(t,u):
    l=6-17*t/3;c=l+1/l;H=1/16;Q=.054;e=1-Q*Q;R=.465;b=1.85;cz=-1.12+.60*t
    x=Q*cs(u);y=Q*sn(u);px=-y;py=x;z=l*x*x+y*y/l;zp=2*(l*x*px+y*py/l)
    d=1-c*z;w=rt(d);wp=(-c/2)*zp/w
    F=[32*x*(1-Q*Q/3-2*z*l/3),32*y*(1-Q*Q/3-2*z/(3*l)),-64/3*z*(1+w+d)/(1+w)]
    N=[2*l*x*w/e,2*y*w/(l*e),2*d/e-1];Np=[2*l*(wp*x+w*px)/e,2*(wp*y+w*py)/(l*e),-2*c*zp/e]
    D=un(cross(Np,N));C=add(F,N,-R);C[2]=C[2]-cz;du=ds(D,C);length=-du+rt(du*du+b*b-ds(C,C))
    P=add(C,D,length);B=scale(P,1/b);P[2]=P[2]+cz
    return F,N,D,length,P,B
def bottom(t,x,y):
    m=10-9.9*t;h=3.23-1.85*t;v=np.pi/8+2.25*t;s=.92;e=.06
    p=e*sn(2*x);q=-e*sn(2*y);a=rt(1-m*m*p*p);b=rt(1-q*q/(m*m));d=rt(1-p*p*q*q)
    def rotate(z):return [np.cos(v)*z[0]-np.sin(v)*z[1],np.sin(v)*z[0]+np.cos(v)*z[1],z[2]]
    F=[s*ell(x,m*e),s*ell(y,e/m),s*e/2*(m*(1-cs(2*x))-(1-cs(2*y))/m)-h]
    N=[m*p*b/d,a*q/(m*d),-a*b/d]
    return rotate(F),rotate(N)
def lo_raw(t,rr,v):
    F,N=bottom(t,rr*cs(v),rr*sn(v));C=add(F,N,-.465);C[2]=C[2]-(-1.12+.6*t)
    return C,ds(C,C)-1.85**2
def low(t,u):
    ofs=(u.v/(2*np.pi)+3/8)%1*4;side=np.floor(ofs).astype(int);z=J(2*(ofs-side)-1,4*u.x/np.pi,4*u.u/np.pi,4*u.xx/np.pi,4*u.xu/np.pi,4*u.uu/np.pi)
    def choose(vals):return J(*[np.choose(side,np.broadcast_arrays(*[j(p).all()[a] for p in vals],side)[:4]) for a in range(6)])
    x=choose([.72*z,.72,-.72*z,-.72]);y=choose([-.75,.75*z,.75,-.75*z]);v=at(y,x);r0=rt(x*x+y*y)
    a=r0.v.copy();b=np.full_like(a,3.0)
    for _ in range(44):
        md=(a+b)/2
        # Bisection uses the original actual graph formula with vectorized elliptic integrals.
        phase=10-9.9*t;h=3.23-1.85*t
        rx=md*np.cos(v.v);ry=md*np.sin(v.v);p=.06*np.sin(2*rx);q=-.06*np.sin(2*ry)
        aa=np.sqrt(1-(phase*p)**2);bb=np.sqrt(1-(q/phase)**2);dd=np.sqrt(1-(p*q)**2)
        ax=.46*ellipeinc(2*rx,(phase*.06)**2)-.465*phase*p*bb/dd
        ay=.46*ellipeinc(2*ry,(.06/phase)**2)-.465*aa*q/(phase*dd)
        az=.92*.03*(phase*(1-np.cos(2*rx))-(1-np.cos(2*ry))/phase)-h+.465*aa*bb/dd-(-1.12+.6*t)
        inside=ax*ax+ay*ay+az*az<1.85**2;a=np.where(inside,md,a);b=np.where(inside,b,md)
    rr=J((a+b)/2);cp,g=lo_raw(t,J(rr.v,1),J(v.v));slope=g.x
    if np.min(slope)<.15:raise ValueError('lower intersection transversality')
    for _ in range(3):
        cp,g=lo_raw(t,rr,v);rr=rr-g/slope
    cp,g=lo_raw(t,rr,v);F,N=bottom(t,rr*cs(v),rr*sn(v));B=scale(cp,1/1.85);cp[2]=cp[2]+(-1.12+.6*t)
    return v,r0,rr,cp,B,N,slope
def slerp(x,n,m):
    d=ds(n,m);w=add(m,n,-d);s=rt(ds(w,w));a=at(s,d)
    return add(scale(n,cs(x*a)),scale(w,sn(x*a)/s))
def raw_sky(B):
    h=rt(B[0]*B[0]+B[1]*B[1]);ph=at(B[1],B[0]);th=at(h,B[2])
    ph.v=np.unwrap(ph.v,axis=-1)
    return ph,th
def sky(ph,th):
    st=sn(th);return [st*cs(ph),st*sn(ph),cs(th)]
def arrays(Y,shape):
    return np.stack([np.stack([np.broadcast_to(j(v).all()[k],shape) for v in Y],axis=-1) for k in range(6)],axis=-2)
def patches(t,n,m):
    u=np.arange(m)*2*np.pi/m;U=J(u[None,:],u=np.ones((1,m)));x=J(np.linspace(0,1,n+1)[:,None],x=np.ones((n+1,1)))
    F,N,D,L,P,B=curve(t,U);v,r0,rr,Q,C,N2,slope=low(t,U)
    p1,t1=raw_sky(B);p2,t2=raw_sky(C)
    # The chosen intermediate latitudes are parameter conventions. Each of
    # the three bands lies on the same exact sphere of radius b+R.
    a=np.max(t1.v);b=np.min(t2.v)
    if b-a<=.02:raise ValueError(('spherical gap',t,a,b))
    v1=a+.12*(b-a);v2=b-.12*(b-a);cz=-1.12+.6*t
    def sphere(hh,qq):
        nn=sky(hh,qq);yy=scale(nn,2.315);yy[2]=yy[2]+cz;return yy,nn
    g0=add(F,D,x*L);o=slerp(x,N,B)
    y2,n2=sphere(p1,(1-x)*t1+x*v1)
    # Select consistent azimuth lifts before the central twist.
    p2.v+=2*np.pi*round(float((np.pi/8+2.25*t-(p2.v[0,0]-p1.v[0,0]))/(2*np.pi)))
    y3,n3=sphere((1-x)*p1+x*p2,(1-x)*v1+x*v2);y4,n4=sphere(p2,(1-x)*v2+x*t2)
    o2=slerp(x,C,N2)
    rad=(1-x)*rr+x*r0;y6,n6=bottom(t,rad*cs(v),rad*sn(v))
    z=[(g0,N),(add(P,o,.465),o),(y2,n2),(y3,n3),(y4,n4),(add(Q,o2,.465),o2),(y6,n6)]
    W=np.stack([arrays(Y,(n+1,m)) for Y,nn in z]);normal=np.stack([arrays(nn,(n+1,m))[...,0,:] for Y,nn in z])
    T=W[...,1:3,:];g=T@T.swapaxes(-1,-2);bii=np.stack([np.sum(W[...,j,:]*normal,axis=-1) for j in (3,4,5)],axis=-1)
    ii=np.stack((bii[...,[0,1]],bii[...,[1,2]]),axis=-2);curv=np.linalg.eigvals(np.linalg.solve(g,ii)).real
    top_min=np.min(p1.u);bottom_min=np.min(p2.u)
    return W,normal,g,ii,curv,dict(top_azimuth_speed=float(top_min),lower_azimuth_speed=float(bottom_min),
        true_latitude_gap=float(b-a),minimum_lower_intersection_slope=float(np.min(slope)),min_developable_length=float(L.v.min()),
        position_seam=float(np.max(np.abs(W[:-1,-1,:,0]-W[1:,0,:,0]))),normal_seam=float(np.max(np.abs(normal[:-1,-1]-normal[1:,0]))),
        max_normal_tangent=float(np.abs(np.einsum('...cd,...d->...c',T,normal)).max()),
        min_gram_eigen=float(np.linalg.eigvalsh(g).min()),max_principal=float(np.abs(curv).max()),area=float(np.trapezoid(np.sqrt(np.linalg.det(g)),dx=1/n,axis=1).sum()*2*np.pi/m))

def lower_certificate(t,f,g):
    l,m,h,cz,b=parms(t);aa=deep.I
    if not(m>0 and m*deep.E<1 and deep.E/m<1):return False
    r=3*f;u=A.pi()*g/2;co=u.cos();si=u.sin();x=r*co;y=r*si
    F,N,vel=deep.base.sadd(t,x,y,12);R=deep.R;S=deep.S;E=deep.E
    C=[w-R*v-(cz if k==2 else 0) for k,(w,v) in enumerate(zip(F,N))]
    eq=sum(sq(z) for z in C)-b*b
    if eq>0 or eq<0:return True
    p=E*(2*x).sin();q=-E*(2*y).sin();px=2*E*(2*x).cos();qy=-2*E*(2*y).cos()
    a=(1-sq(m*p)).sqrt();bb=(1-sq(q/m)).sqrt();d=(1-sq(p*q)).sqrt()
    ax=-m*m*p*px/a;by=-q*qy/(m*m*bb)
    kx=p*px*q*q/d**2;ky=q*qy*p*p/d**2
    NX=[z/d+kx*n for z,n in zip([m*px*bb,ax*q/m,-ax*bb],N)]
    NY=[z/d+ky*n for z,n in zip([m*p*by,a*qy/m,-a*by],N)]
    X=[v-R*n for v,n in zip([S*a,0,S*m*p],NX)];Y=[v-R*n for v,n in zip([0,S*bb,S*q/m],NY)]
    ar=[co*a+si*b for a,b in zip(X,Y)];au=[r*(-si*a+co*b) for a,b in zip(X,Y)]
    gr=dot(C,ar);gu=dot(C,au);qx=gr*au[0]-gu*ar[0];qy=gr*au[1]-gu*ar[1]
    return gr>rat(1,5) and C[0]*qy-C[1]*qx>rat(1,40)
def look(t,n,m):
    W,N,G,II,k,stats=patches(t,n,m)
    if not(stats['position_seam']<1e-9 and stats['normal_seam']<1e-9 and stats['max_normal_tangent']<1e-9 and
           stats['min_gram_eigen']>0 and stats['max_principal']<1/.465+.001):raise ValueError(str(stats))
    X=np.concatenate((W[0,:,:,0],*[W[i,1:,:,0] for i in range(1,7)]),axis=0)
    ids=np.arange(X.shape[0]*m).reshape(-1,m);nr=np.roll(ids,-1,axis=1);a,b,c,d=ids[:-1].ravel(),ids[1:].ravel(),nr[:-1].ravel(),nr[1:].ravel()
    face=np.vstack((np.c_[a,b,c],np.c_[c,b,d]))
    u=np.arange(m)*2*np.pi/m;gram=np.stack([np.linalg.det(g) for g in G])
    return W,N,G,II,k,X,face,stats
def main():
    arg=sys.argv[1]
    if arg=='lower':
        report=deep.base.sweep(lower_certificate,'top')
    else:
        t=float(arg);report={}
        for n,m in [(10,64),(20,128),(40,256)]:
            W,N,G,ii,k,X,face,stats=look(t,n,m);report[str(m)]=stats
            if m==256:np.savez_compressed(OUT/'entire-real-complement-seven-physical-charts.npz',W=W,N=N,G=G,II=ii,k=k,world=X,
                   faces=face,annulus_uvw=np.array([n,m]),upper_world=W[0,0,:,0],lower_world=W[-1,-1,:,0],phase=t)
    print(json.dumps(report,indent=2));(OUT/'seven-real-charts.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
