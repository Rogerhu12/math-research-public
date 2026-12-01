"""Bilinear meridian support bounds and actual closed-latitude endpoint witnesses."""
from fractions import Fraction as Q
from functools import lru_cache
from r935_enclose_the_actual_nonlinear_bearing_endpoints_and_two_handed_witnesses import (
    Body as BearingBody,PolynomialBody,certify,bq,mag,trig,cmul,cmulti,cadd,iconj,Box,DEN,ZERO,ONE,I,F,prange,box)
from r935_support_direction_diameter_of_a_whole_angular_polynomial_sphere import diameter
from r935_close_the_material_latitude_with_its_actual_vertical_height import coefficients


def mul2(a,b):
    return (a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2])


def add2(a,b):return tuple(x+y for x,y in zip(a,b))
def scale2(a,s):return tuple(s*x for x in a)
def deriv(p):return [i*p[i] for i in range(1,len(p))] or [Q(0)]
def poly2(p,l,r):return tuple(prange(q,l,r) for q in (p,deriv(p),deriv(deriv(p))))
def magnitude(u):return max(abs(u.a),abs(u.b))


def polar_second(body,l,r):
    z=I(l,r);S=1-z.sq();s=S.sqrt();b=body.b;m=body.m;R=(b+(1-b)*z.sq()).sqrt()
    inv=I(1/R.b,1/R.a);Rp=(1-b)*z*inv;Rpp=b*(1-b)*inv*inv*inv
    rjet=(R,Rp,Rpp);ri=(inv,-Rp*inv*inv,2*Rp*Rp*inv*inv*inv-Rpp*inv*inv)
    zz=(z,I(1),I(0));ss=(S,-2*z,I(-2));A=poly2(body.A,l,r);Ap=poly2(body.Ap,l,r)
    C=add2(scale2(mul2(mul2(zz,rjet),A),m*(m+1)),
           scale2(mul2(ss,add2(mul2(rjet,Ap),scale2(mul2(mul2(zz,ri),A),(m*m-1)*(1-b)))),-1))
    C=scale2(C,body.ell*body.h/Q(m*m))
    tab={key:poly2(p,l,r) for key,p in body.rad.items()}
    for key in ((0,1,0),(1,1,1),(2,m,0)):
        extra=C if key[0]==2 else scale2(rjet,body.ell)
        tab[key]=add2(tab.get(key,(I(0),I(0),I(0))),extra)
    sp=[I(1)]
    for _ in range(max(k for axis,k,t in tab)):sp.append(sp[-1]*s)
    M=[Q(0),Q(0),Q(0)]
    for (axis,k,t),(f,fp,fpp) in tab.items():
        d=sp[k]*(S*fpp-(2*k+1)*z*fp-k*f)
        if k>=2:d+=k*(k-1)*sp[k-2]*z.sq()*f
        M[axis]+=magnitude(d)
    return M


def old_displacement(self,rad,angles):
    base,par,point=rad
    P=[box(0,0) for _ in range(3)]
    if not self.t or not self.blend:return P
    m=self.m;t=self.t;ell=self.ell;h=self.h;R,S,s,A,G,C,J,sm=par;m1=Q(m-1,m*2);m2=Q(m+1,2*m)
    ang=[tuple(bq(v) for v in a) for a in angles]
    def shifted(k,d):return cmul(ang[abs(k)],trig(k*d)) if k>=0 else iconj(cmul(ang[-k],trig(-k*d)))
    T=t*G*sm
    dh=min(mag(T),Q(1,m))
    dt=Box.bounds(-dh,dh)
    if point:
        l0,r0=-dh,dh
        for _ in range(32):
            c=(l0+r0)/2;v=Box.exact(c)+T*shifted(m,Box.exact(c))[1]
            if v.b<0:l0=c
            else:r0=c
        lo=l0;l0,r0=-dh,dh
        for _ in range(32):
            c=(l0+r0)/2;v=Box.exact(c)+T*shifted(m,Box.exact(c))[1]
            if v.a>0:r0=c
            else:l0=c
        dt=dt.meet(Box.bounds(lo,r0))
    else:
        for _ in range(5):dt=dt.meet(-T*shifted(m,dt)[1])
    zp=shifted(1,dt);pr=shifted(m+1,dt);ne=shifted(1-m,dt)
    xy=cmulti(R*s,cadd(zp,cmulti(t*m*G*sm/2,cadd(cmulti(Q(1,m+1),pr),cmulti(Q(1,1-m),ne)))))
    vxy=cmulti(A*s*sm,cadd(cmulti(m1,ang[m+1]),cmulti(m2,iconj(ang[m-1]))))
    xy=cadd(cmulti(ell,xy),cadd(cmulti(-ell*R*s,ang[1]),cmulti(-h,vxy)))
    hs=t*C*sm*shifted(m,dt)[0]+t*t*(-J/2+(Q(m,4))*G*C*sm*sm*(shifted(2*m,dt)[0]-1))
    ez=ell**2*hs-h*ell*C*sm*ang[m][0]
    if self.remove:
        d1=-G*sm*ang[m][1];d2=-m*G*sm*ang[m][0]*d1
        hh=cmul(cmulti(R*s,ang[1]),(-d1*d1/2,d2))
        cc=cadd(ang[m+1],iconj(ang[m-1]))
        hh=cadd(hh,cmul((ZERO,Q(m,2)*R*G*d1*s*sm),cc))
        vv=-m*C*sm*d1*ang[m][1]-J/2+Q(m,4)*G*C*sm*sm*(ang[2*m][0]-1)
        xy=cadd(xy,cmulti(-h*h/ell,hh));ez-=h*h*vv
    return [box(v.a+self.blend*Q(x.a,DEN),v.b+self.blend*Q(x.b,DEN)) for v,x in zip(P,(*xy,ez))] if self.blend>=0 else [
         box(v.a+self.blend*Q(x.b,DEN),v.b+self.blend*Q(x.a,DEN)) for v,x in zip(P,(*xy,ez))]



