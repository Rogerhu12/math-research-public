"""A closed trigonometric space curve, its nonradial generators and all six material derivatives."""
import numpy as np
from r938_nonconical_oval_and_two_implicit_material_derivatives import radial,normalized
from r938_full_closed_spherical_directrix_and_two_actual_wings import SL,SR,RL,RR,U

W=-U
R0=(RL+RR)/2

def density_params(q):
    d,psi,a3,b3,a4,b4,tilt=np.asarray(q)
    return (d*np.sin(psi),a3,a4),(d*np.cos(psi),b3,b4),psi,tilt

def scale(x,v):return np.asarray(x)[...,None]*v

def mode(c,s,k,p,n=0):
    # c cos(kp)+s sin(kp), ordinary nth angle derivative.
    sn,cs=np.sin(k*p),np.cos(k*p)
    return (k**n)*((c*cs+s*sn,c*(-sn)+s*cs,-c*cs-s*sn,c*sn-s*cs)[n%4])

def tangent(p,psi,sig,n):
    # Actual derivative of the product of three proper rotations.
    B=np.cos(sig/2)**2;A=np.sin(sig/2)**2
    co=A*np.cos(2*psi);si=A*np.sin(2*psi);amp=np.sin(sig)
    return np.stack((mode(0,-B,1,p,n)+mode(si,co,5,p,n),
                     mode(B,0,1,p,n)+mode(-co,si,5,p,n),
                     mode(amp*np.cos(psi),-amp*np.sin(psi),2,p,n)),axis=-1)

def density(p,q):
    c,s,psi,tilt=density_params(q)
    lam=p+0*np.asarray(q).sum()
    vals=[np.ones_like(lam),0*lam,0*lam]
    for k,C,S in zip((2,3,4),c,s,strict=True):
        sn,cs=np.sin(k*p),np.cos(k*p)
        lam=lam+(C*sn+S*(1-cs))/k
        vals[0]=vals[0]+C*cs+S*sn
        vals[1]=vals[1]+k*(-C*sn+S*cs)
        vals[2]=vals[2]-k*k*(C*cs+S*sn)
    return lam,*vals

def center(p,q):
    # Integrate each nonzero mode of the finite product aV directly. Coefficients
    # of the constant cancel in the z component by the shared phase psi.
    c,s,psi,tilt=density_params(q);A=np.sin(tilt/2)**2;B=np.cos(tilt/2)**2
    dtype=np.result_type(q,0.)
    cv={1:np.array([0,B,0],dtype=dtype),5:A*np.array([np.sin(2*psi),-np.cos(2*psi),0]),
        2:np.array([0,0,np.sin(tilt)*np.cos(psi)])}
    sv={1:np.array([-B,0,0],dtype=dtype),5:A*np.array([np.cos(2*psi),np.sin(2*psi),0]),
        2:np.array([0,0,-np.sin(tilt)*np.sin(psi)])}
    a=np.zeros((10,3),dtype=dtype);b=np.zeros_like(a)
    for n in (1,2,5):
        V,CV=sv[n],cv[n];a[n]+=CV;b[n]+=V
        for k,C,S in zip((2,3,4),c,s,strict=True):
            a[n+k]+=(C*CV-S*V)/2;b[n+k]+=(C*V+S*CV)/2
            a[abs(n-k)]+=(C*CV+S*V)/2
            if n!=k:b[abs(n-k)]+=np.sign(n-k)*(C*V-S*CV)/2
    out=np.zeros(np.shape(p)+(3,),dtype=dtype)
    for k in range(1,len(a)):
        out=out+(scale(np.sin(k*p),a[k])-scale(np.cos(k*p),b[k]))/k
    return (W*R0)*out

def dot(x,y):return np.sum(x*y,axis=-1)

