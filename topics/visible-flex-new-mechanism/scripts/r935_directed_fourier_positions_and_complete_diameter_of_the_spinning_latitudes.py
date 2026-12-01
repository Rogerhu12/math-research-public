"""Directed Fourier coefficients and two-angle support of the exact real unit-tangent primitive."""
from fractions import Fraction as Q
from functools import lru_cache
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import T2,Box,DEN,ONE,ZERO
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,basis,combine,prange,midpoint_sin_cos,box,I
from r935_enclose_the_actual_nonlinear_bearing_endpoints_and_two_handed_witnesses import trig,bq
from r935_support_direction_diameter_of_a_whole_angular_polynomial_sphere import diameter
from r935_enclose_a_whole_quartic_by_bilinear_meridian_supports_and_true_latitude_offsets import deriv
from r935_enclose_the_actual_nonlinear_bearing_endpoints_and_two_handed_witnesses import certify


def powj(x,n):
    t=T2(ONE)
    for _ in range(n):t=t*x
    return t


def jpoly(co,z,l,r):
    a,b,c=[bq(prange(p,l,r)) for p in (co,deriv(co),deriv(deriv(co)))]
    return T2(a,b*z.d,c*z.d*z.d+b*z.dd)


def trigj(a):
    c,s=trig(a.x)
    return T2(c,-s*a.d,-c*a.d*a.d-s*a.dd),T2(s,c*a.d,-s*a.d*a.d+c*a.dd)


def accumulate(table,key,re,im):
    if key in table:
        a,b=table[key];table[key]=(a+re,b+im)
    else:table[key]=(re,im)


def crossed(V,k,u):
    out={};uy=1
    for (a,h),(re,im) in V.items():
        if a!=uy:
            b=3-uy-a;sig=1 if (a-uy)%3==1 else -1
            for step in (-k,k):accumulate(out,(b,h+step),re*Q(sig,2),im*Q(sig,2))
        if a!=u:
            b=3-u-a;sig=1 if (a-u)%3==1 else -1
            for sg in (-1,1):
                # The Fourier coefficients of sin(kp) at sg*k are -sg*i/2.
                mult=Q(sig*sg,2)
                accumulate(out,(b,h+sg*k),im*mult,-re*mult)
    return out


class Body:
    def __init__(self,model,stages,degree,power):
        self.b=F(model['b']);self.ell=F(model['aspect']);self.m=m=model['m'];self.stages=stages
        q=[sum(F(v[i]) for v in power) for i in range(len(power[0]))]
        self.h=q[0];offset=1;d=degree+1
        L=basis(max(len(model['A']),degree+2),'L');self.A=combine(map(F,model['A']),L);self.Ap=deriv(self.A)
        self.controls=[]
        for s in stages:self.controls.append(combine(q[offset:offset+d],L));offset+=d
        self.mean=combine([0]+q[offset:],L)
        self.maxk=1+2*sum(k*m for k,axis in stages)

    @lru_cache(maxsize=240)
    def coefficients(self,l,r):
        z0=I(l,r);s0=(1-z0.sq()).sqrt();zr=bq(z0);sr=bq(s0)
        z=T2(zr,-sr,-zr);s=T2(sr,zr,-sr);S=powj(s,2)
        R=(self.b+(1-self.b)*powj(z,2)).sqrt();rho=self.ell*s*R
        A=jpoly(self.A,z,l,r);Ap=jpoly(self.Ap,z,l,r);m=self.m
        C=(m*(m+1)*z*R*A-S*(R*Ap+(m*m-1)*(1-self.b)*z*A/R))/(m*m)
        Z=T2(ZERO);T={(1,0):(T2(ONE),Z)}
        for i,((harm,axis),co) in enumerate(zip(self.stages,self.controls)):
            k=harm*m;u=2 if axis=='z' else 0
            v=jpoly(co,z,l,r)
            if i==0:v+=self.h*Q(m*m-1,m)*A/(self.ell*R)
            if i==1:v-=self.h*m*C/R
            a=powj(s,k if u==2 else k-1)*v
            cos,sin=trigj(a);H=crossed(T,k,u);K=crossed(H,k,u)
            for key,(x,y) in H.items():accumulate(T,key,sin*x,sin*y)
            for key,(x,y) in K.items():accumulate(T,key,(1-cos)*x,(1-cos)*y)
        Out={}
        def add_real(axis,k,re,im):
            h=abs(k)
            for i,x in ((0,re),(1,-im if k>0 else im)):
                if h==0 and i==1:continue
                key=(axis,h,i);Out[key]=Out.get(key,Z)+x
        for (axis,k),(re,im) in T.items():
            if axis==2:
                if k:add_real(2,k,rho*im/k,-rho*re/k)
            else:
                f=k+1
                if f==0:continue
                if axis==1:re,im=-im,re
                x=rho*im/f;y=-rho*re/f
                add_real(0,f,x,y);add_real(1,f,y,-x)
        Out[2,0,0]=z+jpoly(self.mean,z,l,r)
        return [(axis,k,t,box(Q(v.x.a,DEN),Q(v.x.b,DEN)),Q(v.dd.mag(),DEN)) for (axis,k,t),v in Out.items()]

    def radial(self,l,r):return [(d,k,s,v) for d,k,s,v,h in self.coefficients(l,r)]
    @staticmethod
    def position(rad,ang):
        xyz=[I(0),I(0),I(0)]
        for axis,k,t,v in rad:xyz[axis]+=v*ang[k][t]
        return [box(v.a,v.b) for v in xyz]
    def point(self,z,p):
        ang=[midpoint_sin_cos(p,k,Q(0)) for k in range(self.maxk+1)]
        return self.position(self.radial(z,z),ang)