def unit_square(v):return cmul(v,v)


class ClosedBody(BearingBody):
    def __init__(self,model,modes,p,fs,third,primitive,blend,remove,scale,n):
        super().__init__(model,modes,p,fs,third,primitive,blend,remove)
        self.size=F(scale);self.n=n
        # The pure power primitive evaluates its additional harmonics from the actual first angle.
        self.terms=list(coefficients(n))

    def latitude_offset(self,rad,angles,point):
        _,par,_=rad;m=self.m;R,S,s,A,G,C,J,sm=par
        if not self.size or not self.h or s.b==0:return ZERO,ZERO
        inv=Box.bounds(Q(DEN,R.b),Q(DEN,R.a));lam=self.h*m*C*inv
        fac=lam*lam
        for _ in range(m-1):fac*=S
        tau=self.t*m*G*sm/2
        if not point:
            upper=Q(0)
            for j,k,val in self.terms:
                n=1+2*k*m
                upper+=abs(val)*mag(fac)**j*(Q(1,abs(n))+mag(tau)*(Q(1,abs(n+m))+Q(1,abs(n-m))))
            upper*=mag(R*s)*abs(self.ell*self.size)
            return (Box.bounds(-upper,upper),)*2
        ang=[tuple(bq(v) for v in a) for a in angles]
        T=self.t*G*sm;dh=min(mag(T),Q(1,m))
        def angular(d):return cmul(ang[m],trig(m*d))[1]
        l,r=-dh,dh
        for _ in range(42):
            mid=(l+r)/2;y=Box.exact(mid)+T*angular(Box.exact(mid))
            if y.b<0:l=mid
            else:r=mid
        left=l;l,r=-dh,dh
        for _ in range(42):
            mid=(l+r)/2;y=Box.exact(mid)+T*angular(Box.exact(mid))
            if y.a>0:r=mid
            else:l=mid
        w=cmul(ang[1],trig(Box.bounds(left,r)))
        @lru_cache(None)
        def phase(k):
            if k<0:return iconj(phase(-k))
            if k==0:return ONE,ZERO
            if k==1:return w
            v=unit_square(phase(k//2))
            return cmul(v,w) if k%2 else v
        a,b=ZERO,ZERO
        pp=[ONE]
        for _ in range(self.n):pp.append(pp[-1]*fac)
        for j,k,coef in self.terms:
            f=1+2*k*m
            v=cadd(cmulti(Q(1,f),phase(f)),cmulti(tau,cadd(cmulti(Q(1,f+m),phase(f+m)),cmulti(Q(1,f-m),phase(f-m)))))
            x,y=cmulti(coef*pp[j],v);a+=x;b+=y
        return cmulti(self.size*self.ell*R*s,(a,b))

    def position(self,rad,angles):
        base=super().position(rad,angles);u,v=self.latitude_offset(rad,angles,rad[2])
        return [box(p.a+Q(off.a,DEN),p.b+Q(off.b,DEN)) for p,off in zip(base,(u,v,ZERO))]


class PolarSupport:
    def __init__(self,body,nz,np_):
        self.body=body;self.nz=nz;self.np=np_;self.maxk=body.maxk

    def radial(self,l,r):
        b=self.body
        self.hull=[PolynomialBody.radial(b,z,z) for z in (l,r)]
        self.rad=b.radial(l,r);self.eps=[u*Q(2,self.nz*self.nz) for u in polar_second(b,l,r)]
        self.lat=b.latitude_offset(self.rad,(),False)
        return self.rad[0]

    def position(self,unused,angles):
        b=self.body
        a,c=[PolynomialBody.position(b,rad,angles) for rad in self.hull]
        if b.blend:
            expanded=[]
            for k,entry in enumerate(angles):
                h=Q(710*k,113*self.np)
                expanded.append([I(max(Q(-1),v.a-h),min(Q(1),v.b+h)) for v in entry])
            extra=old_displacement(b,self.rad,expanded)
        else:extra=[I(0)]*3
        return [box(min(x.a,y.a)-e+u.a+Q(v.a,DEN),max(x.b,y.b)+e+u.b+Q(v.b,DEN))
                for x,y,e,u,v in zip(a,c,self.eps,extra,(*self.lat,ZERO))]


def sharp(body,nz,np_,K):
    result=diameter(PolarSupport(body,nz,np_),nz,np_,K)
    result['radial_interpolation_order']=2
    result['nonlinear_displacements_separately_enclosed']=True
    return result
