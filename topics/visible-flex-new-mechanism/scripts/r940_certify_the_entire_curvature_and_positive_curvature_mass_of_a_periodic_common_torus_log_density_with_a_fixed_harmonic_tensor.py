"""Directed continuum tests for a trigonometric conformal metric on the marked torus."""

import math
from fractions import Fraction

import numpy as np


def down(x):
    return np.nextafter(x, -np.inf)


def up(x):
    return np.nextafter(x, np.inf)


def enclose(x):
    return (x, x)


def add(x, y):
    return down(x[0] + y[0]), up(x[1] + y[1])


def neg(x):
    return -x[1], -x[0]


def mul(x, y):
    products = [a*b for a in x for b in y]
    return down(np.minimum.reduce(products)), up(np.maximum.reduce(products))


def inv(x):
    if np.any((x[0] <= 0) & (x[1] >= 0)):
        raise ValueError("division by interval containing zero")
    return down(1./x[1]), up(1./x[0])


def divide(x, y):
    return mul(x, inv(y))


def absolute_bound(x):
    return np.maximum(np.abs(x[0]), np.abs(x[1]))


def mach(n):
    a = Fraction(1, n)
    s = sum(((-1)**j * a**(2*j+1)/(2*j+1) for j in range(64)), Fraction(0))
    return s, s + a**129/129


def pi_enclosure():
    a, b = mach(5), mach(239)
    low, high = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
    left, right = math.pi, up(math.pi)
    if not Fraction(left) <= low < high <= Fraction(right):
        raise ArithmeticError("invalid binary pi enclosure")
    return left, right


PI = pi_enclosure()
TAU = mul(enclose(2.), PI)


def trig_turn(numerator, denominator):
    """Outward sine and cosine at an exact integer fraction of one turn."""
    n = np.asarray(numerator, dtype=np.int64) % denominator
    quadrant = (8*n+denominator)//(2*denominator)
    remainder = 4*n-quadrant*denominator
    x = divide(mul(enclose(remainder.astype(float)), PI), enclose(2.*denominator))
    x2 = mul(x, x)
    s = x
    c = enclose(np.ones_like(x[0]))
    st, ct = s, c
    for j in range(1, 12):
        st = divide(mul(st, neg(x2)), enclose(float((2*j)*(2*j+1))))
        ct = divide(mul(ct, neg(x2)), enclose(float((2*j-1)*(2*j))))
        s, c = add(s,st), add(c,ct)
    # Both are Taylor through degree 23; |x|<1.
    remainder = up(float(Fraction(1, math.factorial(24))))
    s, c = add(s,(-remainder,remainder)), add(c,(-remainder,remainder))
    q = quadrant % 4
    s1 = tuple(np.select((q==0, q==1, q==2), (s[j], c[j], neg(s)[j]), default=neg(c)[j]) for j in (0,1))
    c1 = tuple(np.select((q==0, q==1, q==2), (c[j], neg(s)[j], neg(c)[j]), default=s[j]) for j in (0,1))
    return s1,c1


def exp_bound(y):
    m = float(np.max(absolute_bound(y)))
    if not math.isfinite(m) or m > 200:
        raise ValueError("insufficient exponential range")
    h = max(0, math.frexp(m)[1])
    x = mul(y, enclose(2.**-h))
    term = enclose(np.ones_like(x[0]))
    value = term
    for j in range(1,25):
        term = divide(mul(term, x), enclose(float(j)))
        value = add(value,term)
    tail = up(float(Fraction(3, math.factorial(25))))
    value = add(value,(-tail,tail))
    for unused in range(h):
        value = mul(value,value)
    return value


def sum_interval(p):
    """Binary tree addition with one outward step for each actual operation."""
    a,b=(np.asarray(x,dtype=float).ravel() for x in p)
    if len(a)!=len(b):
        raise ValueError("shape mismatch")
    while len(a)>1:
        if len(a)%2:
            a=np.append(a,0.);b=np.append(b,0.)
        a,b=down(a[::2]+a[1::2]),up(b[::2]+b[1::2])
    return float(a[0]),float(b[0])


