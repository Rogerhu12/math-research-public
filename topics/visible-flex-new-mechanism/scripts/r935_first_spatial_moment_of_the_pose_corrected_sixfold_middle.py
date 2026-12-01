"""Oriented third central volume moment derivative at the sixfold periodic middle of the continued shell."""
from fractions import Fraction as Q
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import T2,ONE,ZERO
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,basis,combine,I
from r935_enclose_the_actual_nonlinear_bearing_endpoints_and_two_handed_witnesses import bq
from r935_directed_fourier_positions_and_complete_diameter_of_the_spinning_latitudes import powj,jpoly,trigj,crossed,accumulate,deriv


def cm(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]

def convolution(a,b):
    out={}
    for k,v in a.items():
        for j,w in b.items():accumulate(out,k+j,*cm(v,w))
    return out


def primitive(T,rho):
    out=[{}, {}, {}]
    def add(i,k,re,im):
        if k:accumulate(out[i],k,rho*im/k,-rho*re/k)
    for (i,k),(re,im) in T.items():
        if i==2:add(2,k,re,im);continue
        for h in (-1,1):
            # radial/circumferential cylindrical frame to the fixed Cartesian axes
            if i==0:add(0,k+h,re/2,im/2);add(1,k+h,h*im/2,-h*re/2)
            else:add(0,k+h,-h*im/2,h*re/2);add(1,k+h,re/2,im/2)
    return out


def proof(model,stages,d,mid,rate,n):
    if stages!=[(1,'z'),(1,'r'),(2,'r'),(2,'z')] or model['m']!=3:
        raise ValueError('this certificate is specific to the sixfold middle')
    stride=d+1;active=1+2*stride+1
    if any(x for i,x in enumerate(mid) if i!=active) or abs(F(mid[active]))>Q(1,2):
        raise ValueError('middle does not have the proved single regular embedding')
    b=F(model['b']);ell=F(model['aspect']);m=3
    if not Q(1,4)<b<Q(1,2) or not 0<ell<=Q(11,10):
        raise ValueError('middle embedding parameter interval')
    L=basis(max(len(model['A']),stride+1),'L');A=combine(map(F,model['A']),L)
    coeffs=[combine(map(F,rate[1+j*stride:1+(j+1)*stride]),L) for j in range(2)]
    out=[ZERO,ZERO];h=F(rate[0]);ident={(1,0):(T2(ONE),T2(ZERO))}
    for i in range(n):
        u0=Q(i,n);u1=Q(i+1,n)
        def Z(u):return ((1-u)**2-u*u)/((1-u)**2+u*u)
        l,r=Z(u1),Z(u0);zi=I(l,r);si=(1-zi.sq()).sqrt();z=T2(bq(zi),-bq(si),-bq(zi))
        s=T2(bq(si),bq(zi),-bq(si));S=powj(s,2);R=(b+(1-b)*powj(z,2)).sqrt()
        aa=jpoly(A,z,l,r);ap=jpoly(deriv(A),z,l,r);rho=ell*s*R
        C=(12*z*R*aa-S*(R*ap+8*(1-b)*z*aa/R))/9
        f=powj(s,3)*(h*Q(8,3)*aa/(ell*R)+jpoly(coeffs[0],z,l,r))
        e=powj(s,2)*(-3*h*C/R+jpoly(coeffs[1],z,l,r))
        T=ident.copy();V={}
        for axis,amp in ((2,f),(0,e)):
            for key,(x,y) in crossed(ident,3,axis).items():accumulate(V,key,x*amp,y*amp)
        a=F(mid[active])*z*powj(s,5);c,t=trigj(a)
        for D in (T,V):
            H=crossed(D,6,0);J=crossed(H,6,0)
            for key,(x,y) in H.items():accumulate(D,key,t*x,t*y)
            for key,(x,y) in J.items():accumulate(D,key,(1-c)*x,(1-c)*y)
        Y=primitive(T,rho);V=primitive(V,rho);Y[2][0]=(z,T2(ZERO))
        zeta={}
        for k,(a,c) in Y[0].items():accumulate(zeta,k,a.x,c.x)
        for k,(a,c) in Y[1].items():accumulate(zeta,k,-c.x,a.x)
        fat=convolution(convolution(zeta,zeta),zeta);vals=[ZERO,ZERO]
        for j in range(3):
            A0={k:(x.x,y.x) for k,(x,y) in V[j].items()}
            for sg,ii,jj in ((1,(j+1)%3,(j+2)%3),(-1,(j+2)%3,(j+1)%3)):
                B={k:(x.d,y.d) for k,(x,y) in Y[ii].items()}
                D={k:(-k*y.x,k*x.x) for k,(x,y) in Y[jj].items() if k}
                area=convolution(A0,convolution(B,D))
                for k,v in fat.items():
                    if -k in area:
                        x,y=cm(v,area[-k]);vals[0]+=sg*x;vals[1]+=sg*y
        den=lambda u:(1-u)**2+u*u
        lo=Q(1,2) if u0<=Q(1,2)<=u1 else min(den(u0),den(u1))
        jac=bq(I(2/max(den(u0),den(u1)),2/lo))
        for j in range(2):out[j]+=vals[j]*jac/n
    return dict(derivative_over_two_pi=[a.serialized() for a in out],cells=n,
                excludes_zero=any(a.a>0 or a.b<0 for a in out))