def components(p,q,full=True):
    _,_,psi,sig=density_params(q)
    lam,a,ap,app=density(p,q)
    V=tangent(p,psi,sig,0);v1=tangent(p,psi,sig,1);v2=tangent(p,psi,sig,2)
    g=np.sqrt(dot(v1,v1));gp=dot(v1,v2)/g
    e=v1/g[...,None];b=np.cross(V,e);tors=dot(b,v2)/g
    h=W*a/g;hp=(W*ap-h*gp)/g;z=np.sqrt(1-h*h)
    k=hp/(g*z*z)-tors/(g*z)
    if not full:return lam,k
    v3=tangent(p,psi,sig,3);gpp=(dot(v2,v2)+dot(v1,v3)-gp*gp)/g
    tp=dot(b,v3)/g-2*tors*gp/g
    hpp=(W*app-2*hp*gp-h*gpp)/g;zp=-h*hp/z
    kt=(hpp-hp*(gp/g+2*zp/z))/(g*z*z)-(tp-tors*(gp/g+zp/z))/(g*z)
    T=scale(h,e)+scale(z,b)
    T1=scale(-h*g,V)+scale(hp-z*tors,e)+scale(zp+h*tors,b)
    return (lam,a,k,kt,T,V,T1,v1,np.cross(T,V),g*z/a)

def inverse_value(p,r,q):
    p,r=np.broadcast_arrays(p,r);real=np.asarray(q).real
    def mark(x):
        L,k=components(x,real,False);t=np.arctan(k);sinarg=(R0/r)*np.sin(t)
        if np.any(abs(sinarg)>=1):raise ValueError('the physical line misses this complete material circle')
        return L+(t-np.arcsin(sinarg))/W
    lo=p-2*np.pi;hi=p+2*np.pi
    if np.any(mark(lo)>p) or np.any(mark(hi)<p):raise ValueError('nonmonotone branch or missing true angle lift')
    for _ in range(49):
        mid=(lo+hi)/2;b=mark(mid)<p;lo=np.where(b,mid,lo);hi=np.where(b,hi,mid)
    t=(lo+hi)/2
    # Continue the same real root analytically for a spatial complex-step column.
    # The straight-line defining equation also removes the residual of bisection.
    for _ in range(2):
        L,a,k,kt,*_=components(t,q);sn=np.sin(W*(p-L));cs=np.cos(W*(p-L))
        F=r*(sn-k*cs)+R0*k
        Ft=-W*r*a*(cs+k*sn)+kt*(R0-r*cs)
        if np.any(abs(Ft)<1.e-12):raise ValueError('zero angular derivative on the chosen branch')
        t=t-F/Ft
    return t

def line(p,q):
    L,a,k,kt,T,V,T1,V1,N,n=components(p,q)
    return dict(center=center(p,q),T=T,V=V,N=N,H=T-scale(k,V),lam=L,k=k,kt=kt/a,n=n,theta=p)

def native(s,p,q):
    s,p=np.broadcast_arrays(s,p);r,rs,rss=radial(s)
    t=inverse_value(p,r,q);L,a,k,kt,T,V,T1,V1,N,n=components(t,q)
    sn=np.sin(W*(p-L));cs=np.cos(W*(p-L))
    v=(R0*R0-r*r)/(R0+np.sqrt(r*r+(r*r-R0*R0)*k*k))
    X=center(t,q)+scale(v,T-scale(k,V))
    Ft=-W*r*a*(cs+k*sn)+kt*(R0-r*cs)
    tr=-(sn-k*cs)/Ft;tp=-W*r*(cs+k*sn)/Ft
    deltar=-W*a*tr;deltap=W*(1-a*tp)
    A=scale(cs,T)-scale(sn,V);B=scale(sn,T)+scale(cs,V)
    A1=scale(cs,T1)-scale(sn,V1);B1=scale(sn,T1)+scale(cs,V1)
    return np.stack((X,scale(-rs,A),scale(W*r,B),
        scale(-rss,A)-scale(rs*rs,scale(tr,A1)-scale(deltar,B)),
        scale(-rs,scale(tp,A1)-scale(deltap,B)),
        scale(W*r,scale(tp,B1)+scale(deltap,A))),axis=-2)

def registered(s,p,coef,c):
    from r938_ranges_for_the_spatial_middle_curve_and_its_ruling_angles import safe
    safe(coef)
    T=np.array(c['T']);n=np.array(c['source_normal']);W0=np.array(c['source'])
    offset=c['oval_roll'];at=native(np.array(c['s0']),np.array(offset),coef)
    a=normalized(at[1]);b=normalized(at[2]-(at[2]@a)*a)
    M=np.stack((a,b,np.cross(a,b))).T@np.stack((T,np.cross(n,T),n))
    if c['parity']==-1:M=M@(np.eye(3)-2*np.outer(n,n))
    actual=native(s,p-c['p0']+offset,coef)@M
    actual[...,0,:]+=W0-at[0]@M
    return actual
