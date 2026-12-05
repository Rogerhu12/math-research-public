"""Directed two-jet transport for horizontal polar clipping and positive spherical radial compression."""
import numpy as np
from r939_enclose_cartesian_shared_hermite_cells_in_their_actual_nonuniform_periodic_parameter import I,iv,DOWN,UP,stack,vector,dot,cross


def union(a,b):
    return I(np.minimum(a.l,b.l),np.maximum(a.h,b.h))


def where(mask,a,b):
    a,b=iv(a),iv(b)
    return I(np.where(mask,a.l,b.l),np.where(mask,a.h,b.h))


def magnitude(X):
    return (X[:,0].sq()+X[:,1].sq()+X[:,2].sq()).sqrt()


def change(X,P,N,II,value,D,H):
    """II=-N dot X_ij; mixed second derivatives of the surface itself are not requested."""
    T=[D(v) for v in P]
    raw=cross(T[0],T[1]);length=magnitude(raw)
    unit=raw/length[:,None]
    gamma=dot(unit,D(N));curved=[]
    for (a,b),old in zip(((0,0),(0,1),(1,1)),II):
        curved.append(gamma*old-dot(unit,H(P[a],P[b])))
    return value,T,unit,curved


def scale(x,width):
    """Outward enclosure of the stored even-polynomial polar gauge and both ratio derivatives."""
    w=iv(width);u=(x-1)/(x+1)
    below=u.h<=-w.h;above=u.l>=w.h
    z=I(np.maximum(-1,np.minimum(1,(u/w).l)),np.maximum(-1,np.minimum(1,(u/w).h)))
    zp=z.sq();v=I(1)-zp
    F=I(.5)+I(15)/16*z*(I(1)-I(2)/3*zp+zp.sq()/5)
    G=w*z*F+w*I(5)/32*(v.sq()*v)
    M=I(1)+(I(1)+x)*G
    d=G+2*F/(I(1)+x)
    dd=I(15)/(4*w)*v.sq()/((I(1)+x).sq()*(I(1)+x))
    # A crossing interval may contain points on a neighboring constant or linear branch.
    crosses_l=(u.l<=-w.l)&(~below)
    crosses_h=(u.h>=w.l)&(~above)
    one=I(np.ones_like(x.l));zero=I(np.zeros_like(x.l))
    M=where(crosses_l,union(M,one),M);d=where(crosses_l,union(d,zero),d);dd=where(crosses_l,union(dd,zero),dd)
    M=where(crosses_h,union(M,x),M);d=where(crosses_h,union(d,one),d);dd=where(crosses_h,union(dd,zero),dd)
    M=where(below,one,where(above,x,M));d=where(below,zero,where(above,one,d));dd=where(below|above,zero,dd)
    # Positivity, monotonicity and convexity follow from the smooth average of max(1+t,(1-t)x).
    M=I(np.maximum(1,M.l),M.h);d=I(np.maximum(0,d.l),np.minimum(1,d.h));dd=I(np.maximum(0,dd.l),dd.h)
    inv=I(1)/M
    return inv,-d*inv.sq(),2*d.sq()*inv*inv.sq()-dd*inv.sq()


def horizontal(state,budget,width):
    X,P,N,II=state;r=(X[:,0].sq()+X[:,1].sq()).sqrt();z=X[:,2]
    # In the complete belt the horizontal radius is bounded away from zero.
    ur=vector(X[:,0]/r,X[:,1]/r,0);ut=vector(-ur[:,1],ur[:,0],0)
    inverse=I(1)/(budget.sq()-z.sq()).sqrt()
    qz=z*inverse*inverse.sq();qzz=inverse*inverse.sq()+3*z.sq()*inverse*inverse.sq().sq()
    v,d,dd=scale(r*inverse,width)
    def first(T):
        return inverse*dot(ur,T)+r*qz*T[:,2]
    def D(T):
        delta=d*first(T)
        return vector(v*T[:,0]+delta*X[:,0],v*T[:,1]+delta*X[:,1],T[:,2])
    def H(T,U):
        lT=first(T);lU=first(U)
        l2=inverse*dot(ut,T)*dot(ut,U)/r+qz*(dot(ur,T)*U[:,2]+dot(ur,U)*T[:,2])+r*qzz*T[:,2]*U[:,2]
        ds=dd*lT*lU+d*l2
        return vector(ds*X[:,0]+d*(lT*U[:,0]+lU*T[:,0]),ds*X[:,1]+d*(lT*U[:,1]+lU*T[:,1]),0)
    Y=vector(v*X[:,0],v*X[:,1],z)
    return change(X,P,N,II,Y,D,H)


def radial(state,start,width,slope):
    X,P,N,II=state;r=magnitude(X);e=X/r[:,None]
    z=(r-start)/width
    t=I(np.clip(z.l,0,1),np.clip(z.h,0,1));t2=t.sq()
    delta=I(1)-slope
    above=z.l>=1;below=z.h<=0
    # The quintic smoothstep has primitive 5t^4/2 - 3t^5 + t^6 on [0,1].
    p=t2.sq()*(I(5)/2-3*t+t2)
    f=start+width*(t-delta*p)
    fp=I(1)-delta*t*t2*(I(10)-15*t+6*t2)
    fpp=-delta*30*t2*(I(1)-t).sq()/width
    far=start+width*(I(1)+slope)/2+slope*(r-start-width)
    l=(z.l<=0)&(~below);h=(z.h>=1)&(~above)
    f=where(l,union(f,r),f);fp=where(l,union(fp,I(1)),fp);fpp=where(l,union(fpp,I(0)),fpp)
    f=where(h,union(f,far),f);fp=where(h,union(fp,slope),fp);fpp=where(h,union(fpp,I(0)),fpp)
    f=where(below,r,where(above,far,f));fp=where(below,1,where(above,slope,fp));fpp=where(below|above,0,fpp)
    b=f/r;bp=(fp-b)/r;bpp=(fpp-2*bp)/r
    # On the inner domain use exact scalar identity coefficients, including at the seam.
    b=where(below,1,b);bp=where(below,0,bp);bpp=where(below,0,bpp)
    def D(T):
        return T*b[:,None]+X*(bp*dot(e,T))[:,None]
    def H(T,U):
        a=dot(e,T);c=dot(e,U)
        radial2=bpp*a*c+bp*(dot(T,U)-a*c)/r
        return X*radial2[:,None]+(T*c[:,None]+U*a[:,None])*bp[:,None]
    return change(X,P,N,II,X*b[:,None],D,H)


def start_state(z,H,C,S):
    h,p,k,d,b,rho=H
    a=(I(1)+p.sq()).sqrt()
    X=vector(h*C-d*S,h*S+d*C,z)
    P=[vector(-S,C,0),vector(p*C/a,p*S/a,I(1)/a)]
    N=vector(C/a,S/a,-p/a)
    return X,P,N,[I(1)/(a*rho),-b/(a.sq()*rho),(b.sq()/rho-k)/(a*a.sq())]


def margins(state,r,theta):
    X,P,N,II=state;T,U=P
    e=dot(T,T);f=dot(T,U);g=dot(U,U)
    principal=[]
    for sign in (-1,1):
        i=e+sign*r*II[0];j=f+sign*r*II[1];k=g+sign*r*II[2]
        principal.extend((i,i*k-j.sq()))
    A,B,C,D,u,v=map(I,theta);center=X-N*r
    flux=N[:,0]*(A*center[:,0]+B*center[:,1]-u)+N[:,1]*(B*center[:,0]+C*center[:,1]-v)+N[:,2]*D*center[:,2]
    return principal+[flux]