class FourierTorus:
    def __init__(self,k,cc,ss,H,A):
        self.k=np.asarray(k,dtype=np.int64)
        self.cc,self.ss=map(lambda a:np.asarray(a,dtype=float),(cc,ss))
        self.A=float(A)
        h00,h01=map(float,H)
        if h00<=0 or self.A<=0:
            raise ValueError("positive metric data required")
        h11=divide(add(enclose(1.),mul(enclose(h01),enclose(h01))),enclose(h00))
        weights=[]
        self.lim=[]
        self.coeff_bound=0.
        fweight=mul(TAU,TAU)
        for (a,b),c,s in zip(self.k,self.cc,self.ss):
            quad=add(add(mul(enclose(float(a*a)),enclose(h00)),mul(enclose(float(2*a*b)),enclose(h01))),mul(enclose(float(b*b)),h11))
            w=mul(fweight,quad)
            if w[0]<0:
                raise ArithmeticError("positive frequency quadratic form required")
            weights.append(w)
            modulus=absolute_bound(add(enclose(abs(c)),enclose(abs(s))))
            self.coeff_bound=up(self.coeff_bound+modulus)
            # Box Hessian remainder for a square of half-side h: h²/2 times
            # the sum of the four sup-Hessian bounds.
            freq1=mul(TAU,enclose(float(abs(a)+abs(b))))[1]
            hf=up(up(freq1*freq1)*modulus)
            self.lim.append((hf,up(hf*w[1])))
        self.weight=weights
        self.hess=[sum_interval(enclose(np.array(self.lim)[:,j]))[1] for j in (0,1)]
        self.cache={}

    def trig(self,den):
        if den not in self.cache:
            s,c=trig_turn(np.arange(den,dtype=np.int64),den)
            self.cache[den]=(s,c)
        return self.cache[den]

    def values(self,ix,iy,den,derivative=False):
        s,c=self.trig(den)
        zeros=np.zeros(np.shape(ix),dtype=float)
        total=[enclose(zeros) for _ in range(6 if derivative else 2)]
        for (a,b),v,w,p in zip(self.k,self.cc,self.ss,self.weight):
            row=(a*ix+b*iy)%den
            sr,cr=(s[0][row],s[1][row]),(c[0][row],c[1][row])
            term=add(mul(enclose(v),cr),mul(enclose(w),sr))
            total[0]=add(total[0],term)
            total[1]=add(total[1],mul(p,term))
            if derivative:
                grad=mul(TAU,add(mul(enclose(w),cr),neg(mul(enclose(v),sr))))
                dx,dy=mul(enclose(float(a)),grad),mul(enclose(float(b)),grad)
                for j,part in enumerate((dx,dy,mul(p,dx),mul(p,dy)),2):
                    total[j]=add(total[j],part)
        return total

    def normalizer(self,order=32):
        N=max(16,1+order*int(np.max(np.abs(self.k))))
        ix,iy=np.indices((N,N))
        u,_=self.values(ix,iy,N)
        z=divide(sum_interval(exp_bound(u)),enclose(float(N*N)))
        M=self.coeff_bound
        # Use a geometric tail on the exponential series beyond Taylor order.
        if M>=order+2:
            raise ArithmeticError("raise exponential polynomial truncation order")
        power=enclose(1.)
        for j in range(1,order+2):
            power=divide(mul(power,enclose(M)),enclose(float(j)))
        ratio=divide(enclose(M),enclose(float(order+2)))
        tail=divide(power,add(enclose(1.),neg(ratio)))[1]
        err=up(2*tail)
        return add(z,(-err,err))

    def positive_mass(self,n,sign,shiftx,shifty):
        """Integrate fixed ±1 dual against f=-Δ_Hu on exact equal squares.

        The sign array is attached to the square centered at ((i+shiftx)/n,
        (j+shifty)/n), allowing arbitrary rational center shifts.
        """
        sx,sy=map(Fraction,(shiftx,shifty))
        d=math.lcm(sx.denominator,sy.denominator)
        ix,iy=np.indices((n,n),dtype=np.int64)
        ix,iy=(ix*d+int(sx*d)),(iy*d+int(sy*d))
        den=d*n
        s,c=self.trig(den)
        sign=np.asarray(sign,dtype=np.int64).reshape(n,n)
        if np.any(np.abs(sign)>1):
            raise ValueError("dual sign exceeds unity")
        val=enclose(0.)
        for (a,b),v,w,p in zip(self.k,self.cc,self.ss,self.weight):
            phase=(a*ix+b*iy)%den
            term=add(mul(enclose(v),(c[0][phase],c[1][phase])),mul(enclose(w),(s[0][phase],s[1][phase])))
            integ=divide(sum_interval(mul(enclose(sign.astype(float)),term)),enclose(float(n*n)))
            for k in (int(a),int(b)):
                if k:
                    sinc=divide(trig_turn(np.asarray(k),2*n)[0],divide(mul(enclose(float(k)),PI),enclose(float(n))))
                    integ=mul(integ,sinc)
            val=add(val,mul(p,integ))
        return mul(enclose(.25),val)

    def curvature(self,r,Z,threshold=1.,start=16,last=4096):
        ix,iy=np.indices((start,start),dtype=np.int64).reshape(2,-1)
        n=start
        log=[]
        overall=0.
        factor=divide(mul(mul(enclose(r),enclose(r)),Z),enclose(2*self.A))
        while True:
            u,f,ux,uy,fx,fy=self.values(2*ix+1,2*iy+1,2*n,True)
            half=up(.5/n)
            def variation(gx,gy,hess):
                g=up(absolute_bound(gx)+absolute_bound(gy))
                return up(up(half*g)+up(up(.5*up(half*half))*hess))
            eu=variation(ux,uy,self.hess[0]);ef=variation(fx,fy,self.hess[1])
            center_k=mul(factor,mul(f,exp_bound(neg(u))))
            point=absolute_bound(center_k)
            center_abs_lower=np.maximum(np.maximum(center_k[0],-center_k[1]),0.)
            if np.any(center_abs_lower>threshold):
                i=int(np.argmax(center_abs_lower))
                return dict(counterexample=True,center_numerators=[int(2*ix[i]+1),int(2*iy[i]+1)],
                            denominator=int(2*n),directed_scaled_curvature=[float(center_k[0][i]),float(center_k[1][i])],
                            accepted_max=overall,unresolved=int(len(ix)),levels=log)
            upper=mul(factor,mul(enclose(up(absolute_bound(f)+ef)),exp_bound(neg(add(u,(-eu,eu))))))[1]
            if not np.all(np.isfinite(upper)):
                raise ArithmeticError("nonfinite curvature bound")
            good=upper <= threshold
            if np.any(good):
                overall=max(overall,float(np.max(upper[good])))
            log.append(dict(n=n,boxes=len(ix),accepted=int(good.sum()),max_all=float(upper.max()),max_point_upper=float(point.max())))
            if np.all(good) or n>=last:
                return dict(accepted_max=overall,unresolved=int((~good).sum()),levels=log)
            ix,iy=ix[~good],iy[~good]
            ix=(2*ix[:,None]+np.array((0,0,1,1))).ravel()
            iy=(2*iy[:,None]+np.array((0,1,0,1))).ravel()
            n*=2

