"""Exact-time marked Gram, all principal directions and both ordered spheres after a material-dependent clock."""
from math import comb
from fractions import Fraction as Q
import numpy as np
from numpy.polynomial.polynomial import polyadd,polysub,polymul
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import (
    classification,mult,difference,dot,cross)
from r938_positive_rational_time_controls_and_fourteen_degree_relative_grams_of_the_full_helical_sphere import W


def constant(x):
    return np.array([Q(x)],dtype=object)


def vdot(x,y):
    z=constant(0)
    for a,b in zip(x,y,strict=True):z=polyadd(z,polymul(a,b))
    return z


def jet_product(a,b):
    value=polymul(a[0],b[0])
    one=[polyadd(polymul(a[i],b[0]),polymul(a[0],b[i])) for i in (1,2)]
    second=[]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        second.append(polyadd(polyadd(polymul(a[k],b[0]),polymul(a[0],b[k])),
                              polyadd(polymul(a[i],b[j]),polymul(a[j],b[i]))))
    return [value,*one,*second]


def bcoeff(power,degree):
    if len(power)>degree+1:raise ArithmeticError('material clock degree exceeds the analytical estimate')
    return np.array([sum((Q(comb(i,k),comb(degree,k))*power[k]
                         for k in range(min(i+1,len(power)))),Q(0)) for i in range(degree+1)],dtype=object)


def scalar_field(six_basis,coeff):
    # Products are formed after dyadic conversion. This includes both material derivatives.
    return [sum((Q(float(a))*Q(float(b)) for a,b in zip(row,coeff,strict=True)),Q(0)) for row in six_basis]


def data(control,clock,secondary,cartesian_power,special,axis):
    # control is 8x6x3. The rule is exact for its input numbers, including a previously exact lift if supplied.
    if np.shape(control)!=(8,6,3) or len(clock)!=6:raise ValueError('one complete material-point record required')
    q=np.vectorize(lambda x:x if isinstance(x,Q) else Q(float(x)),otypes=[object])(control)
    q=q*W[:,None,None]
    raw=[comb(7,k)*sum(((-1)**(k-j)*comb(k,j)*q[j] for j in range(k+1))) for k in range(8)]
    t=np.array([Q(0),Q(1)],dtype=object);h=np.array([Q(0),Q(1),Q(-1)],dtype=object)
    u=[h*c for c in clock];u[0]=polyadd(t,u[0])
    g=jet_product(u,u);g[0]=polyadd(g[0],constant(1))
    v=[h*c for c in secondary];v[0]=polyadd(t,v[0])
    j=jet_product(v,v);j[0]=polyadd(j[0],constant(1))
    total=jet_product(g,j)
    G=total[0];GG=polymul(G,G);P=[];A=[[],[]];H=[[],[],[]]
    j2=jet_product(j,j);g2=jet_product(g,g)
    vsquare=jet_product(v,v);vsquare[0]=polysub(vsquare[0],constant(1))
    extra=None if cartesian_power is None else np.asarray(cartesian_power,dtype=object)
    if extra is not None and (extra.ndim!=3 or extra.shape[1:]!=(6,3) or len(extra)>8):
        raise ValueError('the independent Cartesian numerator has time degree at most seven')
    for xyz in range(3):
        pp=[constant(0) for i in range(6)]
        for layer in raw[::-1]:
            pp=[polyadd(a,constant(c)) for a,c in zip(jet_product(pp,u),layer[:,xyz],strict=True)]
        pp=jet_product(pp,j2)
        if extra is not None:
            actual=[np.asarray([q if isinstance(q,Q) else Q(float(q)) for q in extra[:,k,xyz]],dtype=object) for k in range(6)]
            if xyz in (axis,(axis+1)%3):
                pole=vsquare if xyz==axis else [-2*x for x in v]
                actual=[polyadd(a,special*polymul(h,b)) for a,b in zip(actual,pole,strict=True)]
            pp=[polyadd(a,b) for a,b in zip(pp,jet_product(g2,actual),strict=True)]
        P.append(pp[0])
        for slot,i in enumerate((1,2)):
            A[slot].append(polysub(polymul(G,pp[i]),2*polymul(pp[0],total[i])))
        for slot,(i,j) in enumerate(((1,1),(1,2),(2,2))):
            k=slot+3
            s=polyadd(polyadd(polymul(pp[i],total[j]),polymul(pp[j],total[i])),polymul(pp[0],total[k]))
            H[slot].append(polyadd(polysub(polymul(GG,pp[k]),2*polymul(G,s)),6*polymul(pp[0],polymul(total[i],total[j]))))
    return P,G,A,H


def vector_bernstein(x,d):
    return np.stack([bcoeff(v,d) for v in x],axis=1)[:,None,:]


def scalar_bernstein(x,d):
    return bcoeff(x,d)[:,None]


def polynomial_power(x,k):
    y=constant(1)
    for _ in range(k):y=polymul(y,x)
    return y


def gram(data_at_point,target_metric,eta,depth):
    eta=Q(eta)
    _,G,A,_=data_at_point
    g=[[Q(x) if isinstance(x,Q) else Q(float(x)) for x in r] for r in target_metric]
    den=polynomial_power(G,6);h=[vdot(A[i],A[j]) for i,j in ((0,0),(0,1),(1,1))]
    answer=[]
    for side in (-1,1):
        M=[side*polysub((1+side*eta)*g[i][j]*den,v) for v,(i,j) in zip(h,((0,0),(0,1),(1,1)),strict=True)]
        det=polysub(polymul(M[0],M[2]),polymul(M[1],M[1]))
        answer.append(dict(side=side,diagonal=[classification(scalar_bernstein(M[j],60),False,depth) for j in (0,2)],
                           determinant=classification(scalar_bernstein(det,120),False,depth)))
    return answer


def curvature(data_at_point,tau,depth):
    tau=Q(tau)
    _,G,A,H=data_at_point
    a,b=[vector_bernstein(v,30) for v in A];aa,ab,bb=[vector_bernstein(v,38) for v in H]
    n=cross(a,b);area=dot(n,n);den=tau**2*scalar_bernstein(polynomial_power(G,4),32)
    out=[]
    for t,v,h,m,k in ((a,b,aa,ab,bb),(b,a,bb,ab,aa)):
        tang=np.concatenate((t-v,t+v),axis=1);hess=np.concatenate((h-2*m+k,h-k,h+2*m+k),axis=1)
        metric=dot(tang,tang);ii=dot(n,hess)
        residual=difference(mult(area,mult(metric,metric)),mult(den,mult(ii,ii)))
        out.append(classification(residual,False,depth))
    return dict(area=classification(area,True,depth),all_directions=out)


def ordered(source,partner,tau,depth):
    tau=Q(tau)
    p,g,a,_=source;q,h,_,_=partner
    gg=polymul(g,g);hh=polymul(h,h)
    displacement=[polysub(polymul(b,gg),polymul(c,hh)) for c,b in zip(p,q,strict=True)]
    d=vector_bernstein(displacement,38)
    n=cross(*[vector_bernstein(v,30) for v in a]);area=dot(n,n)
    norm=dot(d,d);normal=dot(n,d)
    den=4*tau**2*scalar_bernstein(polymul(polynomial_power(g,4),polynomial_power(h,4)),64)
    v=difference(mult(area,mult(norm,norm)),mult(den,mult(normal,normal)))
    return dict(area=classification(area,True,depth),positive_chord=classification(norm,True,depth),
                ordered_two_signs=classification(v,False,depth),polynomial_degree=len(v)-1)
