"""Common R1600 formulas with dependencies supplied by the original callers."""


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


def evaluate_r(L, ar, check_geom, e, square, data, co, si):
	r,k,z,u,w,a,a2,j,j2,up=data
	h=square(r)*k;ev=e*r*k
	X=(r*(1+e*h*co),-r*e*h*si/2,z+e*h*w*co/L)
	U=(1+e*h*a*co,-e*h*a*si/2,r*(-L/u+e*k*j*co))
	V=(-ar("1.5")*e*h*si,1,-2*ev*w*si/L)
	UU=(ev*a2*co,-ev*a2*si/2,-L/u-L*up/u**3+e*k*j2*co)
	UV=(-ar("1.5")*ev*(a-1)*si,0,-2*e*k*(j-w/L)*si)
	VV=(ev*(a-3)*co,-ev*(a+3)*si/2,-L/u+e*k*(j-4*w/L)*co)
	return check_geom(X,U,V,UU,UV,VV,1)


def scalar(np, x, k, B):
	t=np.tanh(x);u=1-t*t
	logcosh=np.logaddexp(x,-x)-np.log(2.)
	f=logcosh.copy() if np.ndim(logcosh) else logcosh
	# A separate physical mother has f' a convex combination of odd
	# powers; coefficients may have either sign when strict monotonicity holds.
	coeff=k
	powers=(3,5,7,9,11)
	f1=0*t;f2=0*t;f3=0*t
	f=0*t
	for coeff_i,a in zip(coeff,powers):
		base=logcosh
		for j in range(1,(a+1)//2):base=base-t**(2*j)/(2*j)
		f+=coeff_i*base
		f1+=coeff_i*t**a
		f2+=coeff_i*a*t**(a-1)*u
		f3+=coeff_i*a*((a-1)*t**(a-2)*u*u-2*t**a*u)
	v=-2*B*f1;vp=-2*B*f2;vpp=-2*B*f3
	Q=B*f2/2-B*B*f1*f1
	Qp=B*f3/2-2*B*B*f1*f2
	return np.exp(-2*B*f),v,vp,vpp,Q,Qp


def init(scalar, solve_ivp, self, k, B):
	self.k,self.B=k,B
	def rhs(x,y):
		a=scalar(x,k,B)[4]
		return y[1],-a*y[0],1/y[0]**2
	self.end=24/B
	self.ode=solve_ivp(rhs,(0,self.end),[1,0,0],dense_output=True,method="DOP853",
					   atol=1.2e-13,rtol=2e-12)
	if not self.ode.success:raise ValueError(self.ode.message)


def fields(scalar, self, x, L):
	k,B=self.k,self.B
	g,gp,I=self.ode.sol(x);r=1/g;u=gp/g
	h,v,vp,vpp,Q,Qp=scalar(x,k,B)
	up=-Q-u*u;upp=-Qp-2*u*up
	rp=-u*r;rpp=r*(u*u-up)
	a=r*h;ap=a*(v-u);app=a*((v-u)**2+vp-up)
	s=u-v/4;sp=up-vp/4;spp=upp-vpp/4
	b=h*s/L;bp=h*(v*s+sp)/L;bpp=h*((v*v+vp)*s+2*v*sp+spp)/L
	z=L*I;zp=L*r*r;zpp=-2*u*zp
	return r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp


def geometry(np, y, q, e):
	r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp=[v[:,None] for v in y]
	C=np.cos(2*q);S=np.sin(2*q)
	w=C-.5j*S
	H=r+e*a*w;H1=rp+e*ap*w;H11=rpp+e*app*w
	H2=1j*r-1.5*e*a*S;H22=-r-3*e*a*C-1.5j*e*a*S
	H12=1j*rp-1.5*e*ap*S
	Z=z+e*b*C;Z1=zp+e*bp*C;Z11=zpp+e*bpp*C
	Z2=-2*e*b*S;Z22=-4*e*b*C;Z12=-2*e*bp*S
	# Predicted outward normal is X_q cross X_x in this orientation.
	Nh=1j*(Z2*H1-Z1*H2)
	Nz=np.imag(np.conj(H2)*H1)
	area=np.sqrt(abs(Nh)**2+Nz*Nz)
	Nh=Nh/area;Nz=Nz/area
	dot=lambda h,z:np.real(np.conj(Nh)*h)+Nz*z
	support=dot(H,Z);D=2*np.max(np.hypot(abs(H),Z))
	E=abs(H1)**2+Z1*Z1;F=np.real(np.conj(H1)*H2)+Z1*Z2;G=abs(H2)**2+Z2*Z2
	l,m,n=dot(H11,Z11),dot(H12,Z12),dot(H22,Z22)
	half=(G*l-2*F*m+E*n)/(2*area**2);gauss=(l*n-m*m)/area**2
	curv=abs(half)+np.sqrt(np.maximum(0,half**2-gauss))
	# A weighted dilation gives a sufficient normal-offset support test on
	# the same world and is evaluated separately from principal curvature.
	xx=np.real(np.conj(Nh)*H);zz=Nz*Z;aa=abs(Nh)**2;bb=Nz*Nz
	betas=np.array([.12,.18,.25,.35,.5,.68,.84,1.,1.25,1.6,2.2,3.2,5.,8.])
	weighted=np.array([np.min((xx+t*zz)/(aa+t*bb)) for t in betas])
	ib=np.argmax(weighted)
	actual=2*e*np.max(np.sqrt(a[:,0]**2+b[:,0]**2))
	axis_K=(rp*zpp-zp*rpp)*zp/(r*(rp**2+zp**2)**2)
	wrong=float(np.max(np.where(axis_K<0,gauss,-np.inf)))
	return D,float(weighted[ib]),float(np.max(curv)),float(actual),float(betas[ib]),max(0.,wrong)


def coeff(Polynomial, comb, par):
	p=Polynomial([0.])
	t=Polynomial([0.,1.]);u=1-t
	for i,h in enumerate((*par,1.)):p+=h*comb(4,i)*t**i*u**(4-i)
	return tuple(p.coef)


def cap_transport_init(scalar, solve_ivp, self, k, B):
    self.k,self.B=k,B
    def rhs(x,y):
        a=scalar(x,k,B)[4]
        return y[1],-a*y[0],1/y[0]**2
    self.end=24/B
    self.ode=solve_ivp(rhs,(0,self.end),[1,0,0],dense_output=True,method="DOP853",
                       atol=1.2e-13,rtol=2e-12)
    if not self.ode.success:raise ValueError(self.ode.message)


def cap_transport_fields(scalar, self, x, L):
    k,B=self.k,self.B
    g,gp,I=self.ode.sol(x);r=1/g;u=gp/g
    h,v,vp,vpp,Q,Qp=scalar(x,k,B)
    up=-Q-u*u;upp=-Qp-2*u*up
    rp=-u*r;rpp=r*(u*u-up)
    a=r*h;ap=a*(v-u);app=a*((v-u)**2+vp-up)
    s=u-v/4;sp=up-vp/4;spp=upp-vpp/4
    b=h*s/L;bp=h*(v*s+sp)/L;bpp=h*((v*v+vp)*s+2*v*sp+spp)/L
    z=L*I;zp=L*r*r;zpp=-2*u*zp
    return r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp


def h_at(A, B, ar, bern, x, t):
    # f is even, f(0)=0, f'=t^3 times the Bernstein polynomial.
    v=x.cosh().log()
    f=A(0)
    for i,c in enumerate(bern):
        v-=t**(2*i+2)/(2*i+2)
        f+=ar(c)*v
    return (-2*B*f).exp()


def directed_geometry_march(A, absolute, factorial, finite, hull, jd, square, tabV, val, g, gp, I, x, dx):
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


def exact_latitudes_init(CubicSpline, Profile, coeff, cumulative_trapezoid, np, self):
	self.bern=(1.4375,.546,.502,.565)
	self.B,self.L,self.e=.5704,.2415,.332
	self.profile=Profile(coeff(self.bern),self.B)
	self.period=2*np.pi
	q=np.linspace(0,2*np.pi,16385)
	a=cumulative_trapezoid(self.speed(q),q,initial=0)
	self.mean=a[-1]/(2*np.pi)
	a/=self.mean
	self.grid=q[:-1];self.arcmat=a[:-1];self.cache={}
	self.arcl=CubicSpline(q,a-q,bc_type="periodic")
	self.inv=CubicSpline(a,q-a,bc_type="periodic")


def curve(CubicSpline, np, self, q, t):
	if t not in self.cache:
		v=self.grid
		turning=(1-t)*(v+np.arctan(1.5*self.e*np.sin(2*v)))+t*self.arcmat
		tangent=1j*self.speed(v)*np.exp(1j*turning)
		freqs=np.fft.fftfreq(len(v))*len(v)
		inv=np.zeros(len(v),dtype=complex);inv[1:]=1/(1j*freqs[1:])
		pos=np.fft.ifft(np.fft.fft(tangent)*inv)
		self.cache[t]=CubicSpline(np.r_[v,2*np.pi],np.r_[pos,pos[0]],bc_type="periodic")
	ar=q+self.arcl(q%(2*np.pi))
	turn=(1-t)*(q+np.arctan(1.5*self.e*np.sin(2*q)))+t*ar
	return self.cache[t](q%(2*np.pi)),1j*self.speed(q)*np.exp(1j*turn)


def sector(np, self, th, q, t):
	w=t*np.pi/4
	u=q+self.arcl(q%(2*np.pi))+w
	v=u+self.inv(u%(2*np.pi))
	vu=self.speed(q)/self.speed(v)
	s,c=np.sin(th)[:,None],np.cos(th)[:,None]
	chi=(1-s**4)**3
	cp=-12*s**3*c*(1-s**4)**2
	off=v-q-w
	return q+w+chi*off,cp*off,1+chi*(vu-1)


def data(np, self, th):
	x=np.arcsinh(np.tan(th))/self.B
	xp=1/(self.B*np.cos(th))
	return self.profile.fields(x,self.L),xp


def frozen_shift_scalar(np, x, k, B):
	t=np.tanh(x);u=1-t*t
	logcosh=np.logaddexp(x,-x)-np.log(2.)
	f=logcosh.copy() if np.ndim(logcosh) else logcosh
	# A separate physical mother has f' a convex combination of odd
	# powers; coefficients may have either sign when strict monotonicity holds.
	c,d=k
	coeff=np.array([1+c+d,-c-2*d,d])
	powers=(3,5,7)
	f1=0*t;f2=0*t;f3=0*t
	f=0*t
	for coeff_i,a in zip(coeff,powers):
		base=logcosh
		for j in range(1,(a+1)//2):base=base-t**(2*j)/(2*j)
		f+=coeff_i*base
		f1+=coeff_i*t**a
		f2+=coeff_i*a*t**(a-1)*u
		f3+=coeff_i*a*((a-1)*t**(a-2)*u*u-2*t**a*u)
	v=-2*B*f1;vp=-2*B*f2;vpp=-2*B*f3
	Q=B*f2/2-B*B*f1*f1
	Qp=B*f3/2-2*B*B*f1*f2
	return np.exp(-2*B*f),v,vp,vpp,Q,Qp


def frozen_shift_geometry(np, y, q, e):
	r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp=[v[:,None] for v in y]
	C=np.cos(2*q);S=np.sin(2*q)
	w=C-.5j*S
	H=r+e*a*w;H1=rp+e*ap*w;H11=rpp+e*app*w
	H2=1j*r-1.5*e*a*S;H22=-r-3*e*a*C-1.5j*e*a*S
	H12=1j*rp-1.5*e*ap*S
	Z=z+e*b*C;Z1=zp+e*bp*C;Z11=zpp+e*bpp*C
	Z2=-2*e*b*S;Z22=-4*e*b*C;Z12=-2*e*bp*S
	# Predicted outward normal is X_q cross X_x in this orientation.
	Nh=1j*(Z2*H1-Z1*H2)
	Nz=np.imag(np.conj(H2)*H1)
	area=np.sqrt(abs(Nh)**2+Nz*Nz)
	Nh=Nh/area;Nz=Nz/area
	dot=lambda h,z:np.real(np.conj(Nh)*h)+Nz*z
	support=dot(H,Z);D=2*np.max(np.hypot(abs(H),Z))
	E=abs(H1)**2+Z1*Z1;F=np.real(np.conj(H1)*H2)+Z1*Z2;G=abs(H2)**2+Z2*Z2
	l,m,n=dot(H11,Z11),dot(H12,Z12),dot(H22,Z22)
	half=(G*l-2*F*m+E*n)/(2*area**2);gauss=(l*n-m*m)/area**2
	curv=abs(half)+np.sqrt(np.maximum(0,half**2-gauss))
	# A weighted dilation gives a sufficient normal-offset support test on
	# the same world and is evaluated separately from principal curvature.
	xx=np.real(np.conj(Nh)*H);zz=Nz*Z;aa=abs(Nh)**2;bb=Nz*Nz
	betas=np.array([.12,.18,.25,.35,.5,.68,.84,1.,1.25,1.6,2.2,3.2,5.,8.])
	weighted=np.array([np.min((xx+t*zz)/(aa+t*bb)) for t in betas])
	ib=np.argmax(weighted)
	actual=2*e*np.max(np.sqrt(a[:,0]**2+b[:,0]**2))
	return D,float(weighted[ib]),float(np.max(curv)),float(actual),float(betas[ib])


def whiten(np, self, delta):
	a,b,c=self.target
	if delta.ndim==4:a,b,c=a[...,None],b[...,None],c[...,None]
	D=a*c-b*b
	U,V,W=delta
	p=U/a
	return np.stack((p,(V-b*p)/np.sqrt(D),(a*W-2*b*V+b*b*p)/D))


def eval(np, self, coef, jac):
	S=self.U+self.BU@coef;T=self.V+self.BV@coef
	if not jac:return self.whiten(self.gram(S,T)-self.target)
	prod=lambda X,Y:np.einsum("abc,abck->abk",X,Y)
	return self.whiten(np.stack((2*prod(S,self.BU),prod(S,self.BV)+prod(T,self.BU),2*prod(T,self.BV))))