def main():
    import json
    from pathlib import Path
    src=Path('previous')
    out=Path('world')
    out.mkdir(exist_ok=True)
    D=np.load(src/'fixed-harmonic-class-complete-fourier-torus-log-density.npz')
    k=D['frequencies']
    c=D['coefficients'].reshape(-1)
    a,b=np.split(c,2)
    h=D['H']
    area=float(D['area'])
    model=FourierTorus(k,a,b,(h[0,0],h[0,1]),area)
    Z=model.normalizer()
    mass=model.positive_mass(40,D['signs'],Fraction(1,2),Fraction(1,2))
    # Use a radius greater than or equal to the original exact diameter cap divided by ten.
    r=float(np.nextafter(D['r'],np.inf))
    K=model.curvature(r,Z,threshold=1.)
    required=mul(enclose(4.),PI)
    result=dict(A=area,H00=float(h[0,0]),H01=float(h[0,1]),
                Z=list(Z),positive_curvature_lower=float(mass[0]),witness_upper=float(mass[1]),
                four_pi_enclosure=list(required),positive_requirement_pass=bool(mass[0]>required[1]),
                radius=r,curvature=K)
    target=out/'directed-full-curvature-and-gauss-image-mass-of-the-new-conformal-torus-target.json'
    target.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)


if __name__=='__main__':
    main()