class Bilinear:
    def __init__(self,body,nz):
        self.B=body;self.maxk=body.maxk;self.nz=nz
    def radial(self,l,r):
        cell=self.B.coefficients(l,r)
        self.ends=[self.B.radial(z,z) for z in (l,r)]
        self.err=[sum(h for d,k,s,v,h in cell if d==axis)*Q(2,self.nz**2) for axis in range(3)]
        return [(d,k,s,v) for d,k,s,v,h in cell]
    def position(self,unused,ang):
        a,b=[self.B.position(r,ang) for r in self.ends]
        return [box(min(x.a,y.a)-h,max(x.b,y.b)+h) for x,y,h in zip(a,b,self.err)]


def end_certificate(body,turn,chart,reg,cfg):
    # Keep the common two-handed fixed-label lower bound and the complete initial upper bound.
    old=certify(body,turn,chart,reg,cfg);nz,np_,K=cfg['support']
    supp=diameter(Bilinear(body,nz),nz,np_,K);D=min(Q(old['diameter_upper']),Q(supp['upper']))
    lower=min(Q(v['lower']) for v in old['material_witnesses'])
    return dict(diameter_upper=str(D),two_angle_support=supp,material_witnesses=old['material_witnesses'],
                material_ratio_lower=str(lower/D),direct_box_diameter=old['diameter_upper'])


def circular_first_moment(model,stages,degree,q1,cells):
    b=F(model['b']);ell=F(model['aspect']);m=model['m'];h=F(q1[0]);d=degree+1
    L=basis(max(len(model['A']),degree+2),'L');A=combine(map(F,model['A']),L);Ap=deriv(A)
    ca=combine(list(map(F,q1[1:1+d])),L);cb=combine(list(map(F,q1[1+d:1+2*d])),L)
    total=ZERO
    for i in range(cells):
        l=Q(2*i,cells)-1;r=l+Q(2,cells);zi=I(l,r);si=1-zi.sq()
        z=bq(zi);S=bq(si);R=bq((b+(1-b)*zi.sq()).sqrt())
        aa=bq(prange(A,l,r));ap=bq(prange(Ap,l,r))
        C=(m*(m+1)*z*R*aa-S*(R*ap+(m*m-1)*(1-b)*z*aa/R))/(m*m)
        v=Q(m*m-1,m);f=h*v*aa/(ell*R)+bq(prange(ca,l,r));e=-h*m*C/R+bq(prange(cb,l,r))
        T=-z*R+S*(1-b)*z/R;sm=ONE;rp=ONE
        for _ in range(m):sm*=S
        for _ in range(m+2):rp*=R
        total+=rp*sm*(S*f/v+ell*T*e/m)*(2*ell**(m+2)/cells)
    return dict(derivative_over_pi=total.serialized(),excludes_zero=bool(total.a>0 or total.b<0),cells=cells)
