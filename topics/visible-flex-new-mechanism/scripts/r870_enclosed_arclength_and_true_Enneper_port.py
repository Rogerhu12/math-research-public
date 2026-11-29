"""Directed meridian-length and Enneper radius from an existing R860 positive central target."""
from fractions import Fraction as Q
from math import comb, factorial

import r860_enclosed_material_metric_and_hard_traces as real


def rational(value):
    if isinstance(value,Q) or isinstance(value,int):
        return Q(value)
    return real.qfloat(value)


def trimmed(p):
    while len(p)>1 and p[-1]==0:
        p.pop()
    return p


def plus(a,b):
    n=max(len(a),len(b))
    return trimmed([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)])


def times(a,b):
    result=[Q(0)]*(len(a)+len(b)-1)
    for j,left in enumerate(a):
        for k,right in enumerate(b):
            result[j+k]+=left*right
    return trimmed(result)


def scale(a,factor):
    return trimmed([v*factor for v in a])


def power(a,n):
    result=[Q(1)]
    for _ in range(n):
        result=times(result,a)
    return result


def basis_polynomials(t0,stop,count):
    # The polynomial variable is z=t/stop throughout this table.
    t=[Q(0),stop]
    u=scale(t,1/t0)
    shoulder=plus([Q(1)],times(power(u,3),plus([-10],times(u,plus([15],scale(u,-6))))))
    window=scale(times(power(times(t,plus([1],scale(t,-1))),3),shoulder),
                 64*real.qfloat(.30))
    previous=[Q(1)]
    current=plus([-1],scale(t,2))
    result=[]
    for _ in range(count):
        result.append(times(window,previous))
        previous,current=current,plus(scale(times(plus([-1],scale(t,2)),current),2),scale(previous,-1))
    return result


def reduce_polynomial(coefficients,z):
    result=Q(0)
    for value in reversed(coefficients):
        result=result*z+value
    return result


def abs_bound(coefficients):
    return max(abs(value) for value in real.power_to_bern(coefficients))


def radius_root(arc):
    # u+u^3/3 is strictly increasing with derivative at least one.
    T=real.qfloat(real.T)
    endpoint=T+T**3/3
    z=endpoint+arc
    a,b=T,T+arc
    while b-a>Q(1,1<<200):
        m=(a+b)/2
        if m+m**3/3<=z:
            a=m
        else:
            b=m
    return a,b


def bracket_add(x,y):
    return x[0]+y[0],x[1]+y[1]


def bracket_times_scalar(x,q):
    return (x[0]*q,x[1]*q) if q>=0 else (x[1]*q,x[0]*q)


