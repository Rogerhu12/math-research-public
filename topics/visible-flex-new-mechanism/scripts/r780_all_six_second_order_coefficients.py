"""Full six physical order-two coefficients on one real material subcell.

Horizontal vectors are x+iy. Both horizontal and vertical fields are stored by
their complex Fourier coefficients exp(i n phi). Each scalar coefficient uses
the same outward decimal arithmetic as the genuine original cap.
"""
from r734_true_dyadic_tail import I,ONE,ZERO,monotone_trans
from r780_global_two_boundary_shape import polar_modes


class Radial:
    def __init__(self,v=0,r=0):
        self.v,self.r=I(v),I(r)
    def __add__(self,u):
        u=cast(u);return Radial(self.v+u.v,self.r+u.r)
    __radd__=__add__
    def __neg__(self):return Radial(-self.v,-self.r)
    def __sub__(self,u):return self+-cast(u)
    def __rsub__(self,u):return cast(u)+-self
    def __mul__(self,u):
        u=cast(u);return Radial(self.v*u.v,self.r*u.v+self.v*u.r)
    __rmul__=__mul__
    def __truediv__(self,u):
        u=cast(u);return Radial(self.v/u.v,(self.r-self.v*u.r/u.v)/u.v)
    def __rtruediv__(self,u):return cast(u)/self


def cast(x):return x if isinstance(x,Radial) else Radial(x)
def addz(x,y):return x[0]+y[0],x[1]+y[1]
def mulz(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]


class Series:
    def __init__(self,terms):self.terms=terms
    def __add__(self,q):
        q=series(q);terms=dict(self.terms)
        for k,z in q.terms.items():terms[k]=addz(terms.get(k,(0,0)),z)
        return Series(terms)
    __radd__=__add__
    def __neg__(self):return Series({k:(-z[0],-z[1]) for k,z in self.terms.items()})
    def __sub__(self,q):return self+-series(q)
    def __rsub__(self,q):return series(q)+-self
    def __mul__(self,q):
        q=series(q);out={}
        for (i,n),x in self.terms.items():
            for (j,m),y in q.terms.items():
                if i+j<=2:
                    k=(i+j,n+m);out[k]=addz(out.get(k,(0,0)),mulz(x,y))
        return Series(out)
    __rmul__=__mul__
    def angle(self):
        return Series({(j,n):(-n*z[1],n*z[0]) for (j,n),z in self.terms.items() if n})


def series(v):return v if isinstance(v,Series) else Series({(0,0):(cast(v),cast(0))})
def harmonic(k,n,z,sine):
    a=cast(z)/2;zero=cast(0)
    return Series({(k,n):(zero,-a) if sine else (a,zero),
                   (k,-n):(zero,a) if sine else (a,zero)})


def physical_six(rec,Wr,nonres,beta,mean_x,mean_z):
    """All entries enclose the coefficient at every r in the supplied subcell."""
    first,second=polar_modes(rec,Wr,nonres,beta)
    r,w,wp=(I(*rec[k]) for k in ('rad','w','wp'));m=monotone_trans(1+w*w,'sqrt')
    mr=w*wp/m
    mu=ONE-1/m;g=wp/(m*w);h=m/r;t=m/(1+m)
    mass=Radial(m,mr);slope=Radial(w,wp);radius=Radial(r,1);unit=series(1)
    Mu=1-1/mass;ratio=(mass-1)/(mass+1)
    B0,D0=series(0),series(0);B1,D1=series(0),series(0)
    for order,coeff in ((1,first),(2,second)):
        for j,(b,d) in coeff.items():
            q=ZERO if order==1 else I(*rec['Q'][str(j)])
            br=(m+1)*wp*(d-b)/(m*m*w)
            dr=-(g+h)*(d/m+mu*b)+h*t*j*j*b+q
            hb=harmonic(order,j,Radial(b,br),order==2);hd=harmonic(order,j,Radial(d,dr),order==2)
            B0+=hb;D0+=hd
            if order==1:B1+=hb;D1+=hd
    # Compose every original material quantity with xi(phi), through actual order two.
    Bx=B0.angle()-D1*B1.angle().angle()
    De=D0-D1*D1.angle()
    Al=D0*(1-Mu)+B0*Mu
    Al1=D1*(1-Mu)+B1*Mu
    Al=Al-D1*Al1.angle()
    ii=Series({(0,0):(cast(0),cast(1))});er=Series({(0,1):(cast(1),cast(0))})
    ep=er*(1-ii*De-De*De*cast(I('.5')))
    co=1-Al*Al*cast(I('.5'))
    projected=series(1-Mu)-Bx*Mu
    shape=1+Bx*((1-ratio)/2)-Bx*Bx*(ratio/2+(1-ratio)*(1-ratio)/8)
    P=(ep*(co*projected+ii*Al),shape*co*(slope/mass))
    T=(ep*(-projected*Al+ii*co),-shape*Al*(slope/mass))
    def coeff(S,der=0):
        return {n:(z[0].r,z[1].r) if der else (z[0].v,z[1].v) for (j,n),z in S.terms.items() if j==2}
    def pack(row):return {str(n):[v.bounds() for v in z] for n,z in sorted(row.items())}
    full=[[] for _ in range(6)];residual=[]
    for i,(p,tg,translation) in enumerate(zip(P,T,(mean_x,mean_z))):
        pr=p*mass;rt=tg*radius
        theta=coeff(rt);position={n:(z[1]/n,-z[0]/n) for n,z in theta.items() if n}
        position[0]=(translation,ZERO)
        for dest,value in zip(full,(position,coeff(pr),theta,coeff(pr,1),coeff(pr.angle()),coeff(rt.angle()))):
            dest.append(pack(value))
        # Exact order-two closure at fixed true phi, independently checked via both derivatives.
        defect=coeff(rt,1);other=coeff(pr.angle())
        merged={n:tuple(x-y for x,y in zip(defect.get(n,(ZERO,ZERO)),other.get(n,(ZERO,ZERO))))
                for n in set(defect)|set(other)}
        residual.append(dict(all_coefficients_contain_zero=all(v.lo<=0<=v.hi for z in merged.values() for v in z),
                             worst_absolute_upper=str(max((v.norm() for z in merged.values() for v in z),default=0)),
                             period_contains_zero=all(v.lo<=0<=v.hi for v in theta.get(0,(ZERO,ZERO)))))
    return dict(actual_cartesian_six=full,radial_angular_derivative_crosscheck=residual,
                horizontal_as_x_plus_i_y=True,material_angle='original phi',coefficient='epsilon^2')
