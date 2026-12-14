"""Shared material formulas, with original caller dependencies passed explicitly."""


def h_at(A, B, ar, bern, x, t):
    # f is even, f(0)=0, f'=t^3 times the Bernstein polynomial.
    v=x.cosh().log()
    f=A(0)
    for i,c in enumerate(bern):
        v-=t**(2*i+2)/(2*i+2)
        f+=ar(c)*v
    return (-2*B*f).exp()


def march(A, absolute, factorial, finite, hull, jd, square, tabV, val, g, gp, I, x, dx):
    zero=A(0);t=x.tanh();box=hull(t,(x+dx).tanh());v=val(tabV,box)
    av=absolute(v)
    M=(absolute(g)+dx*absolute(gp))/(1-dx*dx*av/2)
    tau=hull(zero,dx)
    gc=g+tau*gp+hull(-M*av,M*av)*dx*dx/2
    if not gc>0:raise ValueError("inverse radius")
    dc=gp+tau*v*gc
    zc=I+tau/square(gc)
    gs=sum(dx**j*jd(j,t,g,gp)/factorial(j) for j in range(5))
    ds=sum(dx**j*jd(j+1,t,g,gp)/factorial(j) for j in range(5))
    gs+=dx**5*jd(5,box,gc,dc)/120
    ds+=dx**5*jd(6,box,gc,dc)/120
    In=I+dx/g**2-dx**2*gp/g**3+dx**3*(6*square(dc)/gc**4-2*v/gc**2)/6
    return (finite(gs),finite(ds),finite(In)),(gc,dc,zc,box,hull(x,x+dx))


def check_geom(C, R, beta, cross, dot, norm2, square, X, U, V, UU, UV, VV, sign):
    N=cross(U,V)
    N=tuple(sign*v for v in N)
    n2=norm2(N)
    if not n2>0:return False
    area=n2.sqrt()
    if not (X[0]*N[0]+X[1]*N[1]+beta*X[2]*N[2])*area>R*(square(N[0])+square(N[1])+beta*square(N[2])):return False
    g0=norm2(U);g1=dot(U,V);g2=norm2(V)
    k0,k1,k2=[dot(N,W)/area for W in (UU,UV,VV)]
    for sign in (-1,1):
        a=C*g0+sign*k0;b=C*g1+sign*k1;c=C*g2+sign*k2
        if not (a>0 and c>0 and a*c>square(b)):return False
    return True


def cap_fields(B, L, h_at, phi_val, square, cell):
    g,gp,I,t,x=cell
    u=gp/g;r=1/g;h=h_at(x,t);p=B*phi_val(0,t);pp=B*phi_val(1,t);ppp=B*phi_val(2,t)
    Q=pp/2-square(p);qp=ppp/2-2*p*pp
    up=-Q-square(u);upp=-qp-2*u*up
    w=u+p/2;wp=up+pp/2;wpp=upp+ppp/2
    a=r*h; b=h*w/L
    rp=-u*r;rpp=r*(square(u)-up);ap=-a*(u+2*p)
    app=a*(square(u+2*p)-up-2*pp);bp=h*(wp-2*p*w)/L
    bpp=h*(wpp-4*p*wp+(4*square(p)-2*pp)*w)/L
    z=L*I;zp=L*square(r);zpp=-2*u*zp
    data=(r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp)
    V2=1+square(gp/L);eta=-h*(gp+2*p*g)/L
    return data,(Q,p,3*h*V2,eta,V2,h,b/r)


def label_ok(ar, e, hi, lo, square, lbl, co, si):
    Q,p,T,eta,V2,h,br=lbl
    if hi(Q)<=0:return True
    si2=square(si);co2=square(co)
    D=1+e**2*(square(eta)*co2+(ar("2.25")*square(h)+4*square(br))*si2)
    H=1+e**2*square(eta)*si2/(4*V2)
    # Strict all-angle sufficient test independent of the sign of Q.
    if e*H*T<D:return True
    if lo(Q)>0:
        return square(e*H*T)*(Q*co2-square(p)*si2)<Q*square(D)
    return False


def evaluate_x(ar, check_geom, e, data, co, si):
    r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp=data
    X=(r+e*a*co,-e*a*si/2,z+e*b*co)
    U=(rp+e*ap*co,-e*ap*si/2,zp+e*bp*co)
    V=(-ar("1.5")*e*a*si,r,-2*e*b*si)
    UU=(rpp+e*app*co,-e*app*si/2,zpp+e*bpp*co)
    UV=(-ar("1.5")*e*ap*si,rp,-2*e*bp*si)
    VV=(-r-3*e*a*co,-ar("1.5")*e*a*si,-4*e*b*co)
    return check_geom(X,U,V,UU,UV,VV,-1)


def polar_data(B, L, phi_val, square, r, k, z, t, u):
    p=B*phi_val(0,t);pp=B*phi_val(1,t);ppp=B*phi_val(2,t)
    Q=pp/2-square(p);qp=ppp/2-2*p*pp
    up=-Q-square(u);w=u+p/2;wp=up+pp/2;wpp=-qp-2*u*up+ppp/2
    A1=1+2*p/u
    A2=2*p*A1/u-2*(pp*u-p*up)/u**3
    j=(2*p*w-wp)/(L*u)
    jp=(2*pp*w+2*p*wp-wpp)/(L*u)-j*up/u
    j2=(2*p/u-1)*j-jp/u
    return r,k,z,u,w,A1,A2,j,j2,up