class InnerPort:
    """One speed design on [0,2*epsilon]. Use the old target and actual speed coefficients.

    The parent should cache this table once under its target, coefficients, epsilon and order.
    All output intervals include both the inherited Bernstein widths and Taylor remainder.
    """

    def __init__(self,target,speed_design,epsilon=Q(1,128),order=8):
        self.stop=2*rational(epsilon)
        if not 0<self.stop<target.t0 or type(order) is not int or order<1:
            raise ValueError('invalid inner collar interval or Taylor order')
        self.target=target
        self.controls=tuple(rational(q) for q in speed_design)
        self.bases=basis_polynomials(target.t0,self.stop,len(self.controls))
        self.exponent=[Q(0)]
        for q,b in zip(self.controls,self.bases,strict=True):
            self.exponent=plus(self.exponent,scale(b,q))
        self.base_bound=max(max(abs(lo),abs(hi)) for lo,hi in target.cm)
        # Express m0(t) in the same local variable. Only m0's controls are intervals.
        self.base_power=[(Q(0),Q(0))]*len(target.cm)
        n=len(target.cm)-1
        v=self.stop/target.t0
        for i,c in enumerate(target.cm):
            for j in range(i,n+1):
                weight=comb(n,i)*comb(n-i,j-i)*(-1)**(j-i)*v**j
                self.base_power[j]=bracket_add(self.base_power[j],bracket_times_scalar(c,weight))
        self.taylor=[Q(1)]
        term=[Q(1)]
        for k in range(1,order+1):
            term=scale(times(term,self.exponent),Q(1,k))
            self.taylor=plus(self.taylor,term)
        G=abs_bound(self.exponent)
        self.remainder=(Q(0) if G==0 else
                        real.exppoint(G)[1]*G**(order+1)/factorial(order+1))
        self.base_integrals=[]
        self.basis_bounds=[]
        for b in ([Q(1)],*self.bases):
            integrand=times(self.taylor,b)
            c=[(Q(0),Q(0))]*(len(integrand)+len(self.base_power)-1)
            for i,ab in enumerate(self.base_power):
                for j,q in enumerate(integrand):
                    c[i+j]=bracket_add(c[i+j],bracket_times_scalar(ab,q))
            self.base_integrals.append([(Q(0),Q(0))]+[
                bracket_times_scalar(ab,self.stop/(i+1)) for i,ab in enumerate(c)])
            self.basis_bounds.append(abs_bound(b))
        self.order=order

    def arc(self,t,index=None):
        t=rational(t)
        if not 0<=t<=self.stop:
            raise ValueError('radius outside the calculated Enneper collar')
        if index is not None and (type(index) is not int or not 0<=index<len(self.bases)):
            raise IndexError('speed coefficient outside the original full space')
        j=0 if index is None else index+1
        z=t/self.stop
        value=(Q(0),Q(0))
        for ab in reversed(self.base_integrals[j]):
            value=bracket_add(bracket_times_scalar(value,z),ab)
        err=t*self.base_bound*self.basis_bounds[j]*self.remainder
        a,b=value[0]-err,value[1]+err
        return real.bound(max(a,Q(0)) if index is None else a,b)

    def series(self,t):
        """Return (rho,rho_t,rho_tt) and the same three derivatives for every design column."""
        t=rational(t)
        if not 0<=t<=self.stop:
            raise ValueError('radius outside the calculated Enneper collar')
        z=t/self.stop
        arc=self.arc(t)
        rho=(radius_root(arc[0])[0],radius_root(arc[1])[1])
        h=real.add(1,real.pw(rho,2))
        # Use original positive Bernstein controls directly at the exact material parameter.
        u=t/self.target.t0
        m0=real.bern(list(self.target.cm),u)
        m0t=real.bern(real.differentiated(self.target.cm,self.target.t0),u)
        A=reduce_polynomial(self.exponent,z)
        def derivative(p):
            return reduce_polynomial([i*p[i] for i in range(1,len(p))],z)/self.stop
        At=derivative(self.exponent)
        expA=real.I(1) if A==0 else real.exppoint(A)
        m=real.mul(m0,expA)
        mt=real.mul(expA,real.add(m0t,real.mul(m0,At)))
        v=real.div(m,h)
        a=real.div(real.sub(mt,real.mul(2,real.mul(rho,real.pw(v,2)))),h)
        directions=[]
        for j,basis in enumerate(self.bases):
            b=reduce_polynomial(basis,z)
            db=derivative(basis)
            dr=real.div(self.arc(t,j),h)
            dh=real.mul(2,real.mul(rho,dr))
            dm=real.mul(m,b)
            dmt=real.add(real.mul(mt,b),real.mul(m,db))
            dv=real.div(real.sub(dm,real.mul(dh,v)),h)
            da=real.div(real.sub(real.sub(real.sub(dmt,real.mul(2,real.mul(dr,real.pw(v,2)))),
                                          real.mul(4,real.mul(rho,real.mul(v,dv)))),real.mul(dh,a)),h)
            directions.append((dr,dv,da))
        return dict(t=t,rho=(rho,v,a),speed=(m,mt),d_rho=tuple(directions),arc=arc,
                    order=self.order,max_exp_taylor_error=self.remainder)
